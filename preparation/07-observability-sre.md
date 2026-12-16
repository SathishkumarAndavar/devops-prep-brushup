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

Related: [observability questions](../phase-2-cloud-platform-sre-and-architecture/13-observability-opentelemetry/README.md), [Principal SRE questions](../phase-2-cloud-platform-sre-and-architecture/15-principal-sre-leadership/README.md), [source diagrams](../source-materials/visuals/README.md).

## Quick self-check

<details>
<summary>CPU crosses a dashboard threshold, but customer SLIs are healthy. Should this page the on-call?</summary>

Not from utilization alone. Check saturation, queueing, throttling, latency/error trends, and remaining headroom. Keep the condition visible or alert at a lower severity if it predicts risk, but page when customer impact or an actionable imminent SLO risk warrants immediate response. State the metric boundary and the action the alert expects.

</details>
