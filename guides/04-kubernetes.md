# Kubernetes platform: request to ready Pod

## Architecture map

```mermaid
flowchart TB
    subgraph CP[Control plane]
        API[API server: authn, authz, admission]
        ETCD[(etcd: desired and observed state)]
        CTRL[Controllers: reconcile desired state]
        SCH[Scheduler: choose a node]
        API <--> ETCD
        API --> CTRL
        API -. pending Pod watch .-> SCH
    end
    USER[kubectl / GitOps controller] --> API
    CTRL --> API
    SCH --> API
    K1[kubelet on selected node] -. watches assigned Pods and reports status .-> API
    K1 --> CRI[Container runtime]
    K1 --> CNI[CNI networking]
    K1 --> CSI[CSI storage, when requested]
    CRI --> POD[Pod containers]
    CNI --> POD
    CSI --> POD
    POD --> READY[Readiness succeeds]
    READY --> EP[EndpointSlice updated]
    CLIENT[Client traffic] --> SVC[Service / ingress]
    SVC --> EP --> POD
```

## `kubectl apply` lifecycle

1. `kubectl` sends the desired object to the API server.
2. The API server authenticates the caller, authorizes the operation, applies admission policy, validates the object, and persists accepted state in etcd.
3. A Deployment controller observes the desired replica count and creates or updates a ReplicaSet.
4. The ReplicaSet controller creates Pods. The scheduler assigns each unscheduled Pod to a node based on requests, constraints, taints/tolerations, affinity, and available capacity.
5. The selected kubelet asks the container runtime to create the Pod sandbox and containers. CNI configures networking; CSI mounts volumes when needed.
6. Startup and readiness probes determine when the workload can receive traffic. Service endpoint state follows readiness.
7. Controllers continue reconciling actual state toward the requested state. A successful API response means the object was accepted, not that the application is ready.

## Workload controllers, init containers, sidecars, probes, and OOMKilled

### Choose the controller by workload lifecycle

| Controller | Use it for | Guarantees and details | Common interview trap |
|---|---|---|---|
| **Deployment** | Replicated stateless services and workers | Manages ReplicaSets and rolling updates; Pods are replaceable and normally have interchangeable identity | A rollout can temporarily need surge capacity; a Deployment does not provide stable storage identity |
| **StatefulSet** | Replicas that need stable ordinal identity, stable network names, or one persistent volume claim per replica | Pod names use ordinals such as `db-0`; stable storage follows the Pod identity; ordered start/stop/update behavior is configurable | It does not make a database replicated, backed up, consistent, or automatically safe to fail over |
| **DaemonSet** | Node-level agents such as log, metrics, security, or storage plugins | Schedules a Pod on every eligible node; selectors, affinity, and tolerations determine eligibility; new eligible nodes get the agent | “One per node” means one per matching node, not necessarily every node; resource and privilege impact scales with node count |
| **Job** | Finite work that should complete | Tracks successful completions; configure parallelism, completions, retry/backoff, deadlines, and Pod restart behavior | Retries can repeat side effects; make work idempotent or use a deduplication key |
| **CronJob** | Repeated scheduled work | Creates Jobs on a schedule; `concurrencyPolicy` can `Allow`, `Forbid`, or `Replace` overlapping runs; history limits control retained Jobs | Scheduling is approximate; delayed or repeated Job creation is possible, so the task must tolerate duplicates and missed windows |

Use a **Deployment** for a stateless API, **StatefulSet** for stable per-replica identity/storage, **DaemonSet** for per-node agents, and **Job/CronJob** for run-to-completion work. Choose based on lifecycle and recovery semantics, not just whether the Pod writes data.

### Init containers and sidecars

Regular init containers run in order and must complete successfully before application containers start. They are useful for bounded setup such as validating configuration, preparing a shared volume, or waiting for a required local dependency. They should not perform unbounded work that prevents the Pod from becoming ready indefinitely.

A traditional sidecar is an ordinary application container in the same Pod as the main container. A **native sidecar** is declared in `initContainers` with `restartPolicy: Always`: it starts in the init sequence, remains running with the application, and is terminated after regular containers during Pod shutdown. Native sidecars became stable in Kubernetes 1.33; confirm cluster version and API support when preparing manifests for older clusters. The shared Pod gives containers the same network namespace and lifecycle boundary, so use a sidecar only when the helper must be colocated (for example, a proxy or log forwarder).

