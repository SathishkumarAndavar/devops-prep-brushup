# Observability and SRE: measure the user journey

## Telemetry architecture

```mermaid
flowchart LR
    USER[User journey] --> APP[Application instrumentation]
    APP -->|OTLP| COL[OpenTelemetry collector]
    NODE[Host / Kubernetes metrics] --> COL
    GW[Gateway access logs] --> COL
    COL --> PROC[Batch, filter, enrich, route]
    PROC --> MET[Metrics backend]
    PROC --> LOG[Log store]
    PROC --> TRACE[Trace store]
    MET --> DASH[Service dashboards]
    LOG --> DASH
    TRACE --> DASH
    DASH --> ALERT[Actionable alert]
    ALERT --> HUMAN[On-call responder]
    HUMAN --> MIT[Mitigation and verification]
```

Metrics answer “how often/how many,” logs give event detail, and traces connect work across a request path. Correlate them with consistent service, environment, region, and trace identifiers. Keep labels bounded; high-cardinality identifiers can make metric storage expensive or unusable.

### Prometheus scrape, query, and alert path

```mermaid
flowchart LR
    SD[Service discovery] -->|target list| PROM[Prometheus per cluster]
    APP[Instrumented app metrics] -->|scrape| PROM
    EXP[Node and application exporters] -->|scrape| PROM
    PROM --> TSDB[(Local TSDB and WAL)]
    TSDB --> QUERY[PromQL query engine]
    PROM --> RULES[Recording and alerting rules]
    RULES -->|firing alerts| AM[Alertmanager]
    AM -->|group, deduplicate, route| ONCALL[On-call / ticket / chat]
    GRAF[Grafana] -->|PromQL queries| QUERY
    PROM -->|remote write or compatible shipping| LONG[(Long-term metrics store)]
    OTEL[OpenTelemetry Collector] --> LOGS[(Log backend)]
    OTEL --> TRACES[(Trace backend)]
    GRAF -->|query| LONG
    GRAF -->|query| LOGS
    GRAF -->|query| TRACES
    APP -. trace context and exemplars .-> TRACES
```

Prometheus discovers targets, scrapes their metrics, and stores time series in its local TSDB. PromQL powers dashboards and recording rules; alerting rules send firing alerts to Alertmanager, which groups, deduplicates, silences, and routes notifications. Grafana queries data sources rather than acting as the metrics database. For many clusters, keep collection close to workloads and use a supported remote-write or query/federation architecture; avoid relying on one central scraper for every target. OpenTelemetry collectors commonly route logs and traces to their own backends, where trace context and exemplars help connect signals.

## SLI, SLO, SLA, and error budget

- **SLI:** measured service behavior, such as eligible successful requests divided by all eligible requests, or requests within a latency threshold.
- **SLO:** target for an SLI over a defined rolling window.
- **SLA:** externally agreed commitment, often with remedies or exclusions.
- **Error budget:** allowed bad events implied by the SLO over its window.

Example: a 99.9% success SLO over one million eligible requests allows at most 1,000 unsuccessful eligible requests in that sample. A request-based SLI is not interchangeable with uptime minutes; define exclusions and the measurement boundary.

## Alert design

Page on customer impact or a condition that needs immediate action. Alerts should say what is affected, the severity, the dashboard/runbook, and the action expected. Use burn-rate alerts for fast and slow budget consumption where the SLO model supports them. Avoid paging on every low-level resource fluctuation.

## Incident flow

```mermaid
flowchart TD
    A[Alert or report] --> B[Confirm customer impact and scope]
    B --> C[Assign incident lead and communication channel]
    C --> D[Check latency, traffic, errors, saturation, recent changes]
    D --> E[Form and test one hypothesis]
    E --> F[Apply smallest safe mitigation]
    F --> G{Customer-facing signals recover?}
    G -- No --> D
    G -- Yes --> H[Observe stability and communicate resolution]
    H --> I[Review timeline and assign prevention work]
```

During impact, restoration and communication lead. Root cause analysis follows with evidence. A blameless review should produce owned actions that improve prevention, detection, or recovery.

## SLO to action

```mermaid
flowchart TD
    J[Customer journey] --> SLI[Measure good versus bad outcomes]
    SLI --> T[Rolling or calendar time window]
    T --> B[Budget consumed by burn rate]
    B --> A{User impact or budget policy breached?}
    A -- User impact --> I[Page and mitigate]
    A -- Budget policy --> C[Slow or stop change velocity]
    A -- Neither --> N[Continue observation]
```

A useful SLO package includes:

1. The exact customer journey and eligible work.
2. The success condition and measurement source.
3. The target and time window.
4. Exclusions and fallback behavior.
5. Fast and slow alert burn thresholds.
6. The owner responsible for review and change decisions.

Related: [observability questions](../read.html?path=archive/historical/phase-2-cloud-platform-sre-and-architecture/13-observability-opentelemetry/README.md), [Principal SRE questions](../read.html?path=archive/historical/phase-2-cloud-platform-sre-and-architecture/15-principal-sre-leadership/README.md), [source diagrams](../read.html?path=resources/source-materials/visuals/README.md).

## Senior SRE interviewer questions

1. **A service meets its monthly availability target but users report frequent brownouts. What would you change?**

   Validate the user journey and define SLIs for success, latency, and correctness at meaningful boundaries. Monthly averages can hide short severe windows, so inspect event-level and rolling-window distributions, regional/tenant slices, and tail latency. Pair alert windows with actionable burn-rate policies and test whether the SLI captures user harm.

2. **An alert fires during every traffic peak but no incident is found. How do you fix alert quality?**

   Identify whether it measures a symptom or a noisy cause. Tie paging to user impact and a response action, use a suitable window/threshold and seasonality context, and route lower-severity diagnostics to tickets or dashboards. Replay historical incidents and quiet periods to check missed events and false positives.

3. **A trace shows a slow request, but logs and metrics disagree about which service is responsible. What do you do?**

   Align trace/span IDs, clock synchronization, sampling, deployment version, and resource attributes. Compare span duration with queueing and downstream spans; verify instrumentation does not omit asynchronous boundaries. Preserve high-cardinality identifiers in traces/logs while keeping metric labels bounded, and check telemetry pipeline loss or delay.

4. **How would you decide whether to spend an error budget on a risky launch?**

   Check current and recent burn, customer impact, rollback readiness, blast radius, and reversibility. A budget policy should define who can approve exceptions and what reliability work is required afterward. Prefer a canary with explicit abort signals; do not treat unused budget as permission to skip safeguards.

## Quick self-check

<details>
<summary>CPU crosses a dashboard threshold, but customer SLIs are healthy. Should this page the on-call?</summary>

Not from utilization alone. Check saturation, queueing, throttling, latency/error trends, and remaining headroom. Keep the condition visible or alert at a lower severity if it predicts risk, but page when customer impact or an actionable imminent SLO risk warrants immediate response. State the metric boundary and the action the alert expects.

</details>
