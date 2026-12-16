# Mock interview plan

Run a 60–75 minute session. Answer aloud without reading. Ask the interviewer to challenge one assumption and introduce one failure during the design.

## Suggested agenda

| Time | Exercise | What to demonstrate |
|---:|---|---|
| 5 min | Role and experience introduction | Concise scope, strongest relevant outcomes, motivation |
| 20 min | Design a high-volume commerce service | Requirements, diagram, capacity, data correctness, failure handling |
| 15 min | Kubernetes or network incident | Ordered diagnosis, evidence, mitigation, user-facing verification |
| 10 min | SLO and observability | Correct SLIs, alert behavior, error budget decision |
| 10 min | Leadership story | Own contribution, conflict/trade-off, outcome, learning |
| 5–15 min | Specialist follow-up and candidate questions | Clear boundaries, thoughtful trade-offs, questions about role expectations |

```mermaid
flowchart LR
    INTRO[5 min: role scope and evidence] --> DESIGN[20 min: clarify, draw, estimate]
    DESIGN --> INJECT[Interviewer injects a failure or new constraint]
    INJECT --> ADAPT[Update assumptions, data path, and recovery plan]
    ADAPT --> OPS[15 min: diagnose with evidence and mitigate]
    OPS --> SLO[10 min: define SLI/SLO and alert action]
    SLO --> STORY[10 min: leadership story with measured outcome]
    STORY --> SPECIALIST[5–15 min: specialist follow-ups]
    SPECIALIST --> REVIEW[Score structure, correctness, trade-offs, evidence]
    REVIEW --> RETRY[Repeat weakest answer without notes]
```

Treat the failure injection as a change to the design, not a separate trivia question. Update the diagram, state what becomes unavailable, name the data/recovery consequence, and test whether the original SLO still holds.

## Core prompts

1. Design a highly available checkout path that handles a sudden traffic spike.
2. A Kubernetes deployment is stuck and p99 latency rises. What do you check first?
3. DNS resolves and TLS succeeds, but requests return 503. Trace the likely failing layers.
4. A database replica is lagging during regional failover. What can customers observe?
5. An error-budget policy conflicts with a release deadline. How do you lead the decision?
6. A shared platform standard is unpopular with application teams. How do you improve adoption?
7. How would an AI incident assistant be prevented from taking unsafe action?

## Self-review rubric

Score 1–4 for each: structure, technical correctness, failure analysis, trade-offs, evidence, and communication. A 4 means the answer is clear, specific, and handles follow-up questions. For every score below 3, write one concrete revision and repeat the answer once.

End the mock by redrawing the main architecture from memory and stating three assumptions that would need validation in a real design review.

## Mock review loop

```mermaid
flowchart LR
    A[Answer without notes] --> B[Interviewer introduces challenge]
    B --> C[Update assumptions and diagram]
    C --> D[Verify with evidence]
    D --> E[Score and revise]
    E --> F[Repeat one weak answer]
```

For each score below 3, write the specific revision before retrying:

| Rubric item | Revision prompt |
|---|---|
| Structure | “What should I state in the first 30 seconds?” |
| Technical correctness | “Which detail or dependency did I get wrong?” |
| Failure analysis | “Which customer-facing failure and recovery step was missing?” |
| Trade-offs | “What cost or limitation did I avoid naming?” |
| Evidence | “Which metric or event would prove this statement?” |
| Communication | “Where did I become too abstract or too detailed?” |

## Quick self-check

<details>
<summary>You have 20 minutes to design a checkout service. What sequence keeps the answer focused?</summary>

Clarify the journey and SLOs; state assumptions; draw the synchronous request path and authoritative data; estimate one bottleneck; explain idempotency and one failure; then name telemetry, recovery, and a trade-off to validate. Invite a constraint change rather than listing every technology you know.

</details>