```yaml
spec:
  initContainers:
    - name: prepare-config
      image: busybox:1.36
      command: ["sh", "-c", "test -s /input/config && cp /input/config /work/config"]
      volumeMounts:
        - name: work
          mountPath: /work
        - name: input
          mountPath: /input
          readOnly: true
    - name: log-forwarder
      image: example/log-forwarder:1.0
      restartPolicy: Always
      startupProbe:
        httpGet:
          path: /healthz
          port: 8080
      volumeMounts:
        - name: logs
          mountPath: /var/log/app
  containers:
    - name: app
      image: example/app:1.0
      volumeMounts:
        - name: work
          mountPath: /etc/app
          readOnly: true
        - name: logs
          mountPath: /var/log/app
  volumes:
    - name: work
      emptyDir: {}
    - name: logs
      emptyDir: {}
    - name: input
      configMap:
        name: app-config
```

In a Job, a traditional sidecar that never exits can prevent the Pod from completing. Native sidecars have lifecycle behavior designed to let a Job finish after its regular containers complete. Confirm the cluster version and actual helper behavior rather than assuming every sidecar exits automatically.

### Probe behavior and traffic flow

| Probe | Question answered | Failure behavior | Appropriate use |
|---|---|---|---|
| **Startup** | Has this container completed its startup phase? | Repeated failures kill/restart the container; readiness and liveness probes are held until startup succeeds | Slow initialization, JIT warmup, or data loading; size the startup allowance from `failureThreshold × periodSeconds` |
| **Readiness** | Should this Pod receive new Service traffic now? | Marks the Pod unready and removes it from matching Service endpoints; does not itself restart the container | Temporarily unavailable, still warming, or unable to serve its contract |
| **Liveness** | Is this process stuck in a state that restarting it can fix? | Repeated failures restart the container | Deadlock or irrecoverable local hang; keep the check cheap and local |

```mermaid
sequenceDiagram
    participant K as kubelet
    participant I as Regular init containers
    participant S as Native sidecar
    participant A as Application container
    participant E as EndpointSlice / Service
    K->>I: Run in order, require successful completion
    K->>S: Start init container with restartPolicy: Always
    S-->>K: startupProbe succeeds (if configured)
    K->>A: Start application containers
    K->>A: startupProbe gates readiness/liveness
    K->>A: readinessProbe checks traffic eligibility
    K-->>E: Ready=true adds endpoint, failure removes endpoint
    K->>A: livenessProbe detects unrecoverable local failure
    K->>A: Restart only the failing container after threshold
```

Do not make liveness depend on a broad downstream service: a dependency outage can otherwise restart every replica and amplify the outage. Readiness can consider whether the Pod can meet its service contract, but avoid making every Pod unready for a dependency whose temporary failure should be handled with bounded degradation. Probe timeouts and thresholds are part of the failure-detection budget; overly aggressive checks cause flapping and cascading restarts.

### OOMKilled: diagnose the memory failure before raising limits

`OOMKilled` is a container termination reason reported after the kernel/cgroup memory mechanism kills a process. A memory limit breach can trigger it; node-level memory pressure and other processes can also matter. It is distinct from **CrashLoopBackOff**, which is the restart backoff state after repeated failures; a container can be OOMKilled repeatedly and then show CrashLoopBackOff.

```bash
kubectl describe pod <pod> -n <namespace>
kubectl get pod <pod> -n <namespace> -o jsonpath='{range .status.containerStatuses[*]}{.name}{" reason="}{.lastState.terminated.reason}{" exit="}{.lastState.terminated.exitCode}{" restarts="}{.restartCount}{"\n"}{end}'
kubectl top pod <pod> -n <namespace> --containers
kubectl describe node <node>
kubectl get events -n <namespace> --sort-by=.lastTimestamp
```

Use this order:

