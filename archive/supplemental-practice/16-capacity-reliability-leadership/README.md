# Capacity, reliability, and Principal leadership

This supplemental Q161–Q200 study set covers workload sizing, overload control, multi-region capacity, reliability reviews, incident leadership, and technical influence. The installments are reconstructed practice material; use the provenance notes in each file when comparing them with historical batches. The autoscaling guide also includes a practical follow-up on balanced Kubernetes scale-out across zones.

## Study sequence

1. [Capacity engineering Q161–Q170](../../read.html?path=archive/supplemental-practice/16-capacity-reliability-leadership/01-capacity-engineering-q161-q170.md): model demand, measure resource cost, find the saturation knee, and size for a failure domain.
2. [Autoscaling and overload Q171–Q180](../../read.html?path=archive/supplemental-practice/16-capacity-reliability-leadership/02-autoscaling-overload-q171-q180.md): make scaling responsive while bounding concurrency, retries, and dependency load; includes balanced scale-out discussion.
3. [Multi-region and Principal leadership Q181–Q200](../../read.html?path=archive/supplemental-practice/16-capacity-reliability-leadership/03-multiregion-principal-leadership-q181-q200.md): plan surviving regional capacity, failover, and cross-team reliability work.
4. Review the [node selection, cloud storage, and cache guide](../../read.html?path=guides/13-node-selection-storage-cache.md) for GKE Autopilot, GCS buckets, EKS instance types, Redis/database consistency, and PDB vs. PriorityClass.

## Capacity planning flow

```mermaid
flowchart LR
    D[Demand and workload mix] --> M[Measure resource cost per work unit]
    M --> L[Load test representative traffic]
    L --> K[Find latency and saturation knee]
    K --> S[Size normal and peak capacity]
    S --> F[Test node, zone, or region loss]
    F --> B[Set scaling bounds and dependency budgets]
    B --> O[Observe production and rebaseline]
    O --> D
```

Use the loop with p95/p99 latency, queue depth, errors, and throttling alongside utilization. A replica count is valid only while shared dependencies and the surviving failure domains can carry the resulting load.

## Quick-glance map

```mermaid
flowchart TD
    Q[What is the workload?] --> M[Measure cost per work unit]
    M --> K[Find saturation knee]
    K --> H[Keep headroom for scale lag and failure]
    H --> S[Bound queues, retries, and concurrency]
    S --> R[Prove regional recovery and ownership]
    R --> V[Verify customer SLO and cost]
```

| Question range | Recall this first |
|---|---|
| Q161–Q170 | Demand × cost per unit; bottleneck and surviving capacity |
| Q171–Q180 | Scaling lag; bounded concurrency, queues, and retries |
| Q181–Q190 | Failover capacity; RTO/RPO, quotas, and replication lag |
| Q191–Q200 | Customer risk; explicit decision, ownership, and measurable outcome |

## Source diagrams for whiteboard practice

### Request path and shared bottlenecks

![Source diagram of an e-commerce request path through a gateway, services, queue, cache, database, and monitoring](../../resources/source-materials/visuals/ecommerce-request-architecture-p03.jpg)

**Discuss:** distinguish synchronous work from queued work; estimate capacity at each tier; bound database connections and retries; identify what degrades first during a traffic spike.

### Kubernetes capacity boundary

![Source diagram of a Kubernetes production architecture with control plane, worker nodes, ingress, workloads, and delivery tooling](../../resources/source-materials/visuals/kubernetes-production-architecture-p81.jpg)

**Discuss:** pod requests and limits, HPA signals, node provisioning delay, readiness, topology spread, and how much capacity remains after losing a node or zone.

### Multi-region failover

![Source diagram of primary and secondary regions with routing and replicated data](../../resources/source-materials/visuals/multiregion-disaster-recovery-p03.jpg)

**Discuss:** where writes are accepted, replication lag, failover authority, regional quota headroom, cache warm-up, and measured RTO/RPO. Treat the depicted provider choices as examples.

For the request and incident flow that complements these capacity topics, see [production request path diagrams](../../read.html?path=resources/diagrams/production-request-path.md). Browse all supplied source images in the [visual index](../../read.html?path=resources/source-materials/visuals/README.md).

<details>
<summary>Quick self-check: what must be true before you call a cluster scale-out balanced?</summary>

The workload replicas must be eligible to spread across the intended zones, and each surviving zone needs provisionable capacity, quota, network/storage compatibility, and dependency headroom. Verify scheduler events and actual placement after a zone-loss test; topology policy alone does not provision nodes.

</details>
