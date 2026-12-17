# SLOs and alerting: core interview question

## Q328. Define an SLI, SLO, SLA, and error budget.

**Answer**

An SLI is a measured indicator of service behavior; an SLO is the target for that indicator over a window. An SLA is an external commitment with consequences if terms are missed. An error budget is the tolerated unreliability implied by the SLO. Choose user-centered indicators, alert on actionable budget burn, and use budget policy to guide the balance between release pace and reliability work.

**Reference:** [Google SRE Workbook: Implementing SLOs](https://sre.google/workbook/implementing-slos/).

## Q343. What are the current DORA software delivery performance metrics?

**Answer**

DORA's current model has five measures: change lead time, deployment frequency, failed deployment recovery time, change fail rate, and deployment rework rate. The first three describe throughput; the last two describe instability. Define the unit of analysis and event boundaries consistently, use the metrics to improve a team's delivery system over time, and avoid using them as individual performance scores or universal targets. Older material may refer to the original four-key model and MTTR.

**Reference:** [DORA software delivery performance metrics](https://dora.dev/guides/dora-metrics/).

## Q344. How do Golden Signals, RED/USE, and MELT help choose telemetry?

**Answer**

The four Golden Signals are latency, traffic, errors, and saturation. If “LETS” means latency, errors, traffic, and saturation in your material, it is an ordering/mnemonic variant for that same set; spell it out because LETS is not a broadly standardized label. RED summarizes request rate, errors, and duration; USE focuses on resource utilization, saturation, and errors. MELT is a common mnemonic for metrics, events, logs, and traces. These are complementary ways to organize investigation, not competing telemetry products. OpenTelemetry's signal model currently centers on metrics, traces, logs, and baggage; it describes events as a type of log and notes event support separately.

**Reference:** [Google SRE: Monitoring Distributed Systems](https://sre.google/sre-book/monitoring-distributed-systems/) and [OpenTelemetry signals](https://opentelemetry.io/docs/concepts/signals/).