1. Confirm which container was killed and inspect `lastState.terminated.reason`, exit code, restart count, events, and previous logs. Exit code 137 alone means SIGKILL was observed; it is not sufficient proof of an OOM kill without the termination reason/events.
2. Compare observed memory with **container limits** and **requests**. Limits constrain a container; requests affect scheduling and QoS, but are not a hard cap. Include sidecars and init containers when reasoning about Pod/node capacity.
3. Check node `MemoryPressure`, competing workloads, kernel/node events, and whether the kill came from a container cgroup limit or node-wide pressure. Metrics may miss a short spike, so correlate time series with restart timestamps and application/runtime telemetry.
4. For JVM or other managed runtimes, account for heap plus native memory, direct buffers, metaspace, thread stacks, and sidecars. Look for leaks, unbounded caches, large batches, or a load spike.
5. Right-size request/limit and concurrency only after identifying the cause. Validate scheduling headroom and node capacity, then observe restart rate, memory peak, latency, and SLOs after the change.

### Interview questions: workload lifecycle and failure cases

1. **A database runs in a StatefulSet. What guarantees does that provide, and what must the database still implement?**

   StatefulSet provides stable ordinal Pod identity, stable storage association, and configurable ordered lifecycle. It does not provide replication, leader election, backup, consistency, or failover correctness. Explain the database's own replication and recovery design, volume failure behavior, headless Service identity, and operator/runbook ownership.

2. **A node agent must run on every worker, but a new node has no agent Pod. What do you inspect?**

   Inspect DaemonSet desired/current/ready counts, Pod events, node labels/taints, affinity, tolerations, resource requests, image pull, and admission policy. “Every node” means every eligible node; identify the constraint preventing eligibility and verify the agent's privileges and per-node resource cost.

3. **A CronJob sends duplicate notifications after a controller outage. How do you make the task safe?**

   Treat schedule delivery as at-least-once/approximate. Give each business run a durable idempotency key, make side effects conditional or deduplicated, set an intentional `concurrencyPolicy`, deadline and history policy, and alert on missed/overlapping runs. Do not rely on the scheduler to provide exactly-once execution.

4. **A Pod's init container is stuck, so the app never starts. How do you diagnose and fix it safely?**

   Inspect init-container status, events, logs, volume mounts, image pull, permissions, DNS/dependency assumptions, and retry behavior. Decide whether the step is a required prerequisite; bound it with a deadline/backoff and make it safe to rerun. Move long-running work to a Job or application readiness flow if it should not block every Pod start.

5. **When would you choose a native sidecar over a regular sidecar or init container?**

   Use a regular init container for setup that must finish before the app. Use a normal sidecar when a helper must share the Pod but does not need ordered init semantics. Use a native sidecar when the helper must start in the init sequence, remain running during app lifetime, and shut down after the app; check Kubernetes version and Job completion behavior.

6. **What happens to traffic and process state when readiness fails versus liveness fails?**

   Readiness failure makes the Pod unavailable for new Service traffic without restarting its container. Liveness failure restarts the affected container after its threshold. State the separate endpoints and avoid dependency-sensitive liveness checks that can trigger a fleet-wide restart loop.

7. **A Pod is OOMKilled, then enters CrashLoopBackOff. What is the root cause and what evidence do you collect?**

   CrashLoopBackOff describes restart backoff, not the original cause. Verify the termination reason and container, correlate memory usage and limit/request with node pressure and events, inspect previous logs and runtime metrics, and account for native memory and sidecars. Change sizing only after identifying a leak, burst, concurrency issue, or undersized limit; then test the capacity and latency impact.

