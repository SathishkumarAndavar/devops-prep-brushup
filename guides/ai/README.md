# AI engineering study map

Study AI topics as separate systems with different failure modes. AI/ML foundations explain model behavior; MLOps governs training and release; LLM serving covers inference; RAG covers grounding and retrieval; vector databases cover similarity search and index operations; agents cover tool use and controlled action.

```mermaid
flowchart LR
    BASE[AI and ML foundations] --> OPS[MLOps and model lifecycle]
    OPS --> SERVE[LLM serving and inference]
    SERVE --> RAG[RAG application design]
    RAG --> VECTOR[Vector database operations]
    SERVE --> AGENT[Agents and AIOps]
    VECTOR --> AGENT
    AGENT --> GATE[Identity, approval, audit, and evaluation]
```

## Choose the guide

| Topic | Study when the interview asks about | Guide |
|---|---|---|
| **AI/ML foundations** | AI vs ML vs deep learning, training vs inference, metrics, leakage, bias, and choosing a baseline | [AI and ML foundations](01-foundations/README.md) |
| **MLOps** | Data and experiment lineage, reproducible training, registries, model promotion, deployment, drift, and rollback | [MLOps model lifecycle](02-mlops/README.md) |
| **LLM systems** | Tokens, context windows, prefill/decode, GPU serving, batching, KV cache, throughput, latency, and cost | [LLM serving and inference](03-llm-inference/README.md) |
| **RAG** | Ingestion, chunking, embedding, retrieval, reranking, citations, evaluation, and freshness | [RAG application design](04-rag/README.md) |
| **Vector databases** | Embedding indexes, ANN recall/latency, metadata filters, tenancy, index rebuilds, and consistency | [Vector database design](05-vector-databases/README.md) |
| **Agents and AIOps** | Tool calling, state, workflow vs agent, incident assistants, approvals, least privilege, and audit | [Agent architecture and AIOps](06-agents-aiops/README.md) |

The historical [AI/LLM/AIOps question bank](../../read.html?path=archive/historical/phase-3-advanced-specializations-and-resume/17-ai-llm-aiops/README.md) remains together because it preserves the supplied source. Use these guides to study each discipline separately, then use the source bank for broad recall.

## Two cross-cutting interview essentials

- **Context window:** a bounded per-request token budget, not persistent memory. Account for instructions, history, retrieval, tool results, and output; summarize or retrieve older state deliberately. Study the [LLM context-window guide](03-llm-inference/README.md#context-windows-token-budgets-and-conversation-state) and [LLM topic question bank](../../read.html?path=question-library/topics/ai/llm-inference/README.md).
- **Guardrails:** enforce access, tool permissions, schema validation, human approval, and audit in deterministic application layers. Prompts and model refusals are not authorization controls. Study [agent safety and AIOps](06-agents-aiops/README.md) and the [agents topic question bank](../../read.html?path=question-library/topics/ai/agents-aiops/README.md).

## Interview traversal

```mermaid
flowchart TD
    Q[What problem are you solving?] --> P{Predict, generate, retrieve, or act?}
    P -->|Predict/classify| ML[AI/ML foundations + MLOps]
    P -->|Generate text/media| LLM[LLM serving]
    P -->|Answer from private/current data| RAG[RAG + vector database]
    P -->|Change systems or take actions| AGENT[Agent/AIOps safety]
    ML --> E[Define quality, reliability, cost, and rollback evidence]
    LLM --> E
    RAG --> E
    AGENT --> E
```

## Shared design questions

- What is the task, who is affected, and what baseline can solve it without a model?
- Which quality metric and failure threshold matter to the user or operator?
- What data may be collected, retained, retrieved, or sent to a model provider?
- What is the serving path, SLO, peak load, cost ceiling, and fallback behavior?
- Which decisions are model suggestions, and which are deterministic authorization or policy checks?
- How do you evaluate a change before rollout, detect regressions, and return to a known-good version?

References: [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework), [NIST Generative AI Profile](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf), and the [OWASP GenAI Security Project](https://genai.owasp.org/).
