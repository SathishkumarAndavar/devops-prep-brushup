# Capacity Engineering, Performance, Reliability and Principal Leadership — Q171–Q180

> **Provenance: reconstructed supplemental edition.** These questions extend the recovered Batch 16 topic scope. They are newly written practice material, not a verbatim copy of the historical Batch 16 response.

## Autoscaling and overload at a glance

```mermaid
flowchart LR
    D[Demand signal] --> A[Autoscaler decision]
    A --> P[Pod scheduling]
    P --> N[Node capacity / quota]
    N --> W[Startup and readiness]
    W --> S[Serve bounded concurrency]
    S --> G{Dependencies within budget?}
    G -- Yes --> T[Meet latency and error SLO]
    G -- No --> X[Backpressure, shed, or degrade]
    X --> T
```

Scaling adds capacity only after a control-loop delay. Protect the service during that delay with warm capacity, admission control, bounded queues, and dependency-aware limits.

## Q171. How should autoscaling decisions be made for a Kubernetes service?

**Answer**

Choose a scaling signal that represents demand and the service's actual bottleneck. CPU is useful for CPU-bound workloads, but it is often a poor proxy for queue-driven workers, I/O-bound services, or workloads constrained by a downstream dependency.

A robust design considers:
- A demand signal such as requests per second, concurrent requests, queue depth, or oldest-message age.
- Resource signals such as CPU, memory, throttling, and network saturation.
- The service's measured safe throughput per replica.
- Scale-up and scale-down stabilization windows.
- Pod startup time, image-pull time, readiness delay, and cluster node provisioning time.
- Maximum replica limits and downstream dependency budgets.

For a queue consumer, a first approximation is:

\[
\text{replicas} = \left\lceil \frac{\text{backlog}}{\text{target backlog per replica}} \right\rceil
\]

**Plain English:** Required consumer replicas = backlog size ÷ the backlog one replica is expected to handle, rounded up.

Example: if the queue has 1,000 messages and the target is 200 messages per replica:

\[
\text{replicas} = \left\lceil \frac{1000}{200} \right\rceil = 5
\]

So start with **5 replicas**, then validate processing time, partition count, and downstream capacity. This is a simplified sizing rule, not a guarantee that five replicas will drain the queue within a particular deadline.

This must be bounded by consumer partition count and downstream capacity. Scaling consumers beyond the number of useful partitions may not improve throughput and can increase contention.

**Kubernetes example — HPA using CPU utilization:**

\`\`\`yaml
apiVersion: autoscaling/v2
kind: HorizontalPodAutoscaler
metadata:
  name: checkout-api
spec:
  scaleTargetRef:
    apiVersion: apps/v1
    kind: Deployment
    name: checkout-api
  minReplicas: 4
  maxReplicas: 30
  behavior:
    scaleUp:
      stabilizationWindowSeconds: 0
      policies:
        - type: Percent
          value: 100
          periodSeconds: 60
    scaleDown:
      stabilizationWindowSeconds: 300
      policies:
        - type: Percent
          value: 20
          periodSeconds: 60
  metrics:
    - type: Resource
      resource:
        name: cpu
        target:
          type: Utilization
          averageUtilization: 65
\`\`\`

This example assumes CPU is a meaningful demand signal and that resource requests are correctly set. For request rate or queue depth, configure an appropriate custom/external metrics adapter and validate metric freshness.

## Q172. Why does autoscaling sometimes fail during a sudden traffic spike?

**Answer**

Autoscaling is reactive and has a control-loop delay. The metric must be collected, evaluated, acted on, scheduled, and made ready before new capacity serves traffic.

Common contributors:
- Metrics scrape or aggregation delay.
- HPA evaluation and stabilization behavior.
- Insufficient cluster node capacity.
- Cluster Autoscaler or node provisioning delay.
- Slow image pulls, initialization, JVM warm-up, or cache population.
- Readiness probes that become healthy before the application is truly warmed up.
- Quota limits or cloud-provider capacity constraints.

Mitigations include predictive or scheduled scaling for known peaks, a warm minimum replica count, faster but safe startup, pre-pulled images, capacity reservations, and admission control. Test the complete scale-out path under load; an HPA configuration alone does not prove that capacity will arrive in time.

### Follow-up: What does balanced scale-out mean across zones?

**Answer**

Separate two controls that are often confused:

1. **Pod placement balance:** `topologySpreadConstraints` asks the scheduler to distribute matching Pods across zones or nodes. `maxSkew: 1` aims to keep eligible domains close in replica count. With `whenUnsatisfiable: DoNotSchedule`, a Pod can remain Pending if the required balance cannot be met.
2. **Node-group balance:** the cluster autoscaler chooses which node group or Availability Zone to grow. On AWS Cluster Autoscaler, `--balance-similar-node-groups` can balance similar groups; groups must actually be comparable and configured for discovery. This does not guarantee identical live node counts when capacity, quotas, Pod constraints, or instance availability differ.

```mermaid
flowchart LR
    HPA[HPA creates replicas] --> SCHED[Scheduler applies topology spread]
    SCHED -->|No feasible node| PENDING[Pod remains Pending]
    PENDING --> CA[Cluster autoscaler evaluates eligible groups]
    CA --> AZ[Scale a feasible zone / node group]
    AZ --> READY[Node joins and Pod becomes schedulable]
    READY --> SCHED
