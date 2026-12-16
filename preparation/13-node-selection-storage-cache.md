# Scheduling, cloud storage, and Redis/database consistency

This guide answers practical platform questions that often get compressed into “which node type should I use?” or “how do I keep Redis in sync with the database?” The useful answer starts with the workload's hard requirements, then makes fallback and consistency behavior explicit.

## Follow this question flow

```mermaid
flowchart LR
    P[Pod placement] --> G[GKE hardware, fallback and balanced scaling]
    G --> E[EKS instance types]
    E --> R[PDB and disruption safety]
    R --> S[Cloud object storage]
    S --> C[Redis/database consistency]
    C --> D[Diagnose and verify]
    D --> I[Interview practice]
```

Work from the workload outward: first decide **where a Pod may run**, then **what hardware can be provisioned**, then **how replicas and disruptions are handled**. Finish with data placement, cache consistency, and failure diagnosis.

## 1. How Kubernetes places a Pod

```mermaid
flowchart LR
    POD[Pod resource requests and constraints] --> FILTER[Filter nodes: labels, taints, resources, volumes]
    FILTER -->|eligible nodes exist| SCORE[Score preferred nodes]
    SCORE --> PLACE[Bind Pod to a node]
    FILTER -->|no eligible node| PENDING[Pod stays Pending]
    PENDING --> AUTOSCALER[Autoscaler evaluates whether it can add a matching node]
    AUTOSCALER -->|matching capacity can be created| NEWNODE[Provision node, then schedule]
    AUTOSCALER -->|constraint, quota, capacity, or compatibility failure| DIAG[Inspect events, autoscaler logs, quota, and constraints]
```

Scheduling constraints are cumulative. CPU and memory requests, node selectors/affinity, taints and tolerations, topology spread, architecture, volume topology, and provider-specific hardware requests all have to be satisfiable together.

### Placement tools and when to use them

| Mechanism | Behavior | Good use |
|---|---|---|
| `nodeSelector` | Every exact key/value pair must match; simple AND | Require `kubernetes.io/arch: arm64` or a provider's workload class |
| Required node affinity | Hard rule with `In`, `NotIn`, `Exists`, `DoesNotExist`, `Gt`, or `Lt` operators | Permit a set of equivalent families or generations |
| Preferred node affinity | Scoring preference; scheduler can use another eligible node | Prefer a CPU family without making it a hard dependency |
| Taints and tolerations | A taint repels Pods unless they tolerate it; a toleration alone does not attract a Pod | Keep GPU, system, or isolated nodes dedicated |
| Pod topology spread | Distribute matching replicas across zones/nodes/domains | Limit failure concentration and improve balanced placement |

Do not pin a workload to an exact instance type unless the application really requires it. Hard selectors reduce the capacity pool and can turn a temporary shortage into a scheduling outage. Prefer workload requirements such as architecture, accelerator, memory/CPU range, storage compatibility, and topology; allow the node provisioner to choose among compatible types.

## 2. GKE Autopilot hardware requests

### Built-in classes and selectors

For most general-purpose workloads, omit machine-family selectors and let Autopilot place the Pod on the container-optimized compute platform. That platform has been available in Autopilot since GKE `1.32.3-gke.1927002`; it can dynamically resize nodes and use pre-provisioned capacity, but this does not remove quota, IP-space, accelerator, or zonal-capacity limits. In Autopilot clusters, this platform is the default for Pods that do not request specific hardware.

If a workload needs a curated Autopilot compute class, select it on the Pod template:

```yaml
spec:
  template:
    spec:
      nodeSelector:
        cloud.google.com/compute-class: Balanced
      containers:
        - name: api
          image: example.invalid/api:1.0
          resources:
            requests:
              cpu: "4"
              memory: 16Gi
```

Autopilot's compute options currently include:

| Class | Intended shape | Key point |
|---|---|---|
| Default container-optimized platform | General-purpose web and medium-intensity batch workloads | GKE chooses compatible machine series and sizes based on requested resources |
| `Balanced` | Higher CPU/memory ceiling and additional CPU platform choices | Autopilot still manages the nodes; it is not a promise of one fixed machine type |
| `Scale-Out` | Workloads optimized for horizontal scale and single-thread-per-core behavior | Current backing families include Arm or x86 options; image architecture must match |
| `Performance` | A Pod can request a dedicated node when it needs the machine's resources without sharing | Pair it with a supported `cloud.google.com/machine-family`; this narrows eligible capacity |
| `autopilot-arm` / `autopilot-arm-spot` | General-purpose Arm workloads, on-demand or Spot | Availability is region- and GKE-version-dependent; all images and native dependencies must support Arm64 |
| Custom `ComputeClass` | Explicit machine-family priorities, architecture, zones, taints, or fallback policy | Use when built-in classes do not express the workload's real constraints |

For a specific machine family, Autopilot/ComputeClasses support provider-specific selectors such as `cloud.google.com/machine-family`, subject to the cluster version, class configuration, supported family, location, quota, and attached storage. For CPU architecture, use `kubernetes.io/arch` only when the image and all sidecars support that architecture.

The `Balanced` and `Scale-Out` classes are curated workload profiles, not single fixed VM types. Current GKE documentation lists `Balanced` as N2/N2D (`amd64`) and `Scale-Out` as T2A (`arm64`) or T2D (`amd64`); those backing options can change. The built-in `Performance` class has different dedicated-node behavior. Verify current machine-family, architecture, and class support before rollout. For an explicitly selected machine family or accelerator, treat that as a hard capacity requirement unless you configure a custom class and a Pod placement policy that permits alternatives.

