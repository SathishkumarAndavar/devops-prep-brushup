# Agents and AIOps: core interview question

## Q325. When is a deterministic workflow safer than an autonomous agent?

**Answer**

Use a deterministic workflow when the steps and decision rules are known, especially for privileged or irreversible operations. An agent can help when input is variable and bounded tool selection adds value, but it should receive only scoped tools, validate arguments, respect authorization outside the model, require approval for consequential actions, and emit an auditable trace. Measure task success and unsafe-action rate.

**Reference:** [OpenAI Agents guide](https://developers.openai.com/api/docs/guides/agents).

## Q431. What role do guardrails play in an AI application, and where should they be enforced?

**Answer**

Guardrails reduce the likelihood and impact of unsafe, unauthorized, or low-quality behavior; they do not make a probabilistic model perfectly safe. Use defense in depth: validate inputs, enforce retrieval/document access before prompting, constrain outputs to schemas where possible, validate tool arguments, authorize every action in deterministic application code, require human approval for consequential operations, and filter/monitor outputs with an auditable decision trail. A system prompt or model refusal alone is not an authorization boundary. Test prompt injection, data leakage, false positives/negatives, and bypass paths.

**References:** [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework), [NIST Generative AI Profile](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf), and [OWASP Top 10 for LLM Applications](https://genai.owasp.org/llm-top-10/).

## Q429. An AIOps agent recommends restarting a production database during an incident. What guardrails do you require?

**Answer**

Keep the agent read-only by default and require it to cite current evidence, state uncertainty, and distinguish correlation from cause. Expose only narrowly scoped tools; enforce authorization and safety checks outside the model. A restart is a high-impact action, so require a human approver, a documented runbook, preflight checks for replicas/failover/data integrity, a bounded action, and an auditable record. Define abort and rollback criteria, then verify recovery using service and data-level signals. Measure task success and unsafe-action rate, not only time saved.

**Reference:** [OpenAI Agents guide](https://developers.openai.com/api/docs/guides/agents).
