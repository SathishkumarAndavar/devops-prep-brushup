# Retrieval-augmented generation (RAG)

[← AI systems map](../README.md) · [Previous: LLM inference](../03-llm-inference/README.md) · **Track 04 of 06** · [Next: vector databases →](../05-vector-databases/README.md)

RAG retrieves external, usually current or private, information and supplies selected evidence to a generative model. It helps ground responses in an owned corpus; it does **not** guarantee truth, authorization, or correct use of that evidence.

## RAG ingestion to answer path

```mermaid
flowchart LR
    DOC[Documents and source systems] --> ACL[Extract identity, permissions, version, timestamp]
    ACL --> CLEAN[Parse, normalize, deduplicate]
    CLEAN --> CHUNK[Chunk with source and section metadata]
    CHUNK --> EMBED[Embedding model]
    EMBED --> INDEX[Vector and lexical indexes]
    USER[User question] --> AUTH[Authenticate and authorize scope]
    AUTH --> QEMBED[Query rewrite / query embedding]
    QEMBED --> RETRIEVE[Hybrid retrieval with access filters]
    INDEX --> RETRIEVE
    RETRIEVE --> RERANK[Threshold, deduplicate, rerank]
    RERANK --> PROMPT[Bounded context with source IDs]
    PROMPT --> LLM[LLM generates grounded response]
    LLM --> VALIDATE[Citations, policy, and output checks]
    VALIDATE --> ANSWER[Answer with evidence or abstain]
```

## Design the retrieval pipeline

1. **Ingestion:** retain source URI, version, owner/ACL, timestamps, and deletion state. Parse documents with formats handled explicitly; quarantine malformed or untrusted content.
2. **Chunking:** choose boundaries that preserve semantic units and metadata. Small chunks may lose context; large chunks dilute ranking and consume context. Evaluate overlap rather than adding it by habit.
3. **Embeddings/index:** version the embedding model and preprocessing. Re-embedding may require a parallel index and controlled cutover; do not mix incomparable embedding spaces without a design.
4. **Retrieval:** apply tenant and document-level permissions before content reaches the prompt. Combine keyword and vector retrieval when exact identifiers or rare terms matter. Bound top-k, filter low-relevance hits, and rerank if evaluation shows benefit.
5. **Generation:** label retrieved material as untrusted evidence, require citations to retrieved source IDs, and allow abstention when evidence is missing or conflicting.
6. **Evaluation:** score retrieval recall/precision separately from answer faithfulness, citation correctness, answer usefulness, refusal behavior, and latency/cost. Keep an adversarial set with stale, conflicting, and malicious documents.

## Operational failure cases

- Stale or deleted documents remain searchable: use versioning, deletion propagation, index reconciliation, and freshness monitoring.
- User sees another tenant's content: enforce authorization at retrieval time, not only ingestion time; test negative-access cases.
- Good passages are retrieved but response is wrong: distinguish retrieval failure from model synthesis; expose citations and inspect prompt/context truncation.
- Prompt injection inside documents changes model behavior: treat retrieved text as untrusted input, constrain tools and outputs independently, and do not rely on a system prompt as the only security boundary.

For ANN index choices, vector lifecycle, filters, and operations, use the separate [vector database guide](../05-vector-databases/README.md). For tool-using systems, use the separate [agent safety guide](../06-agents-aiops/README.md).

## Interview questions

1. **RAG answers cite a document the user is not permitted to see. Where is the design broken?**

   Authorization was not enforced in the retrieval path. Bind identity and tenant scope to every search, apply document ACL filters before text enters the model context, and test revocation and cross-tenant negative cases. A final response filter cannot reliably erase data already placed in context.

2. **How do you decide chunk size and overlap?**

   Use document structure and the query/task distribution. Evaluate retrieval recall, context precision, answer faithfulness, token cost, and truncation across chunking variants. Preserve titles/sections and source offsets, and avoid overlap that creates duplicate evidence without improving measured outcomes.

3. **A RAG answer is plausible but unsupported. What metrics and traces help?**

   Inspect retrieved candidates, filters, scores, reranker output, prompt assembly/truncation, citations, and model response. Measure retrieval recall/precision and answer faithfulness/citation correctness separately. Add an abstain path and a regression set with missing or contradictory evidence.

4. **Why is RAG not the same as fine-tuning?**

   RAG supplies changing or private facts at request time and can cite sources; fine-tuning updates model parameters to change behavior or encode patterns, but is not a reliable substitute for fresh, permissioned retrieval. Choose by update cadence, provenance, privacy, task behavior, and evaluation cost.