These built-in profiles do not create a user-defined family-priority chain by themselves. If their supported capacity cannot be provisioned, Pods can remain `Pending`; use a custom ComputeClass when you want to define and operate explicit alternatives.

Selecting `Balanced`, `Scale-Out`, or `Performance` chooses a managed profile; it does not define a user-authored ordered fallback chain. `Performance` combined with a specific machine-family selector narrows placement further. If you need an explicit C3 → N2 → E2 sequence, define a custom ComputeClass and select that class from the Pod. The `autopilot-arm` class is available in Autopilot clusters from `1.35.3-gke.1389000` and in Standard clusters using Autopilot ComputeClasses from `1.36.0-gke.3302001`; it is currently limited to documented regions. The `autopilot` class is explicitly selectable in Standard clusters from `1.34.1-gke.1829001`, while the container-optimized platform itself became available in Autopilot earlier, at `1.32.3-gke.1927002`.

### Capacity stockouts: Pending behavior and fallback choices

The accurate interview answer is conditional: **a hard requirement with no matching capacity leaves the Pod Pending; a configured ComputeClass can allow an ordered fallback, and the default general-purpose platform can absorb many ordinary scale-ups.** GKE events and ComputeClass status distinguish stockout, quota, IP-space, incompatibility, and configuration failures.

| Workload setup | If the preferred hardware cannot be provisioned | What to check |
|---|---|---|
| Default general-purpose Autopilot platform, no specific hardware requested | GKE dynamically places/resizes general-purpose capacity, but quota, IP-space, resource limits, or zonal shortages can still leave Pods pending | Pod events, autoscaler visibility, quota, IP range, and region/zone capacity |
| Explicit machine-family selector, GPU/TPU, zone, architecture, or storage constraint | The Pod can remain `Pending` with `FailedScheduling`, `FailedScaleUp`, `GCE out of resources`, or a related event if no node satisfies all hard requirements | Check each hard Pod constraint and provider availability; try another eligible zone only if the workload allows it |
| Custom ComputeClass with ordered `priorities` | GKE tries rules in priority order and can use the next rule that is both available and compatible with the Pod | `kubectl describe computeclass`; inspect `status.priorityStatuses` and each rule's conditions |
| All class priority rules unavailable with `whenUnsatisfiable: DoNotScaleUp` | GKE does not take the class's last-resort fallback; the Pod stays `Pending` until a matching rule can provision | Confirm this is the intended policy for a hardware-dependent workload |
| All class priority rules unavailable with `whenUnsatisfiable: ScaleUpAnyway` | GKE can provision default/alternate capacity as a last resort, subject to the Pod's own hard selectors, affinities, taints, storage, and resource constraints | Confirm the application is correct and meets SLOs on the fallback hardware |

Custom ComputeClasses are supported starting at GKE `1.30.3-gke.1451000`; individual fields and machine series have their own minimum versions. The default for an omitted `whenUnsatisfiable` changed: before GKE 1.33 it defaults to `ScaleUpAnyway`; GKE 1.33 and later defaults to `DoNotScaleUp`. Set this field explicitly in every custom class so an upgrade cannot silently change the policy.

#### Custom ComputeClass example: preferred C3, then N2, then E2

This example is for a fungible general-purpose service that can use these machine families. It allows a last-resort default fallback and migrates eligible workloads back toward the higher-priority rule when capacity returns:

```yaml
apiVersion: cloud.google.com/v1
kind: ComputeClass
metadata:
  name: web-capacity-fallback
spec:
  priorities:
    - machineFamily: c3
    - machineFamily: n2
    - machineFamily: e2
  whenUnsatisfiable: ScaleUpAnyway
  activeMigration:
    optimizeRulePriority: true
```

Select the class from the Pod template:

```yaml
spec:
  template:
    spec:
      nodeSelector:
        cloud.google.com/compute-class: web-capacity-fallback
```

If the application must only run on approved hardware, change the final policy to `DoNotScaleUp` and accept that Pods can remain pending during a stockout. The class priority list does not erase hard Pod constraints: a Pod that also pins `cloud.google.com/machine-family: c3` cannot use an N2/E2 fallback. Remove the Pod-level family pin when the class is intended to choose among families. For stateful workloads, validate disk compatibility at every priority; a fixed legacy `pd-standard` or `pd-ssd` volume is incompatible with newer C3/E4 families. Use a compatible family or a topology-aware dynamic disk StorageClass such as `dynamic-rwo` where appropriate.

`optimizeRulePriority: true` is active migration, not an instantaneous or disruption-free move. GKE replaces eligible nodes and recreates Pods; migration can be blocked by a PDB, a `safe-to-evict: "false"` annotation, or node-pool constraints. It does not migrate local persistent data. Avoid enabling it casually for stateful services, and test disruption behavior before production use.

```mermaid
flowchart LR
    POD[Pod selects ComputeClass] --> C3{C3 rule can provision?}
    C3 -- Yes --> RUN[Schedule on C3]
    C3 -- No: stockout, quota, incompatibility --> N2{N2 rule can provision?}
    N2 -- Yes --> RUN2[Schedule on N2]
    N2 -- No --> E2{E2 rule can provision?}
    E2 -- Yes --> RUN3[Schedule on E2]
    E2 -- No --> LAST{whenUnsatisfiable}
    LAST -- DoNotScaleUp --> PENDING[Pod stays Pending]
    LAST -- ScaleUpAnyway --> DEFAULT[Try default/alternate capacity]
    RUN2 --> RECOVER[Preferred capacity returns]
    RUN3 --> RECOVER
    RECOVER --> ACTIVE{activeMigration.optimizeRulePriority?}
    ACTIVE -- Yes --> MIGRATE[Replace eligible nodes toward higher priority]
    ACTIVE -- No --> STAY[Keep fallback placement until rescheduled]
```

