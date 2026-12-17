# Study plans

Choose the plan that matches your available preparation time. Spend most of the time explaining and drawing from memory; rereading alone gives weak evidence of readiness.

## Six focused hours

The supplied interview plan prioritizes system design, Kubernetes, cloud networking, SRE, AI, leadership, and a final review. Use this schedule as a starting point:

| Time | Focus | Deliverable |
|---:|---|---|
| 90 min | [System design](../read.html?path=preparation/03-system-design.md) | Draw one high-availability commerce platform; defend bottlenecks and failure behavior |
| 75 min | [Kubernetes](../read.html?path=preparation/04-kubernetes.md) | Explain `kubectl apply` to a ready endpoint and diagnose one failed rollout |
| 60 min | [Networking and security](../read.html?path=preparation/05-networking-security.md) | Trace DNS, TLS, load balancing, ingress, service, and Pod |
| 45 min | [SRE and observability](../read.html?path=preparation/07-observability-sre.md) | Define one SLI/SLO; walk an incident from detection to verification |
| 35 min | [Specialist topics](../read.html?path=preparation/10-specializations.md) and [AI engineering map](../read.html?path=preparation/ai/README.md) | Practice one answer each for a chosen AI/ML, MLOps, LLM/RAG, vector, or agent topic plus service mesh/data systems |
| 35 min | [Leadership and resume](../read.html?path=preparation/09-capacity-leadership.md) | Prepare two evidence-backed leadership stories and review metrics |
| 20 min | Final retrieval | Draw the architecture and list the first five signals you would inspect |

## Four-hour compressed plan

| Time | Focus |
|---:|---|
| 60 min | System design: requirements, architecture, load/failure trade-offs |
| 55 min | Kubernetes lifecycle, networking, scheduling, and troubleshooting |
| 40 min | DNS/TLS/cloud network and security boundaries |
| 35 min | SLOs, telemetry, and incident response |
| 25 min | CI/CD/GitOps and safe rollout |
| 25 min | Resume stories, metrics, and leadership |
| 20 min | One mock question and final diagram redraw |

```mermaid
flowchart LR
    E[Explain requirements] --> D[Draw architecture]
    D --> T[Trace a request]
    T --> F[Remove one failure]
    F --> R[Recover and verify]
    R --> C[State trade-offs]
```

For each timed block, use this same loop: 10 minutes of requirements and assumptions, 10 minutes of diagramming, 10 minutes of failure analysis, and 5–10 minutes of follow-up questions. This produces more useful evidence than rereading a large set of answers.

## Eighteen-hour window, six hours of study

Do not turn the full window into continuous study. Split the six focused hours into three blocks of about two hours, with food, sleep, and a short reset between blocks.

1. **Block A:** system design and Kubernetes. Finish with one spoken design answer and one Pod lifecycle explanation.
2. **Block B:** cloud/networking, CI/CD, and observability. Finish with one request trace and one incident walkthrough.
3. **Block C:** data/DR, capacity, specialist topics, and resume stories. Finish with a 45-minute mock interview and a short list of weak areas.

## Readiness check

Score each item from 0 (cannot explain) to 2 (clear, accurate, and supported by an example). Revisit any item scored 0.

| Skill | Evidence of readiness |
|---|---|
| Design | States requirements and assumptions before drawing components |
| Failure analysis | Explains what fails, what users see, and how service recovers |
| Kubernetes | Describes control loops and uses events, metrics, and logs in a sensible order |
| Reliability | Connects SLOs to customer journeys and prioritizes mitigation during impact |
| Trade-offs | Names cost, complexity, consistency, and operational ownership |
| Leadership | Gives a specific example, own contribution, evidence, and learning |
| Communication | Answers directly, then adds depth when asked |

## Evidence-based review

After every practice answer, use the following order of review:

1. Did I clarify the requirement before choosing a technology?
2. Did I draw the critical synchronous and asynchronous paths?
3. Did I give a measurable requirement, or clearly label it as an assumption?
4. Did I explain what fails, what the customer sees, and how recovery works?
5. Did I define one key trade-off and its operating cost?
6. Could I answer three likely follow-ups without relying on a script?

## Quick self-check

<details>
<summary>You have 30 minutes left before a mock interview. How do you use them?</summary>

**A useful answer:** spend the first few minutes listing weak areas from prior practice, then rehearse one core answer aloud without notes, draw its critical path from memory, and inject one failure. Use the remaining time to verify the recovery and trade-off, then write one concrete improvement. Avoid starting a new topic or rereading passively.

</details>
