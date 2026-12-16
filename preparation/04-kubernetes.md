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

## PDB vs. PriorityClass: disruption budget is not scheduling priority

| Control | What it controls | Example | Does not provide |
|---|---|---|---|
| **PodDisruptionBudget (PDB)** | How many selected Pods may be voluntarily evicted at once through the Eviction API | A three-replica service with `minAvailable: 2` normally permits one voluntary eviction while all replicas are healthy | Protection from node failure, direct Pod deletion, enough replacement capacity, or Deployment rollout limits |
| **PriorityClass** | The relative scheduling priority of Pods; a pending high-priority Pod may preempt lower-priority Pods | A critical API Pod can be scheduled ahead of a batch Pod when capacity is constrained | Reserved capacity, a particular node, or protection from voluntary eviction |

**Interview scenario:** A node drain is blocked even though replacement Pods have high priority. Check the PDB's `disruptionsAllowed`, healthy replica count, selector, and whether replacement capacity can satisfy the Pod's constraints. Priority does not override a PDB or create capacity. Conversely, a PDB does not guarantee that a pending high-priority Pod can be scheduled.

```mermaid
flowchart LR
    DRAIN[Node drain requests eviction] --> PDB{PDB allows disruption?}
    PDB -- No --> WAIT[Drain waits; restore healthy replicas or capacity]
    PDB -- Yes --> EVICT[Evict Pod through API]
    EVICT --> SCHED[Replacement Pod enters scheduler queue]
    SCHED --> PRIO[PriorityClass orders Pod]
    PRIO --> FIT{Matching node capacity?}
    FIT -- Yes --> READY[Replacement becomes Ready]
    FIT -- No --> PENDING[Pod stays Pending; provision feasible capacity]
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

Use a PDB with realistic replicas and spare capacity. Use PriorityClasses sparingly and govern who can assign them; neither is an availability guarantee. See the deeper [PDB vs. PriorityClass explanation and eviction flow](../read.html?path=preparation/13-node-selection-storage-cache.md&anchor=4-pdb-vs-priorityclass-protect-service-during-disruption).

## Operational details interviewers probe

- **Requests and limits:** requests guide scheduling; CPU limits can throttle; memory limit breaches can trigger OOM kills.
- **Probes:** readiness controls traffic eligibility; liveness restarts a stuck process; startup probes protect slow initialization.
- **Disruption:** replica count alone does not provide availability; use spread constraints, disruption budgets, spare capacity, and dependency health.
- **Autoscaling:** HPA adjusts replicas from metrics; node autoscaling adds placement capacity. Both have lag and quota constraints.
- **Security:** least-privilege RBAC, workload identity, admission controls, image provenance, restricted Pod settings, and network policies.
- **Upgrade:** validate API deprecations, control-plane/node skew policy, add-on compatibility, surge capacity, drain behavior, and rollback limits.

Related: [Kubernetes question banks](../read.html?path=phase-1-foundations-and-core-batches/07-containers-kubernetes-architecture-batch-2/README.md), [operations and networking](../read.html?path=phase-1-foundations-and-core-batches/08-kubernetes-operations-networking-batch-3/README.md), [security](../read.html?path=phase-1-foundations-and-core-batches/09-kubernetes-security-batch-4/README.md), [GKE Autopilot, EKS, and PDB follow-ups](../read.html?path=preparation/13-node-selection-storage-cache.md), [source visual index](../read.html?path=source-materials/visuals/README.md).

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
