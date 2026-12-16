# Answer frameworks

Use a structure to make reasoning easy to follow. Keep the answer conversational and adapt the depth to the question.

## System design: frame, draw, test

1. **Clarify:** users, critical journeys, traffic shape, data guarantees, latency/error targets, regions, and budget.
2. **Set assumptions:** state any missing numbers and confirm that they are reasonable.
3. **Draw the simplest viable path:** client, edge, application, data, asynchronous work, and telemetry.
4. **Size:** estimate request rate, concurrency, storage growth, and the limiting dependency.
5. **Test failure:** remove a Pod, node, zone, dependency, or region. Explain impact and recovery.
6. **Add controls:** identity, authorization, secrets, rate limits, retries, timeouts, and audit.
7. **Operate:** define dashboards, alerts, runbooks, rollback, backup/restore, and ownership.
8. **State trade-offs:** explain what is deliberately simpler and what requires a later decision or test.

## Troubleshooting: impact before root cause

```mermaid
flowchart TD
    A[State customer impact and scope] --> B[Check SLI, latency, errors, traffic, saturation]
    B --> C[Align symptoms with deployments and dependency events]
    C --> D[Form one testable hypothesis]
    D --> E[Choose a safe mitigation]
    E --> F{Did user-facing signals recover?}
    F -- No --> B
    F -- Yes --> G[Observe through a representative period]
    G --> H[Document timeline, cause, owners, and prevention]
```

During active impact, mitigate and communicate while preserving evidence. Do not delay a safe rollback while trying to prove a complete root cause.

## Behavioral and leadership stories

Use **Situation → Responsibility → Actions → Result → Learning**. Spend the most time on your actions and reasoning. Separate what you personally did from what the team delivered. State the metric definition, time window, baseline, and measurement source when you give a number.

Choose stories that demonstrate:

- A high-severity incident and how you led recovery.
- A platform or migration decision with a measurable outcome.
- A disagreement resolved through evidence and a clear decision process.
- A reliability improvement that reduced repeat work or customer risk.
- A failure or incorrect assumption and what changed afterward.

## Explain metrics precisely

Before saying “availability improved,” identify the eligible requests, success definition, measurement window, and excluded events. Before saying “MTTR fell,” define the start and end events and compare the same service scope. Use only metrics you can defend under follow-up questions.

## Metric qualification checklist

```mermaid
flowchart TD
    M[Metric claim] --> J{Journey and population clear?}
    J -- No --> D[Define eligible customer work]
    J -- Yes --> W{Window and boundaries clear?}
    W -- No --> B[Define time, scope, and exclusions]
    W -- Yes --> S{Baseline and source clear?}
    S -- No --> L[Define baseline and measurement source]
    S -- Yes --> V[State the result and its uncertainty]
```

Examples of follow-up-proof claims:

- “Checkout success improved from 99.2% to 99.7% for authenticated checkouts in the two weeks before and after the rollout.”
- “We restored normal payment success in 14 minutes, measured from the first customer-impact alert to the first five-minute SLI window in which success exceeded 99.5%.”
- “P95 latency decreased 20% for the catalog read journey, but only after the cache hit rate reached a stable state.”

## Principal-level discussion

Connect local engineering work to service outcomes. Explain who owns a system, how teams adopt the change, what gets measured, what risks remain, and how you avoid creating a central team as a delivery bottleneck.

## Quick self-check

<details>
<summary>A deployment doubled p95 latency. What is your first-minute answer?</summary>

State the affected customer journey and scope, compare latency/errors/traffic/saturation with a known-good window, and correlate the change timeline. Offer one testable hypothesis and the smallest safe mitigation; name the user-facing signal that will verify recovery. Keep root cause labelled as a hypothesis until evidence supports it.

</details>
