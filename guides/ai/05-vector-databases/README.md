# Vector databases: design and operations

[← AI systems map](../README.md) · [Previous: RAG](../04-rag/README.md) · **Track 05 of 06** · [Next: agents & AIOps →](../06-agents-aiops/README.md)

A vector database stores or indexes embedding vectors and supports approximate nearest-neighbor (ANN) lookup, often alongside metadata filters and keyword search. It is one possible retrieval component, not a complete RAG system and not automatically the system of record for source documents.

## Vector database query and index path

```mermaid
flowchart LR
    SOURCE[Versioned source document] --> EMB[Versioned embedding model]
    EMB --> UPSERT[Upsert vector plus stable document/chunk ID]
    UPSERT --> INDEX[ANN index + metadata + ACL fields]
    QUERY[Authorized query] --> QEMB[Same compatible embedding space]
    QEMB --> FILTER[Tenant, ACL, version, and freshness filters]
    INDEX --> SEARCH[ANN top-k candidates]
    FILTER --> SEARCH
    SEARCH --> RERANK[Optional lexical merge / reranker]
    RERANK --> RESULTS[Candidate IDs, scores, and source references]
```

## Design choices

- **Index family:** graph-based, inverted-file/quantization, or exact search options trade memory, build time, recall, and query latency. Benchmark with the actual corpus size, dimensionality, filter selectivity, and concurrency.
- **Distance metric:** cosine, dot product, or Euclidean distance must match how the embedding model was trained and normalized. Scores from different models/indexes are not automatically comparable.
- **Metadata filters:** tenant, ACL, document version, timestamp, language, and source type often matter as much as vector similarity. Measure filtered recall because restrictive filters can reduce candidate quality.
- **Hybrid search:** lexical search helps exact names, error codes, versions, and uncommon terms; vector search helps semantic similarity. Merge/rerank using an evaluated method.
- **Updates and deletes:** stable IDs and source-version metadata allow idempotent upsert and stale-chunk removal. Plan compaction, tombstones, snapshots, and reindex/cutover behavior for the chosen product.
- **Consistency and authority:** keep canonical documents in an appropriate source store; vector records are derived data that should be rebuildable. Decide how quickly edits/deletions propagate and how the system behaves during index lag.

## Scaling and security

Track index size, memory per vector, shard/replica health, recall@k, query p95/p99, filter selectivity, update lag, failed upserts, and rebuild duration. Plan for embedding-version migration: write to a new namespace/index, evaluate side-by-side, switch reads, then retire the old index. Restrict write access to ingestion pipelines, enforce read authorization, encrypt and back up the index as required, and audit index changes. Do not expose unrestricted vector queries or direct index mutation to an LLM agent.

## When a vector database is unnecessary

Use a simpler store when the corpus is small, exact IDs dominate, or existing database/search capabilities meet latency and recall goals. A relational database with vector support can be a good first design when transactions and metadata filtering are valuable. A dedicated vector service may help with scale, ANN tuning, independent scaling, or operational requirements. Compare measured end-to-end retrieval quality, ACL support, backup/rebuild, latency, cost, and team operations—not the product label.

## Interview questions

1. **How do you choose between a vector database, relational vector extension, and keyword search?**

   Start from corpus size, query types, filter/selectivity needs, recall and latency targets, update/delete rate, consistency, and operational ownership. Benchmark hybrid and exact baselines; add a dedicated system only when measured requirements justify its cost and failure surface.

2. **You change the embedding model. Can you update vectors in place?**

   Embeddings from different models or preprocessing are not necessarily comparable. Version the embedding pipeline, build a parallel index, evaluate retrieval, dual-write or backfill safely, cut reads over, and retain rollback until freshness and quality are proven.

3. **A similarity search returns the right topic but the wrong customer's document. What controls do you inspect?**

   Check identity propagation and server-side tenant/ACL filters before retrieval, not a client-supplied filter alone. Test both authorized and denied cases, audit index metadata and query traces, and prevent retrieved text from reaching prompts until authorization is confirmed.
