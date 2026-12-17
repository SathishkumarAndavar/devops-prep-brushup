# Capacity Engineering, Performance, Reliability and Principal Leadership

> **Provenance: reconstructed supplemental edition.** The historical Batch 16 was previously delivered as Q161–Q200, but its complete verbatim text is not available in the current working context. This file therefore does not claim to reproduce the original wording. It starts a clearly labeled replacement study set based on the recovered Batch 16 topic scope. Replace or augment it when the original source can be recovered.

## Scope

Capacity planning, workload characterization, utilization and saturation, demand forecasting, performance diagnosis, load testing, resilience, SLOs, multi-region capacity, cost/reliability trade-offs, and Principal-level decision making.

## Capacity at a glance

```mermaid
flowchart LR
    D[Demand and mix] --> C[Cost per request/job]
    C --> B[Measure bottleneck and saturation knee]
    B --> H[Add peak and failure headroom]
    H --> L[Load test and validate SLO]
    L --> O[Observe production and rebaseline]
```

Read this file as a progression: **model demand → find the limiting resource → reserve failure headroom → prove the model under representative load**.

## Q161. How do you build a capacity model for a service?

**Answer**

Start with demand, resource cost per unit of demand, and the service's safe operating envelope. Avoid sizing from CPU utilization alone.

1. Define the workload unit: requests/second, jobs/minute, concurrent sessions, bytes ingested, or transactions/second.
2. Segment traffic by operation and request class. A read endpoint and a write endpoint may have very different CPU, memory, database, and network costs.
3. Measure resource cost per unit at representative load: CPU-seconds/request, bytes/request, database queries/request, and network bytes/request.
4. Establish the saturation point using controlled load tests. Observe throughput, p50/p95/p99 latency, queue depth, errors, throttling, and resource pressure.
5. Choose a safe operating point below the measured knee of the latency curve, leaving room for bursts and failures.
6. Model failure capacity: determine whether the remaining fleet can carry traffic after losing a node, zone, or region.
7. Revisit the model after material code, traffic-mix, data-size, or dependency changes.

A simple first-order estimate is:

\[
N = \left\lceil \frac{\lambda \times c}{u_{\text{target}} \times r} \right\rceil
\]

**Read it in plain English:**

> Required instances = round up [ (requests per second × CPU-seconds per request) ÷ (CPU cores per instance × target utilization) ].

| Symbol | Meaning | Example |
|---|---|---:|
| \(N\) | Number of instances required | ? |
| \(\lambda\) | Incoming request rate | 1,000 requests/second |
| \(c\) | CPU consumed by one request | 0.02 CPU-seconds |
| \(u_{\text{target}}\) | Target utilization as a decimal | 0.70 (70%) |
| \(r\) | CPU cores available per instance | 2 cores |

**Worked example:**

1. Total CPU demand = 1,000 × 0.02 = **20 CPU cores**.
2. Usable CPU per instance = 2 × 0.70 = **1.4 CPU cores**.
3. Required instances = round up (20 ÷ 1.4) = round up (14.28) = **15 instances**.

The ceiling symbol means always round up to the next whole instance. This is a CPU-only first estimate; add headroom and validate memory, network, database connections, queueing, and failure capacity before using it in production.

Validate the estimate under realistic concurrency and dependency behavior.

**Principal-level point:** capacity is an end-to-end property. A stateless tier with spare CPU can still be constrained by database connections, partition hot spots, quotas, network bandwidth, or downstream rate limits.

## Q162. What is the difference between utilization, saturation, and contention?

**Answer**

- **Utilization** describes how much of a resource is in use over an interval.
- **Saturation** describes demand that cannot be served immediately, often visible as queues, run-queue growth, throttling, or pending work.
- **Contention** occurs when multiple workloads compete for a constrained resource, causing interference or variable performance.

A CPU at 70% utilization may be healthy if latency is stable and there is headroom. A CPU at 50% can still be saturated for a latency-sensitive workload if a single core, lock, or execution pool is overloaded. Always pair utilization with queueing and latency signals.

For Kubernetes, inspect CPU throttling as well as usage. A container can be throttled by its CPU limit even when the node has spare CPU. For storage, inspect latency and queue depth, not just bytes per second.

