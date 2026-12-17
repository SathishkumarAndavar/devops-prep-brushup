# Capacity, reliability, and technical leadership

## Capacity reasoning

Start with a workload unit and measure the cost of that unit. For a CPU-bound service:

\[
N = \left\lceil \frac{\lambda \cdot c}{u \cdot r} \right\rceil
\]

Here \(\lambda\) is demand per second, \(c\) is CPU-seconds per unit, \(u\) is target utilization as a fraction, and \(r\) is cores per replica. The estimate excludes memory, I/O, startup delay, shared dependencies, and failure headroom; validate those separately.

## From estimate to tested capacity

```mermaid
flowchart LR
    U[Measure unit cost] --> L[Define load shape]
    L --> E[Estimate replica and dependency capacity]
    E --> X[Run representative load test]
    X --> C{Does tail latency stay in target?}
    C -- Yes --> F[Add failure and scale-up headroom]
    C -- No --> T[Find bottleneck and retry smaller test]
    F --> O[Monitor and revisit after workload changes]
```

A capacity answer should include the bottleneck order, not just replica count:

1. Arrival rate and workload mix.
2. CPU, memory, I/O, connection, and pool limits.
3. Database, queue, cache, and external-provider limits.
4. Scale-out and scale-up lag.
5. Failure headroom and quota for a permitted failure domain.
6. Cost and traffic-shedding behavior at overload.

### End-to-end scale-out path and its lag

```mermaid
flowchart LR
    ARRIVE[Incoming requests / events] --> LIMIT[Admission, rate limits, queue bounds]
    LIMIT --> WORK[Workload replicas]
    WORK --> POOL[Connection pools / concurrency limits]
    POOL --> DEP[Database, cache, queue, external API]
    SIGNAL[Demand signal: queue age, concurrency, or CPU] --> HPA[Workload autoscaler]
    HPA -->|replicas exceed ready capacity| SCHED[Scheduler sees unschedulable Pods]
    SCHED --> PROVISION[Node provisioner checks quota, zone, selectors, and stock]
    PROVISION --> READY[Node boot, image pull, startup, readiness]
    READY --> WORK
    POOL -. protect dependency budget .-> DEP
    DEP -->|saturation / throttling| LIMIT
```

**Read the delay explicitly:** metric collection → scaling decision → capacity request → VM boot → image pull → application warm-up → readiness. During that interval, bound queued work and protect the slowest dependency; adding replicas before downstream headroom exists can turn a traffic spike into a database outage.

| Signal | What it says | Pair it with |
|---|---|---|
| Utilization | Fraction of a resource in use | Queue depth, latency, throttling, and run queue |
| Saturation | Demand waiting or rejected | Work queue, pool waits, pending Pods, disk queue |
| Contention | Workloads interfere over a shared limit | Per-tenant or per-workload latency and resource controls |
| Throughput | Completed work over time | Error rate and latency percentiles |
| Headroom | Spare safe capacity | Failure-domain test and scale-up delay |

## Reliability leadership

At Principal level, describe a system-level outcome rather than a list of tools. Explain the customer or engineering problem, decision owner, options considered, evidence, rollout/adoption, measured result, and remaining risk. Show how standards help teams move safely without making a central platform team a gate for every change.

For a cross-team initiative, cover:

1. Scope and baseline: affected services, customer journeys, owners, and current risk.
2. Technical approach: architecture, migration sequence, compatibility, and rollback.
3. Adoption: paved road, documentation, support boundary, and exceptions process.
4. Measurement: reliability, lead time, toil, cost, or security outcomes with a clear definition.
5. Learning: what did not work, how feedback changed the plan, and what remains.

## Incident leadership

Assign incident roles early: incident lead, operations/technical lead, communications, and scribe as the incident size requires. Keep a timestamped record, state the current impact, and communicate the next update time. Mitigate safely, verify user-facing recovery, then lead the review and track action owners.

```mermaid
sequenceDiagram
    autonumber
    participant IC as Incident lead
    participant Ops as Technical lead / responders
    participant Comms as Communications
    participant Scribe as Scribe
    participant SLI as Customer SLI
    IC->>Ops: Set scope, roles, and one testable objective
    IC->>Comms: Share impact, audience, and next update time
    Ops->>Scribe: Send timestamped evidence and actions
    Ops->>Ops: Apply smallest safe, reversible mitigation
    Ops->>SLI: Check success, latency, and affected journeys
    SLI-->>IC: Recovery signal or continuing impact
    IC->>Comms: Communicate status and next decision
    IC->>Ops: Stabilize, then assign follow-up owners
    Scribe-->>IC: Timeline and decision record
```

The incident lead owns coordination and decisions; the technical lead owns investigation and execution. One person can hold multiple roles in a small incident, but separate communications from hands-on changes when the incident grows. Keep hypotheses and confirmed facts visibly distinct.

Related: [capacity Q161–Q200](../read.html?path=archive/supplemental-practice/16-capacity-reliability-leadership/README.md), [Principal SRE bank](../read.html?path=archive/historical/phase-2-cloud-platform-sre-and-architecture/15-principal-sre-leadership/README.md), [answer framework](../read.html?path=guides/02-answer-frameworks.md).

## Principal-level capacity and incident questions

1. **Your autoscaler adds nodes, but request latency keeps rising. What is your diagnosis path?**

   Check end-to-end demand and saturation across ingress, application, queue, database, and dependency tiers. Verify scale signals, provisioning lag, Pod startup/readiness, quotas, bin-packing, and downstream limits. Autoscaling can amplify load on a constrained database; use admission control, bounded queues, concurrency limits, and graceful degradation while adding capacity where the bottleneck actually sits.

2. **How do you size a new service when the product has no reliable traffic forecast?**

   Build low/base/peak scenarios from comparable traffic and user actions. State request mix, payload size, concurrency, cache behavior, and growth assumptions; estimate with Little's Law and safe measured throughput, then validate with load tests. Include one-zone failure, rollout surge, warm-up, and headroom. Instrument actual demand and schedule a recalibration after launch.

3. **A regional incident has unclear ownership and several teams are changing systems at once. How do you lead?**

   Establish an incident commander, communications lead, and technical workstream owners. State impact and known facts, create a timeline, stop conflicting changes, and select reversible mitigations tied to recovery signals. Give stakeholders a cadence, record decisions, and after stabilization separate contributing conditions from blame before assigning durable follow-up owners.

4. **A cost-reduction proposal saves 25% but removes redundancy. How do you assess it?**

   Compare marginal savings with failure impact, SLO/error budget, demand variability, recovery time, and the cost of lost work. Model ordinary and failure-mode capacity, validate with game days/load tests, and consider staged or reversible alternatives such as rightsizing, scheduling, or storage lifecycle changes. Present assumptions and residual risk to the accountable owner.

## Quick self-check

<details>
<summary>A queue backlog is growing. Should you immediately add consumer replicas?</summary>

Compare arrival rate with processing rate, oldest-message age, useful partition/concurrency limits, and downstream capacity. More consumers help only if the work can be parallelized and dependencies have headroom; otherwise they can amplify overload. Bound retries, shed or defer noncritical work, and state the recovery/catch-up target and its cost.

</details>
