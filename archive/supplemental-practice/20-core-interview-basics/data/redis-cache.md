# Redis and caching: core interview question

## Q331. Explain cache-aside and how you handle stale or missing entries.

**Answer**

In cache-aside, the application checks the cache, reads from the source of truth on a miss, and populates the cache with an expiry. On writes, invalidate or update the cache using a deliberate consistency strategy. Use TTL jitter, request coalescing, or stale-while-revalidate to reduce stampedes, and never assume the cache is authoritative unless the design explicitly makes it so.

**Reference:** [Redis caching patterns](https://redis.io/docs/latest/develop/use/patterns/).