## Q163. How do you identify the bottleneck in a multi-tier application?

**Answer**

Build a request-path view and correlate signals across tiers.

1. Start with the user-visible symptom: endpoint, time window, region, tenant, and latency percentile.
2. Use traces to split total latency into application, queue, database, cache, and network spans.
3. Compare healthy and unhealthy instances and compare current behavior with a known-good baseline.
4. Inspect saturation signals at each hop: CPU throttling, thread-pool queues, connection-pool wait, database locks, disk latency, network retransmits, and downstream rate limiting.
5. Form one hypothesis at a time and use a safe experiment to validate it.
6. Mitigate first if customer impact is active; preserve evidence for root-cause analysis.

Do not assume the slowest-looking span is necessarily the root cause. A downstream wait may be a symptom of retries, duplicated work, or an upstream concurrency spike.

## Q164. Why can adding more application replicas make performance worse?

**Answer**

More replicas increase concurrency and can amplify pressure on shared dependencies. For example, doubling API replicas may double database connections, cache traffic, background workers, or calls to a rate-limited dependency.

Before scaling out, check:
- Database connection limits and query capacity.
- Per-instance and global rate limits.
- Cache hot keys and connection limits.
- Queue consumer concurrency and partition count.
- Downstream quotas and retry behavior.
- Whether the workload is CPU-bound, lock-bound, or serialized.

Use bounded concurrency, bulkheads, backpressure, and dependency-aware autoscaling. Scale the constrained tier only when its own safe capacity has been established.

## Q165. How do you set a safe utilization target?

**Answer**

There is no universal target such as 60% or 70%. Derive it from measured behavior and failure requirements.

Run load tests at increasing demand and identify the point where latency, errors, queue depth, or throttling begins to rise non-linearly. Keep normal demand below that knee. Then test the required failure scenario: for example, one zone unavailable or a node pool reduced.

A useful capacity condition is:

\[
C_{\text{surviving}} \geq D_{\text{peak}}
\]

**Plain English:** Capacity remaining after the planned failure must be greater than or equal to peak demand.

- \(C_{\text{surviving}}\): capacity available after a node, zone, or region fails.
- \(D_{\text{peak}}\): expected peak workload, including agreed burst and growth assumptions.

Example: if peak demand is 1,200 requests/second, the surviving fleet must safely handle at least 1,200 requests/second while meeting the service's latency and error objectives.

The target should differ by resource and workload. CPU, memory, database connections, disk IOPS, and network bandwidth have different saturation characteristics.

## Q166. How do you forecast capacity when traffic is seasonal or bursty?

**Answer**

Use several complementary views rather than extrapolating a single average.

- Historical time-series decomposition for daily, weekly, and seasonal patterns.
- Business calendars for launches, campaigns, sporting events, and planned migrations.
- Growth trends by customer, tenant, endpoint, and workload type.
- Burst distributions and peak-to-average ratios.
- Scenario forecasts: expected, high-growth, and exceptional-event cases.

Validate forecasts against actuals regularly. Keep the assumptions visible: traffic growth, request mix, payload size, cache hit ratio, and dependency cost. For predictable events, pre-scale and verify quotas and downstream capacity. For unpredictable bursts, use admission control, queues, and graceful degradation rather than assuming autoscaling reacts instantly.

## Q167. How do you calculate the capacity needed for an N+1 or zone-failure design?

**Answer**

Define the failure domain and calculate capacity after the failure, not before it.

For three equally sized zones with a requirement to survive one zone loss, the two remaining zones must carry the full peak demand. If each zone is provisioned only for one-third of peak, the design is under-provisioned after failure.

A simple equal-zone model is:

\[
C_{\text{per zone}} \geq \frac{D_{\text{peak}}}{Z-1}
\]

**Plain English:** Required capacity in each surviving zone = peak demand ÷ number of zones left after one zone fails.

Example: with 3 zones and a one-zone failure requirement, each surviving zone must be able to carry at least half of peak demand.

- \(Z\): total number of zones.
- \(Z-1\): zones remaining after one zone is unavailable.
- \(D_{\text{peak}}\): peak demand across the service.

This assumes equal zones and balanced traffic. Adjust for uneven distribution, reserved capacity, autoscaler delay, and dependencies that do not have equivalent multi-zone capacity.