The container-optimized platform and custom ComputeClass fallback solve different problems. The former is the flexible default for general-purpose Autopilot workloads. A custom class is for explicit ordered hardware requirements, controlled trade-offs, and deliberate last-resort behavior.

#### Version-specific default-class issue

Google documents a temporary issue for clusters from `1.37.1-gke.1380000` up to, but not including, `1.37.1-gke.2432000`: when a built-in Autopilot ComputeClass is set as the **cluster-level default**, GKE can create the `default` ComputeClass with `whenUnsatisfiable: DoNotScaleUp`. Pods that need hardware outside the general-purpose class can remain pending. The documented fix is control-plane version `1.37.1-gke.2432000` or later, which restores `ScaleUpAnyway` for this generated default class. This is a scoped release issue, not the general custom-ComputeClass rule. Verify the cluster's actual control-plane patch version and default ComputeClass YAML before applying the workaround.

#### Observe the reason, not only the Pod phase

1. Run `kubectl describe pod <pod>` and inspect `FailedScheduling`, `FailedScaleUp`, and autoscaler events.
2. Run `kubectl describe computeclass <class>` and inspect `status.conditions`, `status.priorityStatuses`, `ProvisioningSuspended`, and `ProvisioningConstrained` reasons. Reasons can include `OutOfResources`, `QuotaExceeded`, `CapacityConstrained`, `IpSpaceExhausted`, or `IncorrectConfig`.
3. In GKE `1.37+`, graph `kubernetes.io/autoscaler/cluster_pending_pods_per_ccc` by ComputeClass and reason. It counts pending Pods processed by the autoscaler; use Cloud Logging visibility events to diagnose the specific failed scale-up.
4. For a storage mismatch, verify disk type and machine-family compatibility together. With no hard family selector, legacy PD can cause Autopilot to select E2; explicitly requesting C3/E4 with unsupported `pd-standard` or `pd-ssd` can leave the Pod pending. Newer C3/E4 series require compatible Hyperdisk types such as `hyperdisk-balanced`.

### “Balanced” and “scale-out” can refer to different controls

- **Autopilot `Balanced` ComputeClass:** a workload-level compute option that provides a higher CPU/memory envelope and platform choices.
- **Standard cluster autoscaling profile `balanced`:** a cluster autoscaler profile that tends to retain more spare resources to reduce wait for new Pods. It trades some utilization/cost for faster scheduling and is not an Autopilot profile.
- **Balanced scale-out across zones:** a topology problem. Use replicas, topology spread constraints, Pod disruption budgets, and autoscaler/location settings. A compute class alone does not distribute replicas evenly across zones.

The built-in Autopilot classes are selected through `cloud.google.com/compute-class: Balanced` or `cloud.google.com/compute-class: Scale-Out`. `Balanced` provides a higher CPU/memory envelope; `Scale-Out` disables SMT and targets horizontal workloads. They are workload hardware profiles. The Standard cluster autoscaling `balanced` profile is about retaining spare cluster resources. Zone balancing is controlled separately through topology spread and eligible capacity.

For actual balancing, define eligible zones and a skew policy. `ScheduleAnyway` prefers a more even spread but can accept skew; `DoNotSchedule` enforces the limit and can leave Pods pending when a domain lacks capacity. Combine that policy with enough capacity in each failure domain.

## 3. AWS EKS: how to pass the instance type

There are two separate decisions:

1. **Provisioner/node pool:** decide which EC2 types the autoscaler is allowed to create.
2. **Pod scheduling:** decide which existing/provisionable nodes may run a given Pod.

A Pod `nodeSelector` does not create an EC2 instance by itself. Cluster Autoscaler can scale only a compatible node group; Karpenter/EKS Auto Mode can provision only types allowed by its NodePool/NodeClass and cloud capacity.

### Managed node groups

Pass allowed EC2 instance types when creating/updating the EKS managed node group (`instanceTypes` in the API/CLI/SDK/IaC). For Spot, use several compatible instance types to increase the number of capacity pools. Keep CPU and memory shapes similar when using Cluster Autoscaler so each new node provides comparable schedulable capacity.

If the launch template itself specifies an instance type, do not also pass `instanceTypes` through the EKS node-group API. For a Spot node group that uses a custom launch template, pass multiple types through the node group API rather than fixing one type in the launch template.

### Karpenter-style flexible pool

The following shows the intent of a flexible pool; provider APIs and label support vary between upstream Karpenter and EKS Auto Mode, so match the manifest to the installed provisioner/version:

```yaml
requirements:
  - key: kubernetes.io/arch
    operator: In
    values: [amd64]
  - key: karpenter.k8s.aws/instance-category
    operator: In
    values: [c, m]
  - key: karpenter.k8s.aws/instance-generation
    operator: Gt
    values: ["5"]
  - key: topology.kubernetes.io/zone
    operator: In
    values: [us-west-2a, us-west-2b, us-west-2c]
  - key: karpenter.sh/capacity-type
    operator: In
    values: [spot, on-demand]
```

This leaves multiple sizes/families available. Use a dedicated GPU pool, memory-optimized pool, or architecture-specific pool when justified. For production-critical workloads, decide whether Spot interruption is acceptable and whether on-demand fallback is configured.

### Pod-side placement

