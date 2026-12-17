# Vector databases: core interview question

## Q324. What does approximate nearest-neighbor search trade off?

**Answer**

An ANN index reduces search work by finding likely nearest vectors without comparing every item exactly. Index structure and parameters trade recall, query latency, memory, and build/update cost. Benchmark recall@k and end-to-end relevance with production-like filters and queries; exact search can be simpler and more accurate for small collections.

**Reference:** [pgvector: indexes and approximate search](https://github.com/pgvector/pgvector#approximate-search).