```

For example, a zonal spread rule balances **Pods**, while a node-group autoscaler balances **compute capacity**. Both are needed for resilient scale-out; neither can create capacity when the zone is out of quota or the required instance type is unavailable. Verify Pod counts by zone, pending events, node-group sizes, subnet IP headroom, and per-zone capacity. For stateful EKS workloads using zonal EBS volumes, follow the EKS guidance for AZ-scoped node groups and balancing similar groups.

For GKE Autopilot, node provisioning behavior depends on the Pod constraints and any ComputeClass priority/fallback rules. See the [node selection, cloud storage, and cache guide](../../read.html?path=preparation/13-node-selection-storage-cache.md) for GKE `Pending` cases, GCS choices, AWS instance-type examples, and PDB vs. PriorityClass.

## Q173. How do you troubleshoot Kubernetes memory pressure and OOMKilled containers?

**Answer**

First distinguish container-level OOM from node-level memory pressure.

1. Inspect pod status, previous container state, events, and restart count.
2. Compare working set, RSS, heap, cache, and container memory limit over time.
3. Check whether usage grows steadily (possible leak), spikes during traffic, or rises during startup.
4. Inspect node memory pressure, eviction events, and competing workloads.
5. For managed runtimes, inspect heap, native memory, direct buffers, thread stacks, and garbage collection.
6. Review recent deployment, configuration, request-size, and traffic-mix changes.

Useful commands:

\`\`\`bash
kubectl describe pod <pod> -n <namespace>
kubectl get events -n <namespace> --sort-by=.lastTimestamp
kubectl top pod <pod> -n <namespace> --containers
kubectl describe node <node>
\`\`\`

Do not simply raise the memory limit without understanding the growth pattern. Larger limits can delay failure but may increase node pressure and reduce scheduling density. Set requests from observed steady-state and burst requirements, then validate limits under stress and soak tests.

## Q174. What is load shedding, and when should a service use it?

**Answer**

Load shedding deliberately rejects or defers lower-priority work when demand exceeds safe capacity, protecting the service from cascading failure.

A good policy:
- Defines priority classes and customer impact.
- Rejects early, before expensive work or resource allocation.
- Returns explicit retry guidance where safe.
- Avoids retry storms by using backoff and jitter.
- Preserves critical control-plane, health, and recovery operations.
- Emits metrics for shed requests by reason and priority.

Examples include rejecting excess requests with HTTP 429 or 503, limiting expensive report generation, and pausing noncritical background jobs.

Load shedding is not a substitute for capacity planning. It is a safety mechanism that keeps the system within a recoverable operating envelope.

## Q175. How do you design graceful degradation?

**Answer**

Identify which capabilities are essential and which can be reduced or temporarily disabled under stress.

Examples:
- Serve cached or slightly stale read data when a noncritical dependency is unavailable.
- Disable recommendations while preserving checkout.
- Queue non-urgent work instead of processing synchronously.
- Reduce expensive enrichment or personalization.
- Switch to a simpler response path when a downstream service is slow.

Define degradation modes before an incident. Each mode should have an entry condition, an owner, an observable state, and a recovery condition. Test that degraded behavior does not violate data integrity, security, or contractual requirements.

A feature flag can control a degradation mode, but it should have safe defaults, auditability, and an operational runbook. Avoid hidden fallback behavior that silently returns incorrect data.

## Q176. What causes retry amplification, and how do you prevent it?

**Answer**

When a dependency slows down, clients may time out and retry. The retry traffic adds load to the already struggling dependency, causing more timeouts and more retries. Retries across multiple layers can multiply dramatically.

Controls:
- Set an end-to-end deadline and propagate remaining time.
- Retry only operations that are safe to retry or protected by idempotency keys.
- Use bounded attempts, exponential backoff, and jitter.
- Retry at one deliberate layer rather than at every layer.
- Apply circuit breakers, concurrency limits, and bulkheads.
- Distinguish transient failures from permanent validation or authorization errors.
- Monitor retry rate separately from original request rate.

Retries should consume a defined portion of the dependency's capacity budget. A retry policy without a deadline or budget can turn a partial outage into a total outage.

## Q177. Why is p99 latency important, and how can it be improved?

**Answer**

Averages hide tail behavior. A small fraction of requests can be extremely slow because of queueing, garbage collection, lock contention, noisy neighbors, cold caches, network retransmission, or slow dependencies.

Investigate:
- Latency by endpoint, region, tenant, and dependency.
- Queue wait versus service execution time.
- Thread-pool and connection-pool wait.
- Garbage-collection pauses and allocation rates.
- Slow queries, locks, and hot partitions.
- Retry and timeout behavior.
- Variance between instances and nodes.

Use histograms with consistent buckets and aggregate them correctly. Do not average per-instance p99 values to obtain a fleet p99. Tail latency may also be affected by fan-out: a request that waits for many parallel dependencies inherits the slowest critical branch.

## Q178. How do you choose concurrency limits for a service?

**Answer**

Determine the maximum in-flight work that the service can process while meeting latency and dependency constraints.

Use load tests to find the concurrency point where throughput stops increasing or latency begins rising sharply. Set limits per resource boundary: request handlers, database connections, outbound calls, queue consumers, and expensive operations.

A concurrency limit should be paired with:
- A bounded waiting queue.
- A queue-wait deadline.
- Cancellation propagation.
- Per-tenant fairness where appropriate.
- Separate pools for critical and noncritical work.
- Metrics for active, queued, rejected, and timed-out work.

Avoid unlimited queues. They convert overload into long latency and memory pressure, and often cause requests to expire after consuming resources.

## Q179. How do you test capacity when a downstream dependency is degraded?

**Answer**

Test dependency behavior as a first-class workload dimension. In a controlled environment, introduce realistic latency, errors, throttling, and partial unavailability.

Observe whether:
- Connection pools exhaust.
- Queues grow without bound.
- Retries amplify load.
- Thread pools become blocked.
- Circuit breakers open and recover correctly.
- Bulkheads protect unrelated operations.
- The service returns a bounded and useful error.
- Recovery causes a thundering herd.

Use fault injection only with explicit scope, safety limits, monitoring, and rollback. A successful steady-state load test does not demonstrate resilience to a slow dependency.

## Q180. How do you balance spare capacity against infrastructure cost?

**Answer**

Treat spare capacity as an explicit reliability investment, not waste by default. Too little headroom increases queueing, tail latency, and failure risk; too much headroom can be expensive and may conceal inefficient resource allocation.

Make the decision using:
- The service's SLO and error-budget policy.
- Demand variability and forecast confidence.
- Scale-out and recovery time.
- Required zone or region failure tolerance.
- Resource reservation and quota constraints.
- Cost per unit of successful work.
- The impact of overload on customers and dependent services.

Compare scenarios such as normal peak, seasonal peak, one-zone loss, and dependency degradation. Present the cost and risk of each option to stakeholders, including what customer behavior changes if the cheaper option is selected.

**Principal-level expectation:** explain the trade-off, document assumptions, assign an owner to revisit the decision, and connect capacity investment to measurable customer outcomes.

---

## Follow-on questions

Q181–Q190 cover multi-region capacity, disaster-recovery capacity, failover traffic surges, regional quotas, replication lag, cache warming, capacity-aware routing, dependency budgets, chaos testing, and reliability reviews. Q191–Q200 continue with Principal-level prioritization, incident leadership, platform adoption, mentoring, and measurable organizational outcomes.

## Quick self-check

<details>
<summary>One zone fails during peak traffic. What makes scale-out genuinely balanced?</summary>

Spread eligible replicas across zones and verify that the remaining zones have enough schedulable capacity, quota, network, and storage-compatible nodes to absorb the load. Check provisioner constraints, topology spread, autoscaling lag, and dependency headroom. Balanced Pod placement alone does not create balanced compute capacity or guarantee recovery.

</details>
