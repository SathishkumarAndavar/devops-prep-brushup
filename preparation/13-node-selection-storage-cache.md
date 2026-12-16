# Scheduling, cloud storage, and Redis/database consistency

This guide answers practical platform questions that often get compressed into “which node type should I use?” or “how do I keep Redis in sync with the database?” The useful answer starts with the workload's hard requirements, then makes fallback and consistency behavior explicit.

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

For most general-purpose workloads, omit hardware selectors and let Autopilot choose from its container-optimized platform. If a workload needs a curated compute class, select it on the Pod template:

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

Autopilot's built-in classes currently include:

| Class | Intended shape | Key point |
|---|---|---|
| Default container-optimized platform | General-purpose web and medium-intensity batch workloads | GKE chooses compatible machine series and sizes based on requested resources |
| `Balanced` | Higher CPU/memory ceiling and additional CPU platform choices | Autopilot still manages the nodes; it is not a promise of one fixed machine type |
| `Scale-Out` | Workloads optimized for horizontal scale and single-thread-per-core behavior | Current backing families include Arm or x86 options; image architecture must match |
| Custom `ComputeClass` | Explicit machine-family priorities, architecture, zones, taints, or fallback policy | Use when built-in classes do not express the workload's real constraints |

For a specific machine family, Autopilot/ComputeClasses support provider-specific selectors such as `cloud.google.com/machine-family`, subject to the cluster version, class configuration, supported family, location, quota, and attached storage. For CPU architecture, use `kubernetes.io/arch` only when the image and all sidecars support that architecture.

For the built-in classes, current GKE documentation lists `Balanced` on N2/N2D (`amd64`) and `Scale-Out` on T2A (`arm64`) or T2D (`amd64`). These backing options can change; select the workload class for its stated behavior and re-check the support table before rollout.

### Correctly reason about `Pending` and fallback

The statement “Autopilot never drops a hardware request or runs it on incompatible hardware” is too broad. The result depends on which selector/class you use and the class's unsatisfied-rule behavior:

1. **Default general-purpose placement:** GKE picks a compatible platform. Some storage configurations can influence the family it chooses. For example, legacy Persistent Disk types can be incompatible with newer families; a workload without a hard family requirement might run on a compatible family instead.
2. **Explicit hard hardware requirement:** If a Pod requires a machine family, architecture, accelerator, Spot capacity, zone, or disk combination that cannot be provisioned, the Pod can remain `Pending` while GKE reports scheduling or scale-up failure.
3. **Custom ComputeClass priority rules:** GKE tries configured priorities. If the preferred capacity is unavailable, a later compatible rule can be used. Active migration can move workloads toward a higher-priority rule when it becomes available, with disruption implications.
4. **`whenUnsatisfiable`:** `DoNotScaleUp` means GKE does not scale a node for a Pod whose needs do not match the class's rules; the Pod remains pending. `ScaleUpAnyway` permits a fallback node outside those rules, so the Pod can run on default/alternate capacity. Choose based on whether the hardware is a strict correctness/performance requirement.
5. **Quota and physical capacity:** A valid selector does not guarantee that the cloud has quota or allocatable capacity in the selected region/zone. Check events and autoscaler/node auto-provisioning logs.

Storage compatibility is a common hidden constraint: explicitly requiring a newer family while attaching an unsupported legacy Persistent Disk can leave the Pod pending; omitting the family selector may let GKE choose an older compatible family. Validate node family, disk type, zone, CSI driver, and topology as one placement decision.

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

## 4. GCS bucket options: choose by access, location, and recovery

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

## 5. Redis and database synchronization patterns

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

## 6. Rapid diagnostic checklist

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

## 7. Interview questions and concise answer cues

1. **Why is a Pod still Pending in Autopilot?** Check `FailedScheduling`, selector and ComputeClass rules, `whenUnsatisfiable`, storage compatibility, resource limits, quota, location, and provider capacity. Autopilot may use a configured fallback, or leave the Pod pending; it is not one universal behavior.
2. **When would you use Balanced versus Scale-Out?** Balanced for a larger CPU/memory envelope and supported CPU platform choices; Scale-Out for its single-thread-per-core profile and horizontal workloads. Verify architecture/image compatibility and current backing options.
3. **Does `nodeSelector` create a node?** No. It constrains placement. A cluster autoscaler/provisioner must be configured to create matching capacity.
4. **How do you spread replicas across zones?** Define topology spread/anti-affinity and eligible zones, then ensure autoscaling, quotas, storage topology, and surviving capacity can honor the policy.
5. **How do you pass AWS instance types to EKS?** Define the allowed types in the managed node group or provisioner; schedule Pods using stable labels/requirements. Do not set a single type in a launch template and also pass a separate instance-type list.
6. **How do you choose a GCS bucket configuration?** Start from location/residency, latency, read frequency, retrieval economics, retention/recovery, and IAM policy; then set class/autoclass and lifecycle.
7. **How do you keep Redis synchronized with a database?** State the source of truth, write order, invalidation mechanism, stale window, failure repair, and cache-loss behavior. There is no generic atomic Redis+SQL commit.
8. **When is write-behind unacceptable?** When acknowledged data cannot be lost or delayed, such as ledger-like state, unless the write pipeline has a durable log and a separately proven recovery contract.
9. **How is a PDB different from a PriorityClass?** A PDB limits voluntary evictions; a PriorityClass orders scheduling and can allow preemption. Neither reserves capacity or guarantees availability.

### PDB vs. PriorityClass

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

## References

- [Kubernetes Pod assignment](https://kubernetes.io/docs/concepts/scheduling-eviction/assign-pod-node/), [taints and tolerations](https://kubernetes.io/docs/concepts/scheduling-eviction/taint-and-toleration/), and [topology spread](https://kubernetes.io/docs/concepts/scheduling-eviction/topology-spread-constraints/).
- GKE [Balanced and Scale-Out ComputeClasses](https://docs.cloud.google.com/kubernetes-engine/docs/concepts/balanced-scale-out-autopilot), [ComputeClasses and fallback behavior](https://docs.cloud.google.com/kubernetes-engine/docs/concepts/about-compute-classes), [Autopilot troubleshooting](https://docs.cloud.google.com/kubernetes-engine/docs/troubleshooting/autopilot-clusters), and [cluster autoscaling profiles](https://docs.cloud.google.com/kubernetes-engine/docs/concepts/cluster-autoscaler).
- EKS [managed node groups](https://docs.aws.amazon.com/eks/latest/userguide/managed-node-groups.html), [launch templates](https://docs.aws.amazon.com/eks/latest/userguide/launch-templates.html), and [EKS Auto Mode NodePools](https://docs.aws.amazon.com/eks/latest/userguide/create-node-pool.html).
- Cloud Storage [locations](https://docs.cloud.google.com/storage/docs/locations), [storage classes](https://docs.cloud.google.com/storage/docs/storage-classes), [uniform bucket-level access](https://docs.cloud.google.com/storage/docs/uniform-bucket-level-access), [object versioning](https://docs.cloud.google.com/storage/docs/object-versioning), [soft delete](https://docs.cloud.google.com/storage/docs/soft-delete), and [lifecycle management](https://docs.cloud.google.com/storage/docs/lifecycle).
- Redis caching: [AWS database caching strategies](https://docs.aws.amazon.com/whitepapers/latest/database-caching-strategies-using-redis/types-of-database-caching.html) and [ElastiCache caching strategies](https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/Strategies.html).