Use labels actually present on the nodes. Typical labels include `node.kubernetes.io/instance-type`, `kubernetes.io/arch`, `topology.kubernetes.io/zone`, and provider/provisioner labels such as capacity type or node-pool name. Labels differ across managed node groups, Karpenter, and EKS Auto Mode; inspect `kubectl get nodes --show-labels` rather than assuming a label is universal.

```yaml
spec:
  nodeSelector:
    kubernetes.io/arch: amd64
    workload.example.com/class: latency-sensitive
```

Prefer stable workload labels over exact EC2 instance names. Use required affinity only for hard needs; use preferred affinity for soft preferences. Add tolerations when a specialized pool is tainted, and topology spread for replica placement.

### Graviton: why it can cost less, and how to prove the savings

Graviton is AWS's Arm based processor family for EC2. There are two separate savings mechanisms:

1. **Lower instance price:** comparable Graviton EC2 types can have a lower hourly price than x86 alternatives. AWS currently advertises up to 20% lower cost for comparable instances; the exact gap depends on family, size, Region, operating system, and purchase option.
2. **More useful work for the spend:** a workload may process more requests per dollar because the CPU, memory, and network configuration fits it better. AWS advertises up to 40% better price performance for some workloads. Treat that as a vendor upper bound, not a forecast for your service.

The business comparison is **cost per successful unit of work**, not just hourly node price. Include licensing, build/test effort, image pulls, startup time, utilization, and any change in replica count. Graviton uses Arm64, so every application image, sidecar, native library, agent, and vendor dependency must support that architecture. A cheaper node that cannot run the workload has no savings value.

```mermaid
flowchart LR
    CANDIDATE[Select representative service] --> COMPAT[Check Arm64 support: app, base image, native libs, sidecars]
    COMPAT -->|No| BLOCK[Keep x86 or plan dependency upgrade]
    COMPAT -->|Yes| BUILD[Build and publish Arm64 or multi-arch image]
    BUILD --> CANARY[Run same workload on x86 and Graviton]
    CANARY --> MEASURE[Compare throughput, p95/p99, errors, CPU, memory, and startup]
    MEASURE --> COST[Calculate cost per successful request/job]
    COST -->|SLO passes and unit cost falls| ROLL[Expand by workload cohort]
    COST -->|SLO or cost regresses| TUNE[Profile, right-size, or roll back]
```

#### Graviton interview drills

**G1. Why might you choose Graviton instead of an x86 EC2 instance?**

**Answer:** I would evaluate it when the workload is Linux based and its full software stack supports Arm64. Graviton can have a lower instance price and can deliver more throughput for the same spend, but the result is workload-specific. I would compare matched instance shapes and measure cost per successful request while holding the workload, SLO, and load constant.

**G2. Your API team says moving to Graviton will save 20%. What evidence do you ask for?**

**Answer:** First clarify whether 20% refers to hourly instance price or total service cost. Then run a representative canary and compare throughput, p95/p99 latency, error rate, CPU throttling, memory, startup time, and downstream load. Recalculate the number of replicas needed to meet the same SLO, then include licensing, CI/build changes, and operational costs. Roll out only if the measured unit cost improves without degrading the SLO.

**G3. How do you run x86 and Graviton nodes in one EKS cluster safely?**

**Answer:** Publish multi-architecture images (or separate architecture-specific image references), create node pools that advertise their actual architecture, and use `kubernetes.io/arch` node affinity or selectors when a workload has a hard requirement. Keep a workload on one architecture during a comparison so performance results are interpretable. Check DaemonSets, observability agents, admission webhooks, and third-party images too; one x86-only sidecar can block an otherwise compatible Pod.

Example hard placement for an Arm64-only image:

```yaml
spec:
  nodeSelector:
    kubernetes.io/arch: arm64
```

For a multi-architecture image, Kubernetes can schedule to either compatible architecture; provisioner requirements still determine which node types can be created. Avoid allowing both architectures for one workload until the image manifest and runtime dependencies have been verified.

**G4. A Pod moved to an Arm node and now reports `exec format error`. What do you check?**

**Answer:** Check the node architecture with `kubectl get nodes -L kubernetes.io/arch`, inspect the image's published manifest list, and verify the selected image layer is `arm64`. Then inspect every init container and sidecar, plus native binaries or dynamically loaded libraries inside the application image. If the image is x86-only, publish an Arm64 or multi-arch build, or constrain the Pod to `amd64` until that work is complete.

**G5. How do you calculate whether the migration reduced cost?**

**Answer:** Use the same time window and workload mix. Calculate:

\[
\text{cost per million successful requests} = \frac{\text{compute + architecture-specific operating costs}}{\text{successful requests}} \times 1{,}000{,}000
\]

For example, if an x86 fleet costs $1.00/hour and serves 1,000 requests/second at the target SLO, its compute cost is about $0.278 per million requests. If a Graviton fleet costs $0.80/hour and serves 1,200 requests/second at the same SLO, it costs about $0.185 per million: roughly 33% lower compute cost per request. These are illustrative numbers; use measured throughput and current regional prices, and include non-compute costs before claiming total savings.

**G6. A dependency is available only as an x86 binary, but Graviton nodes are cheaper. What do you do?**

**Answer:** Do not force that workload onto Arm. Keep it on an x86 node pool and schedule it using `kubernetes.io/arch: amd64` or an equivalent required affinity. Check whether the vendor has an Arm64 build or whether the dependency can be replaced. Migrate only after compatibility, support, and performance are proven; a mixed-architecture cluster lets compatible services adopt Graviton independently.

**G7. Would you put Graviton and x86 instance types in one Karpenter pool?**