References: [Kubernetes workload controllers](https://kubernetes.io/docs/concepts/workloads/controllers/), [sidecar containers](https://kubernetes.io/docs/concepts/workloads/pods/sidecar-containers/), [container probes](https://kubernetes.io/docs/concepts/configuration/liveness-readiness-startup-probes/), and [memory resources](https://kubernetes.io/docs/tasks/configure-pod-container/assign-memory-resource/).

## Rollout diagnosis

```mermaid
flowchart TD
    A[Rollout stalled or unhealthy] --> B{Deployment condition and events?}
    B -- Image or admission error --> C[Check image reference, pull secret, policy]
    B -- Unschedulable --> D[Check requests, taints, affinity, quota, node capacity]
    B -- Container starts then exits --> E[Inspect previous logs, exit code, config, probes]
    B -- Ready but requests fail --> F[Check Service endpoints, DNS, CNI, ingress, NetworkPolicy]
    C --> G[Mitigate or roll back safely]
    D --> G
    E --> G
    F --> G
    G --> H[Verify customer-facing SLIs and observe]
```

Useful first commands: `kubectl rollout status`, `kubectl describe deployment`, `kubectl get pods -o wide`, `kubectl describe pod`, `kubectl logs --previous`, `kubectl get events --sort-by=.lastTimestamp`, and `kubectl get endpointslices`.

## Probe and traffic lifecycle

```mermaid
sequenceDiagram
    autonumber
    participant K as kubelet
    participant C as Container
    participant EP as EndpointSlice controller
    participant S as Service
    participant X as Traffic

    K->>C: Startup probe
    alt Startup succeeds
        K->>C: Readiness probe
        alt Ready
            K-->>EP: Report Pod ready
            EP-->>S: Add ready endpoint
            X->>S: Request
        else Not ready
            K-->>EP: Keep Pod excluded
            X->>S: Route to another ready endpoint
        end
    else Startup/liveness failure
        K->>C: Restart or wait according to probe policy
    end
```

Probe configuration is part of application reliability:

- A startup probe protects a slow initialization phase from premature liveness restarts.
- Readiness can fail for a specific dependency without necessarily killing the process.
- Liveness should detect unrecoverable process-level hangs; it should not call broad external dependencies.
- Probe timeouts, periods, and traffic endpoints must reflect actual recovery and startup behavior.
- Removing a Pod from readiness does not automatically drain existing connections.

## Deployment safety matrix

| Risk | Control | Evidence of readiness |
|---|---|---|
| Bad image or config | Canary, immutable digest, validation, and rollback | Metrics/health stay within guardrails |
| Insufficient scheduling capacity | Requests, limits, PDB, spread, autoscaling headroom | Desired Pods become schedulable and ready |
| Data incompatibility | Expand/contract migration and versioned schemas | Old and new Pods operate safely during rollout |
| Mass endpoint loss | MaxUnavailable, draining, and external rate limits | Existing connections drain; traffic remains served |
| Cluster/node outage | Multi-zone placement and spare capacity | Replicas remain distributed and customer SLIs recover |

## Kubernetes deployment strategies: rollout, traffic, and rollback

Start by separating the **controller's Pod replacement strategy** from the **release traffic strategy**. A Kubernetes Deployment natively supports `RollingUpdate` (the default) and `Recreate`. Canary and blue/green describe release patterns; they need separate Deployments plus controlled Service/Ingress/service-mesh traffic, or a progressive-delivery controller such as Argo Rollouts.

| Strategy | How it works | Use it when | Main trade-off / guardrail |
|---|---|---|---|
| **Rolling update** | Gradually scales the new ReplicaSet up and the old ReplicaSet down. Configure `maxSurge` and `maxUnavailable`. | Normal stateless changes where old and new versions can serve together | Requires temporary capacity and backward-compatible API/data changes; readiness must mean the Pod can really serve |
| **Recreate** | Terminates old Deployment Pods before creating the new revision during an upgrade | The versions cannot run together, such as an exclusive singleton or incompatible local resource | Causes downtime; it is not a zero-downtime option |
| **Blue/green** | Runs a complete new environment beside the current one, validates it, then switches the stable Service/route | Fast cutover and rapid traffic rollback are important, and duplicated capacity is affordable | Usually close to double capacity; database changes and background side effects still need compatibility and fencing |
| **Canary** | Sends a small, measured share of production traffic to the new version, then increases exposure in steps | Risky changes benefit from real traffic and automatic SLI checks | Needs traffic splitting and trustworthy metrics; define abort thresholds and keep the canary representative |
| **Ring / wave rollout** | Promotes through internal, low-risk, regional, tenant, or cluster cohorts | Many clusters, regions, or customer groups need staged exposure | Slower and more operationally involved; cohort ordering must reflect blast radius and dependency topology |
| **A/B experiment** | Routes eligible users to variants to compare a product/business outcome | Testing user behavior or conversion differences | It is an experiment design, not a substitute for health gates; randomization, sample size, privacy, and rollback still matter |
| **Shadow / traffic mirroring** | Copies requests to a candidate without using its response for the live request | Compatibility or load testing with production-shaped requests | Candidate side effects must be disabled or isolated; protect sensitive payloads and account for doubled backend load |

### Rolling update: configure the capacity envelope

```yaml
spec:
  replicas: 3
  minReadySeconds: 10
  progressDeadlineSeconds: 600
  strategy:
    type: RollingUpdate
    rollingUpdate:
      maxUnavailable: 0
      maxSurge: 1
```

With three replicas, this asks Kubernetes to keep all three available while allowing one surge Pod above the desired count. That requires node, quota, IP, and downstream headroom for the extra Pod. `minReadySeconds` prevents a newly Ready Pod from immediately counting as available; `progressDeadlineSeconds` surfaces a stalled rollout but does not automatically roll it back. A PDB governs voluntary eviction through the Eviction API; it does not replace the Deployment's `maxUnavailable` rollout setting.

Do not choose `maxUnavailable: 0` mechanically. It can stall if surge capacity is impossible, a quota is exhausted, or new Pods cannot become Ready. For small replica counts, inspect percentage rounding and set values deliberately. The application must support old/new version overlap and expand/contract database migrations; rollback is only safe while the previous version can still read and write the changed data format.

### Progressive-release decision flow

```mermaid
flowchart TD
    START[Define customer risk, SLOs, rollback target, and data compatibility] --> OVERLAP{Can old and new versions run together?}
    OVERLAP -->|No| RECREATE[Recreate or controlled maintenance window]
    OVERLAP -->|Yes| SMALL{Need small real-traffic exposure?}
    SMALL -->|No| ROLL[Rolling update with capacity and readiness guardrails]
    SMALL -->|Yes| TRAFFIC{Need instant environment switch?}
    TRAFFIC -->|Yes| BG[Blue/green: validate full new environment, then switch route]
    TRAFFIC -->|No| CANARY[Canary: small cohort, measure, expand in steps]
    ROLL --> GATE{SLIs and business checks pass?}
    BG --> GATE
    CANARY --> GATE
    GATE -->|Yes| PROMOTE[Promote and observe through the risk window]
    GATE -->|No| ABORT[Pause or shift traffic back, preserve evidence]
    PROMOTE --> VERIFY[Verify customer outcome, data correctness, and capacity]
```

For canary or blue/green, monitor error rate, latency percentiles, saturation, dependency health, and a business signal such as successful checkout. Compare candidate and baseline over a representative window; define minimum sample size, abort thresholds, who/what can pause the rollout, and a fallback when automated analysis is unavailable. A Pod being `Ready` proves only its configured readiness condition, not that the release is safe.

### Interview questions: choose and operate a rollout

1. **A Deployment has three replicas and a new version fails readiness. How do `maxSurge` and `maxUnavailable` affect availability and progress?**

   Explain the upper bound on extra Pods and lower bound on available Pods. Check quota, scheduler capacity, readiness, and `ProgressDeadlineExceeded`; preserve healthy old Pods and pause/rollback based on impact. A progress deadline reports a stalled rollout; it is not an automatic rollback.

2. **When would you choose Recreate instead of a rolling update?**

   Only when old and new versions cannot safely coexist, and the planned downtime is acceptable. Explain how to reduce or schedule the outage, how readiness is verified after replacement, and whether a database or singleton resource truly requires exclusive version ownership.

3. **Design a canary for a checkout API. What signals promote or abort it?**

   Route a small representative cohort to the candidate, compare it with the baseline, and promote in measured steps only when latency, errors, saturation, payment correctness, and checkout success remain within explicit guardrails. Set sample/time windows, owner, pause/abort action, and safe rollback; isolate migrations and side effects.

4. **Blue/green gives you a fast route switch. Does that guarantee a fast, safe rollback?**

   No. Confirm the old environment remains healthy and compatible with current database writes, queues, caches, sessions, and external side effects. Keep the old version fenced from duplicate processing, test the route switch, and define what data changes make rollback unsafe.

5. **Can a PDB guarantee zero unavailable Pods during a Deployment rollout?**

   No. A PDB constrains voluntary evictions through the Eviction API; the Deployment controller uses its own rolling-update parameters. Design both disruption and rollout behavior, plus spare capacity, probes, topology spread, and dependency headroom.

References: [Deployment update strategies and surge/unavailable settings](https://kubernetes.io/docs/concepts/workloads/controllers/deployment/) and [Kubernetes workload management](https://kubernetes.io/docs/concepts/workloads/management/).

## PDB vs. PriorityClass: disruption budget is not scheduling priority

| Control | What it controls | Example | Does not provide |
|---|---|---|---|
| **PodDisruptionBudget (PDB)** | How many selected Pods may be voluntarily evicted at once through the Eviction API | A three-replica service with `minAvailable: 2` normally permits one voluntary eviction while all replicas are healthy | Protection from node failure, direct Pod deletion, enough replacement capacity, or Deployment rollout limits |
| **PriorityClass** | The relative scheduling priority of Pods; a pending high-priority Pod may preempt lower-priority Pods | A critical API Pod can be scheduled ahead of a batch Pod when capacity is constrained | Reserved capacity, a particular node, or protection from voluntary eviction |

**Interview scenario:** A node drain is blocked even though replacement Pods have high priority. Check the PDB's `disruptionsAllowed`, healthy replica count, selector, and whether replacement capacity can satisfy the Pod's constraints. Priority does not override a PDB or create capacity. Conversely, a PDB does not guarantee that a pending high-priority Pod can be scheduled.

```mermaid
flowchart LR
    DRAIN[Node drain requests eviction] --> PDB{PDB allows disruption?}
    PDB -- No --> WAIT[Drain waits, restore healthy replicas or capacity]
    PDB -- Yes --> EVICT[Evict Pod through API]
    EVICT --> SCHED[Replacement Pod enters scheduler queue]
    SCHED --> PRIO[PriorityClass orders Pod]
    PRIO --> FIT{Matching node capacity?}
    FIT -- Yes --> READY[Replacement becomes Ready]
    FIT -- No --> PENDING[Pod stays Pending, provision feasible capacity]
```

```yaml
apiVersion: policy/v1
kind: PodDisruptionBudget
metadata:
  name: checkout
spec:
  minAvailable: 2
  selector:
    matchLabels:
      app: checkout
```

```yaml
apiVersion: scheduling.k8s.io/v1
kind: PriorityClass
metadata:
  name: customer-critical
value: 100000
globalDefault: false
preemptionPolicy: PreemptLowerPriority
description: "For approved customer-critical workloads."
```

Use a PDB with realistic replicas and spare capacity. Use PriorityClasses sparingly and govern who can assign them; neither is an availability guarantee. See the deeper [PDB vs. PriorityClass explanation and eviction flow](../read.html?path=guides/platform/kubernetes-scheduling-compute.md&anchor=4-pdb-vs-priorityclass-protect-service-during-disruption).

## Graceful Pod termination and draining

```mermaid
sequenceDiagram
    participant API as Kubernetes API
    participant EP as EndpointSlice / traffic path
    participant K as Kubelet
    participant APP as Application
    API->>K: Pod deletion and grace-period deadline
    API-->>EP: Mark endpoint terminating / not ready
    K->>APP: Run preStop hook
    K->>APP: Send stop signal (normally SIGTERM)
    APP->>APP: Stop accepting work and drain in-flight requests
    APP-->>K: Exit before grace period ends
    K-->>APP: SIGKILL remaining processes after deadline
```

The endpoint update and container shutdown proceed concurrently, so applications and upstream load balancers need a deliberate drain strategy. `preStop` runs before the stop signal, but its time counts against `terminationGracePeriodSeconds`. Keep the hook bounded, handle `SIGTERM` in the process, and test long-lived connections and in-flight work during actual rollouts.

## Kubernetes Secret encryption and Sealed Secrets

Base64 in a Kubernetes Secret manifest is encoding, not encryption. Configure API-server encryption at rest so persisted Secret data is encrypted before it reaches etcd. With envelope encryption, the API server encrypts the object with a data key and a KMS provider protects that key; plan key availability, rotation, backups, and restore tests. Prefer the supported KMS v2 integration where available.

```mermaid
flowchart LR
    SOURCE[Secret manifest] -->|kubeseal public key| SEALED[SealedSecret committed to Git]
    SEALED --> CTRL[Sealed Secrets controller]
    CTRL -->|decrypt with controller private key| API[API server receives normal Secret]
    API -->|encrypt object / protect data key| KMS[KMS provider]
    API --> ETCD[(etcd stores ciphertext)]
    ETCD -->|authorized read via API server| API
```

Sealed Secrets protects the source-control boundary; API-server encryption protects persisted objects. After decryption the Secret is an ordinary Kubernetes API object, so RBAC, transport security, workload access, and rotation still apply. Protect controller private keys and use the narrowest sealing scope.

For Helm chart rendering, lifecycle hooks, and post-renderers, see the [Helm architecture and release operations guide](platform/helm-operations.md).

## Operational details interviewers probe

- **Requests and limits:** requests guide scheduling; CPU limits can throttle; memory limit breaches can trigger OOM kills.
- **Probes:** readiness controls traffic eligibility; liveness restarts a stuck process; startup probes protect slow initialization.
- **Disruption:** replica count alone does not provide availability; use spread constraints, disruption budgets, spare capacity, and dependency health.
- **Autoscaling:** HPA adjusts replicas from metrics; node autoscaling adds placement capacity. Both have lag and quota constraints.
- **Security:** least-privilege RBAC, workload identity, admission controls, image provenance, restricted Pod settings, and network policies.
- **Upgrade:** validate API deprecations, control-plane/node skew policy, add-on compatibility, surge capacity, drain behavior, and rollback limits.

Related: [Kubernetes question banks](../read.html?path=archive/historical/phase-1-foundations-and-core-batches/07-containers-kubernetes-architecture-batch-2/README.md), [operations and networking](../read.html?path=archive/historical/phase-1-foundations-and-core-batches/08-kubernetes-operations-networking-batch-3/README.md), [security](../read.html?path=archive/historical/phase-1-foundations-and-core-batches/09-kubernetes-security-batch-4/README.md), [GKE Autopilot, EKS, and PDB follow-ups](../read.html?path=guides/13-node-selection-storage-cache.md), [source visual index](../read.html?path=resources/source-materials/visuals/README.md).

## Senior Kubernetes interviewer questions

1. **A Deployment rollout is stuck: new Pods are Pending, while old Pods remain Ready. Walk me through your first five checks.**

   Compare desired/current/available replicas, then inspect Pod events, scheduler constraints, resource requests, quotas, node capacity, affinity/taints, and storage binding. Check whether `maxSurge` temporarily exceeds quota or capacity. Keep healthy replicas serving; fix the constraint or roll back based on impact, and verify placement and readiness after the change.

2. **How do you upgrade a busy cluster without turning a node drain into an outage?**

   Check workload replicas, topology spread, PDB allowance, spare capacity, local storage, and termination grace. A PDB limits voluntary eviction; it cannot create capacity or protect against every involuntary failure. Upgrade a small node pool slice, observe rescheduling and service SLIs, then continue; have a pause/rollback path and an exception process for workloads that cannot drain.

3. **A service has 30 replicas but only a few nodes carry traffic. How do you improve resilience?**

   Inspect actual Pod-to-node/zone placement, topology constraints, anti-affinity, scheduler events, and capacity fragmentation. Set appropriate `topologySpreadConstraints`, requests, and disruption budgets; ensure the cluster has room to satisfy them during failure and rollout. Validate with a node/zone disruption exercise, not only the manifest.

4. **A team wants cluster-admin access to deploy its application. What platform design do you propose?**

   Separate cluster operations from application delivery. Use namespace-scoped RBAC, workload identity, admission policy, resource quotas/limits, network policy, secret management, and centrally managed upgrades. Provide a paved deployment path with audit and break-glass access; test tenant escape boundaries and make ownership of cluster-scoped resources explicit.

## Quick self-check

<details>
<summary>A Pod is Pending, and node autoscaling is enabled. What do you check before changing the selector?</summary>

Read Pod events and scheduler reasons first. Check the combined resource requests, hard affinity/selector rules, taints/tolerations, topology and volume constraints, quota, and eligible node-group/provisioner limits. Autoscaling can add only configured compatible capacity; do not weaken a hard requirement until you confirm it is accidental and safe to change.

</details>
