# Rakuten resume-based interview practice

This folder contains a reconstructed 28-question practice set. Use the questions to prepare concise, evidence-based answers; confirm every metric, scope statement, and personal contribution against your resume and actual work before using it in an interview.

## Practice sets

1. [Questions Q1–Q14](../../read.html?path=archive/supplemental-practice/17-resume-based-interview/01-rakuten-resume-questions-q01-q14.md): introduction, role fit, platform migration, SLOs, incidents, traffic growth, disaster recovery, Kubernetes platforms, and GitOps.
2. [Questions Q15–Q28](../../read.html?path=archive/supplemental-practice/17-resume-based-interview/02-rakuten-resume-questions-q15-q28.md): service mesh, configuration drift, release engineering, databases, AI, cost, leadership, and first-90-day planning.

## A clear answer sequence

```mermaid
flowchart LR
    C[Claim or outcome] --> X[Context and scale]
    X --> R[Your role and constraints]
    R --> A[Decision and actions]
    A --> E[Evidence and measured result]
    E --> T[Trade-off and lesson]
    E --> V{Can you substantiate it?}
    V -- Yes --> T
    V -- No --> R
```

Keep the answer specific to your contribution. Separate team outcomes from your actions, state the measurement window, and explain the evidence behind each number. For an incident, include customer impact, mitigation, recovery signal, and prevention work.

## Quick-glance interview map

```mermaid
flowchart LR
    STORY[Resume claim] --> EVIDENCE[Metric, baseline, and scope]
    EVIDENCE --> DESIGN[Architecture and decisions]
    DESIGN --> FAILURE[Failure mode and recovery]
    FAILURE --> TRADEOFF[Trade-off and lesson]
    TRADEOFF --> PROOF[What would verify it today?]
```

| Question set | Main thread |
|---|---|
| Q1–Q4 | Role fit, scope, and defensible evidence |
| Q5–Q14 | Platform migration, SLOs, incidents, capacity, DR, Kubernetes, GitOps |
| Q15–Q20 | Mesh, drift, delivery, databases/Redis, and AI operations |
| Q21–Q28 | Automation, cost, influence, prioritization, and leadership |

## Architecture visuals to support technical answers

These diagrams are whiteboard references from the supplied PDF, not evidence that a particular architecture or outcome belongs to your resume.

### Multi-region design — Q12

![Source diagram of multi-region routing, primary and secondary regions, and replicated data](../../resources/source-materials/visuals/multiregion-disaster-recovery-p03.jpg)

Use it to explain routing health, write ownership, replication lag, failover criteria, recovery objectives, and failback testing.

### Kubernetes platform — Q5, Q13, and Q15

![Source diagram of a Kubernetes production platform with control plane, worker nodes, ingress, and workloads](../../resources/source-materials/visuals/kubernetes-production-architecture-p81.jpg)

Use it to explain cluster boundaries, workload placement, platform ownership, rollout safety, and operational signals.

### Reliability and observability — Q6 through Q8

![Source diagram of centralized telemetry flowing through an OpenTelemetry collector into metrics, logs, traces, dashboards, and alerts](../../resources/source-materials/visuals/centralized-observability-p03.jpg)

Use it to connect SLIs to user journeys, explain alerting and incident response, and distinguish service objectives from a contractual SLA.

### CI/CD and GitOps — Q14 and Q17

![Source diagram of CI building an image and GitOps delivery to Kubernetes environments](../../resources/source-materials/visuals/cicd-gitops-p03.jpg)

Use it to explain immutable artifacts, environment promotion, approval gates, rollback, and reconciliation. The source illustration has a spelling error in its title; “Continuous” is the correct spelling.

### LLM and AIOps — Q20

![Source diagram of an AI-assisted Kubernetes incident response architecture](../../resources/source-materials/visuals/aiops-architecture-p82.jpg)

Use it to discuss bounded tool permissions, human approval for risky actions, evidence quality, audit logs, and how to measure whether AI improves incident outcomes.

The complete [source visual index](../../read.html?path=resources/source-materials/visuals/README.md) includes page references and design review prompts. The [production request path, sequence, and incident flow](../../read.html?path=resources/diagrams/production-request-path.md) provides an editable supplemental walkthrough.

<details>
<summary>Quick self-check: how do you make a resume metric credible under follow-up?</summary>

Give the metric's definition, scope, baseline, time window, and measurement source; distinguish your contribution from the team's outcome. If one element is unknown, qualify the claim rather than inventing precision.

</details>