Run failure exercises to validate that schedulers, load balancers, storage, quotas, and downstream services behave as assumed.

## Q168. What is the relationship between queue depth and latency?

**Answer**

Queues absorb temporary bursts but add waiting time. If arrival rate persistently exceeds service rate, the queue grows without bound until memory, timeouts, or admission limits are reached.

For a stable system, long-run arrival rate must remain below service rate. Little's Law gives:

\[
L = \lambda \times W
\]

**Plain English:** Average number of items in the system = arrival rate × average time each item spends in the system.

- \(L\): average number of requests or jobs in the system.
- \(\lambda\): average arrival rate (items per second).
- \(W\): average time in the system (seconds).

Example: 50 requests/second × 0.2 seconds = **10 requests** on average in the system.

Use consistent units. This describes an average for a stable system; it does not by itself predict tail latency or behavior during overload.

Monitor queue depth, oldest-item age, enqueue/dequeue rates, retries, and dead-letter volume. Apply bounded queues, backpressure, load shedding, and explicit expiry policies. A queue should not hide an overloaded dependency indefinitely.

## Q169. How do you design a load test that predicts production behavior?

**Answer**

A useful test reproduces workload shape and dependency behavior, not merely a large request count.

- Use representative request mix, payload sizes, authentication, cache state, and data distribution.
- Include warm-up, steady-state, burst, stress, and soak phases.
- Test realistic concurrency and connection reuse.
- Include downstream dependencies or realistic stubs with measured latency and failure behavior.
- Capture p50/p95/p99 latency, throughput, error rate, saturation, queue depth, and resource consumption.
- Run tests against a production-like environment and record configuration and software versions.
- Define stop conditions and protect shared environments.

Example k6 skeleton:

\`\`\`javascript
import http from 'k6/http';
import { check, sleep } from 'k6';

export const options = {
  scenarios: {
    steady_load: {
      executor: 'constant-arrival-rate',
      rate: 100,
      timeUnit: '1s',
      duration: '5m',
      preAllocatedVUs: 50,
      maxVUs: 300,
    },
  },
  thresholds: {
    http_req_failed: ['rate<0.01'],
    http_req_duration: ['p(95)<300', 'p(99)<800'],
  },
};

export default function () {
  const response = http.get(__ENV.TARGET_URL);
  check(response, {
    'status is 2xx': (r) => r.status >= 200 && r.status < 300,
  });
  sleep(0.1);
}
\`\`\`

The rates and thresholds above are illustrative. Set them from the service's actual SLO and workload model.

## Q170. How do you distinguish a capacity problem from a regression?

**Answer**

Compare the current service against a known-good baseline at equivalent demand and request mix.

A capacity issue typically appears as demand approaching a known saturation boundary: queues grow, resource pressure increases, and latency worsens as load rises. A regression may increase CPU-seconds/request, database queries/request, allocation rate, or downstream calls even at the same traffic level.

Useful comparisons:
- Latency and errors normalized by endpoint and request class.
- Resource cost per request.
- Dependency calls and queries per request.
- Allocation, garbage collection, lock wait, and thread-pool behavior.
- Deployment and configuration changes.
- Traffic shape, tenant mix, and cache hit ratio.

If impact is ongoing, roll back or mitigate the regression before attempting to solve it by adding capacity. Scaling can mask inefficient code and increase infrastructure cost without removing the underlying defect.

---

## Follow-on questions

The next reconstructed installment should continue with Q171–Q180: autoscaling signals and lag, Kubernetes capacity, memory pressure and OOM behavior, load shedding, graceful degradation, retry amplification, tail latency, concurrency limits, capacity testing during dependency failure, and cost-versus-headroom decisions.

## Quick self-check

<details>
<summary>Peak demand doubles, but p99 latency rises fourfold. What would you measure before buying more capacity?</summary>

Compare arrival rate, service time, queue depth, concurrency, and saturation at each dependency. Check for nonlinear contention, retries, hot keys, connection-pool limits, and cache-miss amplification. Load-test a representative traffic mix, then compare the least-cost safe mitigation—optimization, admission control, or added capacity—against the same latency and failure target.

</details>