**Answer:** Only if the workload images support both architectures and the performance difference is acceptable. For a clean cost/performance experiment, use separate pools or constrain each canary cohort so placement is known. If the objective is flexible capacity, multi-arch images let Karpenter choose among compatible options, but monitor per-architecture latency and cost and avoid silently mixing performance profiles for latency-critical services.

**G8. When might Graviton fail to reduce the bill even if the node price is lower?**

**Answer:** Savings can disappear if the workload needs more Arm nodes to meet its SLO, has per-core or architecture-based licensing, depends on unsupported native software, suffers longer startup/image-pull times, or remains underutilized. Compare the full service cost and capacity required at the same reliability target, not the list price of one instance.

## 4. PDB vs. PriorityClass: protect service during disruption

These are separate controls and neither replaces replicas, capacity, or topology-aware placement.

| Control | Main purpose | Takes effect when | Does not guarantee |
|---|---|---|---|
| **PodDisruptionBudget (PDB)** | Limits simultaneous voluntary disruptions to selected Pods | An actor uses the Eviction API, such as a node drain | Protection from node failure, direct deletion, Deployment rollout limits, or enough capacity to reschedule |
| **PriorityClass** | Orders Pods in the scheduler queue; may allow preemption of lower-priority Pods | A Pod is waiting to be scheduled and has a higher configured priority | Reserved capacity, a particular node, or protection from eviction |

A PDB uses `minAvailable` or `maxUnavailable` to express how many selected replicas may be unavailable due to voluntary eviction. Drains and autoscaler scale-down can pause when the remaining budget is zero. Involuntary failures still happen and count against availability. Directly deleting a Pod or its owning Deployment bypasses the Eviction API; a Deployment's rolling-update behavior is controlled by its own rollout settings, not by the PDB.

A `PriorityClass` maps a non-namespaced class name to an integer priority. Higher-priority pending Pods are considered earlier. If a Pod cannot fit, the scheduler may preempt lower-priority Pods; a non-preempting class can use `preemptionPolicy: Never`. Priority does not add nodes by itself. A cluster autoscaler can add capacity only if a configured node group or provisioner can satisfy the Pod.

```mermaid
flowchart LR
    PC[PriorityClass] --> QUEUE[Scheduler orders pending Pods]
    QUEUE --> FIT{Feasible node?}
    FIT -- Yes --> RUN[Schedule Pod]
    FIT -- No --> PREEMPT[May preempt lower-priority Pods]
    PREEMPT --> PDB[PDB can influence victim choice, not guarantee protection]
    FIT -- No --> CA[Autoscaler may add configured capacity]
    CA --> FIT
    DRAIN[Drain / voluntary eviction] --> EVICT[Eviction API]
    EVICT --> BUDGET{PDB allows disruption?}
    BUDGET -- Yes --> TERMINATE[Evict Pod]
    BUDGET -- No --> WAIT[Block or retry eviction]
```

Example PDB for a three-replica service:

```yaml
apiVersion: policy/v1
kind: PodDisruptionBudget
metadata:
  name: payments
spec:
  minAvailable: 2
  selector:
    matchLabels:
      app: payments
```

Example PriorityClass and workload reference:

```yaml
apiVersion: scheduling.k8s.io/v1
kind: PriorityClass
metadata:
  name: critical-service
value: 100000
globalDefault: false
preemptionPolicy: PreemptLowerPriority
description: "For approved customer-critical workloads."
```

```yaml
spec:
  priorityClassName: critical-service
```

Use a documented priority policy and restrict who can assign high-priority classes. Avoid application use of Kubernetes' reserved `system-*` classes. Before node maintenance, check the PDB's selected Pods and `disruptionsAllowed`; if it is zero, add healthy replicas or capacity, or deliberately change the maintenance plan rather than bypassing the budget.

