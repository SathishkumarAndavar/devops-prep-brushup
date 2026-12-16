# Capacity, reliability, and technical leadership

## Capacity reasoning

Start with a workload unit and measure the cost of that unit. For a CPU-bound service:

\[
N = \left\lceil \frac{\lambda \cdot c}{u \cdot r} \right\rceil
\]

Here \(\lambda\) is demand per second, \(c\) is CPU-seconds per unit, \(u\) is target utilization as a fraction, and \(r\) is cores per replica. The estimate excludes memory, I/O, startup delay, shared dependencies, and failure headroom; validate those separately.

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

Related: [capacity Q161–Q200](../16-capacity-reliability-leadership/README.md), [Principal SRE bank](../phase-2-cloud-platform-sre-and-architecture/15-principal-sre-leadership/README.md), [answer framework](02-answer-frameworks.md).
