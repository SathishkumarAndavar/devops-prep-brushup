# Vector databases: core interview question

## Q324. What does approximate nearest-neighbor search trade off?

**Answer**

An ANN index reduces search work by finding likely nearest vectors without comparing every item exactly. Index structure and parameters trade recall, query latency, memory, and build/update cost. Benchmark recall@k and end-to-end relevance with production-like filters and queries; exact search can be simpler and more accurate for small collections.

**Reference:** [pgvector: indexes and approximate search](https://github.com/pgvector/pgvector#approximate-search).

## Q428. Search recall drops after a vector index and metadata-filter change. How do you isolate the cause?

**Answer**

Replay a fixed, labeled query set against the old and new index and compare recall@k, result overlap, p95 latency, and filter correctness. Check embedding model/version and normalization, index build completeness, ANN search parameters, candidate counts, metadata types/nulls, and whether filters run before or after candidate selection. Compare with exact search on a representative subset to separate index approximation from embedding or filter errors. Backfill or rebuild from the authoritative document set and switch with a versioned, reversible index rollout.

**Reference:** [pgvector: approximate indexes and tuning](https://github.com/pgvector/pgvector#ivfflat).