See the Kubernetes documentation for [Pod disruptions and PDBs](https://kubernetes.io/docs/concepts/workloads/pods/disruptions/) and [Pod priority and preemption](https://kubernetes.io/docs/concepts/scheduling-eviction/pod-priority-preemption/).

## 5. GCS bucket options: choose by access, location, and recovery

### Location and class are separate choices

| Decision | Options | Choose based on |
|---|---|---|
| Location | Region, dual-region, multi-region; zonal Rapid Bucket in supported use cases | Latency, residency, availability, replication, compute locality, and price |
| Storage class | Standard, Nearline, Coldline, Archive; Rapid for supported zonal buckets | Expected read frequency, retrieval fees, minimum storage duration, and access latency |
| Class management | Fixed class or Autoclass | Predictability versus automatic transitions based on access pattern |

Location is a placement/residency decision, not just a latency setting. Dual/multi-region buckets replicate across regions and have different pricing and data placement properties. Colocate compute and data when latency and transfer cost matter. Choose bucket location at design time; relocation is a planned data operation, not a routine toggle.

### Protection and access controls

- **Uniform bucket-level access:** use IAM consistently at bucket/project scope; it disables object/bucket ACLs. Plan migration because ACL-only grants stop working, and the setting becomes non-disableable after it has been enabled continuously for 90 days.
- **Public access prevention:** block accidental public exposure where public objects are not required.
- **Soft delete:** recover recently deleted data during the configured retention period; it is not a substitute for an isolated backup or protection from every account compromise.
- **Object versioning:** retain noncurrent versions after overwrite/delete. Add lifecycle rules to remove old versions or storage can grow without bound.
- **Lifecycle management:** transition or delete objects based on age, state, or other supported conditions. Test rules against sample data before broad rollout.
- **Retention policy/holds:** prevent deletion or replacement for a required period. A locked retention policy has compliance implications; apply deliberately.
- **Encryption:** Google-managed encryption is default; use CMEK where key control or policy requires it. Ensure the application and recovery process can access the key.

### Give workloads bucket access without static keys

Use a distinct Kubernetes ServiceAccount for each workload and grant only the bucket permissions it needs. On GKE, Workload Identity Federation for GKE lets that Kubernetes identity access Google Cloud APIs through IAM. On EKS, use EKS Pod Identity or IAM Roles for Service Accounts (IRSA) to associate a Kubernetes ServiceAccount with a narrowly scoped IAM role. Both approaches avoid storing long-lived cloud key files in Kubernetes Secrets.

```mermaid
flowchart LR
    POD[Application Pod] --> KSA[Kubernetes ServiceAccount]
    KSA -->|federated, short-lived identity| IAM[Cloud IAM role / principal]
    IAM -->|least-privilege object permissions| BUCKET[(GCS bucket or S3 bucket)]
    IAM -. audit logs .-> LOG[Cloud audit trail]
```

The Pod identity is separate from the node identity. Avoid granting broad bucket access to the entire node pool, and check that the application cannot fall back to a more powerful node credential. Test both allowed and denied object operations, and verify the principal in cloud audit logs. On GKE, direct resource access is supported for most Google Cloud APIs; service account impersonation can be used where API limitations require it. On EKS, choose Pod Identity or IRSA based on cluster and account requirements.

## 6. Redis and database synchronization patterns

For a cache in front of a durable database, the database is usually the source of truth. Redis does not become the primary database merely because the application writes the cache first. A cache and relational database generally do not share one atomic transaction, so choose the inconsistency window and recovery behavior explicitly.

### Read patterns

**Cache-aside / lazy loading**

```mermaid
sequenceDiagram
    participant A as Application
    participant R as Redis
    participant D as Database
    A->>R: GET key
    alt Cache hit
        R-->>A: Value
    else Cache miss
        R-->>A: Miss
        A->>D: SELECT authoritative row
        D-->>A: Row + version
        A->>R: SET value with TTL
        A-->>A: Return row
    end
```

Advantages: simple, cache can be empty/rebuilt, and only hot data is loaded. Costs: first read is slower, stampedes can hit the database, and entries can be stale until invalidation/TTL.

**Read-through** moves the miss-loading responsibility into a cache abstraction/provider. It simplifies callers but requires that layer to own database lookup, serialization, errors, and invalidation behavior. It does not remove the consistency problem.

### Write patterns

| Pattern | Write order | Strength | Main risk |
|---|---|---|---|
| Cache-aside with invalidation | Commit DB, then delete cache key | Common, simple; DB remains authoritative | Invalidation can fail or race with a concurrent cache fill |
| Write-through | Commit/update DB and synchronously refresh cache before acknowledging | Lower stale-read window for that write path | Higher write latency; partial failure between stores still needs repair |
| Write-behind / write-back | Update cache, acknowledge, persist to DB asynchronously | Low foreground latency and can batch writes | Cache loss/backlog can lose acknowledged writes; ordering and replay are hard |
| Event-driven invalidation / CDC | Commit DB + outbox/change log, then consume event to invalidate/update cache | Reliable decoupling and works across services | Event lag creates temporary staleness; duplicates/order must be handled |

**Cache-aside write sequence:**

```mermaid
sequenceDiagram
    participant A as Application
    participant D as Database
    participant R as Redis
    A->>D: UPDATE row and commit
    D-->>A: Commit succeeds
    A->>R: DEL cache key
    R-->>A: Invalidation result
    Note over A,R: On delete failure, record/retry invalidation and rely on bounded TTL as a safety net
```

Do not delete the cache before the database commit: a concurrent reader could reload the old database value and repopulate the cache. Even deleting after commit has a race where a reader loads an old snapshot before the commit and writes it after invalidation. Mitigations include versioned values, compare-and-set/fencing tokens, outbox-driven invalidation, short TTLs, and read-through to the authoritative store for strict reads.

### How to choose

- Use **cache-aside + post-commit invalidation + TTL** for many read-heavy services when a bounded stale window is acceptable.
- Add **single-flight/request coalescing**, TTL jitter, and stale-while-revalidate where appropriate to protect the database from stampedes.
- Use **write-through** when cache freshness after acknowledged writes matters and added write latency is acceptable. Define what happens if DB succeeds and cache update fails.
- Use **write-behind** only when the business explicitly accepts the durability window and you can monitor queue depth, replay, ordering, and loss. Redis persistence/replication alone does not make an asynchronous database write atomic or equivalent to a committed DB transaction.
- Use **CDC or transactional outbox invalidation** across services or when direct dual writes are unreliable. Consumers must be idempotent and should use entity versions or ordered partitions when ordering matters.
- For money, inventory, authorization, or other correctness-critical reads, use the authoritative database/transactional service or a consistency strategy that proves the required guarantee. Do not depend on a best-effort cache invalidation.

## 7. Rapid diagnostic checklist

### Pod remains `Pending`

1. `kubectl describe pod` → inspect `FailedScheduling` events.
2. Confirm all selectors, affinities, tolerations, resource requests, topology constraints, and PVC zones can match at least one node.
3. Check whether the configured autoscaler can provision a node matching all those constraints.
4. Check GKE ComputeClass fallback/priority, quota, machine family and disk compatibility; or AWS NodePool/node-group instance types, labels, zones, capacity type, subnet/quota.
5. Remove accidental hard constraints, widen compatible instance families/zones, or request the correct class. Do not remove a real hardware/security requirement just to make the Pod run.

### Redis stale data or database overload

1. Compare cache hit/miss, evictions, TTLs, and Redis latency with database query rate/latency.
2. Check whether writes commit before invalidation and whether invalidation failures are retried/observed.
3. Look for stampedes, hot keys, stale repopulation races, and event lag.
4. Verify behavior after Redis restart/flush: bounded database load, safe cache warmup, and no dependency on cache as the durable source.
5. State the allowed staleness window and route correctness-critical operations accordingly.

## 8. Interview questions and concise answer cues

1. **Why is a Pod still Pending in Autopilot during a stockout?** A hard Pod requirement with no matching capacity remains unsatisfied. Check `FailedScheduling` and `FailedScaleUp` events, ComputeClass priority status, `whenUnsatisfiable`, quota, subnet IP space, zone, accelerator and storage compatibility. General-purpose platform capacity can resize flexibly, but it does not guarantee capacity for every constrained request.
2. **When would you use Balanced versus Scale-Out?** Balanced for a larger CPU/memory envelope and supported CPU platform choices; Scale-Out for its single-thread-per-core profile and horizontal workloads. Verify architecture/image compatibility and current backing options.
3. **Does `nodeSelector` create a node?** No. It constrains placement. A cluster autoscaler/provisioner must be configured to create matching capacity.
4. **How do you spread replicas across zones?** Define topology spread/anti-affinity and eligible zones, then ensure autoscaling, quotas, storage topology, and surviving capacity can honor the policy.
5. **How do you pass AWS instance types to EKS?** Define the allowed types in the managed node group or provisioner; schedule Pods using stable labels/requirements. Do not set a single type in a launch template and also pass a separate instance-type list.
6. **How do you choose a GCS bucket configuration?** Start from location/residency, latency, read frequency, retrieval economics, retention/recovery, and IAM policy; then set class/autoclass and lifecycle.
7. **How do you keep Redis synchronized with a database?** State the source of truth, write order, invalidation mechanism, stale window, failure repair, and cache-loss behavior. There is no generic atomic Redis+SQL commit.
8. **When is write-behind unacceptable?** When acknowledged data cannot be lost or delayed, such as ledger-like state, unless the write pipeline has a durable log and a separately proven recovery contract.
9. **How is a PDB different from a PriorityClass?** A PDB limits voluntary evictions; a PriorityClass orders scheduling and can allow preemption. Neither reserves capacity or guarantees availability.
10. **How should a Pod access GCS or S3?** Give it a dedicated Kubernetes ServiceAccount, federate that identity to a least-privilege cloud principal, and avoid long-lived key files or broad node roles. Verify access through cloud audit logs.
11. **How do ComputeClass priority rules handle a zonal stockout?** GKE tries compatible rules in order. `DoNotScaleUp` leaves the Pod pending if none can be met; `ScaleUpAnyway` allows default/alternate capacity subject to the Pod's own hard scheduling constraints. Set the policy explicitly and verify it against the cluster version.
12. **What changed in GKE 1.37 for pending ComputeClass workloads?** GKE 1.37 added the per-ComputeClass pending-Pod metric `kubernetes.io/autoscaler/cluster_pending_pods_per_ccc`. It helps show demand/reason; pair it with ComputeClass status and autoscaler visibility logs to identify why provisioning failed.

## Click-to-reveal practice

Try answering each scenario aloud before opening the answer. These native Markdown disclosures work in GitHub and most Markdown previews; no JavaScript or extra tooling is needed.

<details>
<summary>A GKE Autopilot Pod needs an exact machine family, but that capacity is unavailable. What happens?</summary>

A hard selector/affinity cannot be ignored. Without a fallback path, the Pod can remain `Pending` while scale-up fails or retries. A custom ComputeClass can try ordered alternatives if the Pod selects the class rather than separately pinning itself to the first family. `DoNotScaleUp` keeps the Pod pending when no rule is available; `ScaleUpAnyway` permits a last-resort default/alternate node, subject to the Pod's own constraints. Check events, ComputeClass status, quota, subnet IP space, zone capacity, and storage compatibility.

</details>

<details>
<summary>Does Autopilot `Balanced`, the Standard autoscaling profile `balanced`, or topology spread balance the same thing?</summary>

No. Autopilot `Balanced` is a workload compute class; the Standard autoscaling profile `balanced` retains more spare capacity; topology spread distributes matching Pods across eligible zones or nodes. Only the last one directly expresses replica placement balance.

</details>

<details>
<summary>A Pod has a high PriorityClass, but a node drain is blocked by its PDB. Does priority override the PDB?</summary>

No. Priority affects scheduling order and possible preemption. A PDB limits voluntary eviction through the Eviction API. If `disruptionsAllowed` is zero, add healthy replicas/capacity or change the maintenance plan; do not assume higher priority makes the drain safe.

</details>

<details>
<summary>Where do you configure an EKS EC2 type, and what should the Pod select?</summary>

Configure allowed instance types in the managed node group, launch-template path, or provisioner such as Karpenter. The Pod should normally select a stable workload label/affinity, not assume a `nodeSelector` will create an EC2 instance. Confirm the autoscaler can provision matching capacity.

</details>

<details>
<summary>A GCS bucket's access pattern is unknown and the data must be recoverable. What do you choose?</summary>

Evaluate Autoclass against an explicit class/lifecycle policy; choose the bucket location separately for residency and recovery needs. Add least-privilege IAM, public access prevention, and the required versioning/soft-delete/retention controls. Test restore—the storage class and encryption setting alone are not a recovery plan.

</details>

<details>
<summary>A service writes to its database and Redis cache. Which write pattern is the safe default?</summary>

For a cache, commonly commit the database first and then invalidate Redis, with a TTL as a backstop. This is still eventually consistent and has stale-fill races. Use an outbox/CDC path for reliable asynchronous invalidation when needed; reserve write-behind for workloads with an explicitly accepted durability window.

</details>

## Senior platform and stateful-workload interview questions

1. **A GKE Autopilot Pod requests a specialized machine type and stays Pending during a zonal stockout. How do you decide whether to wait, fall back, or redesign?**

   Confirm the exact scheduler/autoscaler event, quota, zone, ComputeClass, resource shape, accelerator requirements, and storage compatibility. Determine whether alternate hardware meets the workload's CPU architecture, memory, performance, licensing, and cost requirements. If it does, define an ordered fallback class and unsatisfiable behavior; if it does not, preserve the strict requirement and design capacity/replicas across zones. Test fallback and migration behavior rather than assuming it.

2. **You need ARM savings on EKS, but some images only support x86. How do you roll out Graviton safely?**

   Inventory image manifests, native libraries, sidecars, agents, and build pipelines for multi-architecture support. Benchmark representative CPU/memory and network/storage behavior, then schedule compatible workloads using node labels/affinity and architecture-aware images. Use a small canary pool, compare cost per successful request and tail latency, and retain x86 capacity for incompatible workloads with an explicit migration plan.

3. **A workload needs a GCS bucket for regulated records. What choices do you make before creating it?**

   Define access frequency, retrieval latency, retention, residency, RPO, and recovery requirements. Choose location and storage class separately, then configure uniform access/IAM, encryption, public-access prevention, versioning/retention policy, lifecycle, and audit logging. Grant workload identity rather than static keys, test restore/deletion protection, and estimate total storage plus operation/retrieval costs.

4. **A Redis cache occasionally returns an old value after a database update. How do you prevent and repair stale data?**

   Identify the write order and stale-resurrection race. Commit the database transaction first, then reliably publish an outbox/CDC event to invalidate or refresh Redis; make consumers idempotent and version-aware. Use TTL as a bound, not a consistency guarantee. For strict read-after-write, return the committed value or bypass cache, and monitor event lag, failed invalidations, and reconciliation drift.

## References

- [Kubernetes Pod assignment](https://kubernetes.io/docs/concepts/scheduling-eviction/assign-pod-node/), [taints and tolerations](https://kubernetes.io/docs/concepts/scheduling-eviction/taint-and-toleration/), and [topology spread](https://kubernetes.io/docs/concepts/scheduling-eviction/topology-spread-constraints/).
- GKE [Balanced and Scale-Out classes](https://docs.cloud.google.com/kubernetes-engine/docs/concepts/balanced-scale-out-autopilot), [Autopilot overview and container-optimized platform](https://docs.cloud.google.com/kubernetes-engine/docs/concepts/autopilot-overview), [custom ComputeClasses and fallback priorities](https://docs.cloud.google.com/kubernetes-engine/docs/concepts/about-custom-compute-classes), [ComputeClass best practices](https://docs.cloud.google.com/kubernetes-engine/docs/best-practices/computeclasses), [ComputeClass troubleshooting](https://docs.cloud.google.com/kubernetes-engine/docs/troubleshooting/custom-computeclass), [Autopilot stockout and disk troubleshooting](https://docs.cloud.google.com/kubernetes-engine/docs/troubleshooting/autopilot-clusters), [ComputeClass metrics](https://docs.cloud.google.com/kubernetes-engine/docs/how-to/cluster-autoscaler-visibility), [GKE 1.37.1 known issue](https://docs.cloud.google.com/kubernetes-engine/docs/troubleshooting/known-issues), and [Autopilot machine-series selection](https://docs.cloud.google.com/kubernetes-engine/docs/how-to/performance-pods).
- EKS [managed node groups](https://docs.aws.amazon.com/eks/latest/userguide/managed-node-groups.html), [launch templates](https://docs.aws.amazon.com/eks/latest/userguide/launch-templates.html), and [EKS Auto Mode NodePools](https://docs.aws.amazon.com/eks/latest/userguide/create-node-pool.html).
- Graviton [price/performance overview](https://aws.amazon.com/ec2/graviton/) and [EKS compute cost optimization guidance](https://docs.aws.amazon.com/eks/latest/best-practices/cost-opt-compute.html); use the [EC2 On-Demand pricing page](https://aws.amazon.com/ec2/pricing/on-demand/) for current regional prices.
- Cloud Storage [locations](https://docs.cloud.google.com/storage/docs/locations), [storage classes](https://docs.cloud.google.com/storage/docs/storage-classes), [uniform bucket-level access](https://docs.cloud.google.com/storage/docs/uniform-bucket-level-access), [object versioning](https://docs.cloud.google.com/storage/docs/object-versioning), [soft delete](https://docs.cloud.google.com/storage/docs/soft-delete), and [lifecycle management](https://docs.cloud.google.com/storage/docs/lifecycle).
- Workload identity: [Workload Identity Federation for GKE](https://docs.cloud.google.com/kubernetes-engine/docs/concepts/workload-identity), [EKS Pod Identity](https://docs.aws.amazon.com/eks/latest/userguide/pod-id-association.html), and [IAM Roles for Service Accounts (IRSA)](https://docs.aws.amazon.com/eks/latest/userguide/iam-roles-for-service-accounts.html).
- Redis caching: [AWS database caching strategies](https://docs.aws.amazon.com/whitepapers/latest/database-caching-strategies-using-redis/types-of-database-caching.html) and [ElastiCache caching strategies](https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/Strategies.html).
