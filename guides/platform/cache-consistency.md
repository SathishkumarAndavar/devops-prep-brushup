# Cache and database consistency

[← Platform follow-up topic map](../13-node-selection-storage-cache.md)

These practice prompt numbers are retained from the former consolidated guide.

## 6. Redis and database synchronization patterns

For a cache in front of a durable database, the database is usually the source of truth. Redis does not become the primary database merely because the application writes the cache first. A cache and relational database generally do not share one atomic transaction, so choose the inconsistency window and recovery behavior explicitly.

### Read patterns

**Cache-aside / lazy loading**

```mermaid
sequenceDiagram
    participant A as Application
    participant R as Redis
    participant D as Database
    A->>R: GET key
    alt Cache hit
        R-->>A: Value
    else Cache miss
        R-->>A: Miss
        A->>D: SELECT authoritative row
        D-->>A: Row + version
        A->>R: SET value with TTL
        A-->>A: Return row
    end
```

Advantages: simple, cache can be empty/rebuilt, and only hot data is loaded. Costs: first read is slower, stampedes can hit the database, and entries can be stale until invalidation/TTL.

**Read-through** moves the miss-loading responsibility into a cache abstraction/provider. It simplifies callers but requires that layer to own database lookup, serialization, errors, and invalidation behavior. It does not remove the consistency problem.

### Write patterns

| Pattern | Write order | Strength | Main risk |
|---|---|---|---|
| Cache-aside with invalidation | Commit DB, then delete cache key | Common, simple; DB remains authoritative | Invalidation can fail or race with a concurrent cache fill |
| Write-through | Commit/update DB and synchronously refresh cache before acknowledging | Lower stale-read window for that write path | Higher write latency; partial failure between stores still needs repair |
| Write-behind / write-back | Update cache, acknowledge, persist to DB asynchronously | Low foreground latency and can batch writes | Cache loss/backlog can lose acknowledged writes; ordering and replay are hard |
| Event-driven invalidation / CDC | Commit DB + outbox/change log, then consume event to invalidate/update cache | Reliable decoupling and works across services | Event lag creates temporary staleness; duplicates/order must be handled |

**Cache-aside write sequence:**

```mermaid
sequenceDiagram
    participant A as Application
    participant D as Database
    participant R as Redis
    A->>D: UPDATE row and commit
    D-->>A: Commit succeeds
    A->>R: DEL cache key
    R-->>A: Invalidation result
    Note over A,R: On delete failure, record/retry invalidation and rely on bounded TTL as a safety net
```

Do not delete the cache before the database commit: a concurrent reader could reload the old database value and repopulate the cache. Even deleting after commit has a race where a reader loads an old snapshot before the commit and writes it after invalidation. Mitigations include versioned values, compare-and-set/fencing tokens, outbox-driven invalidation, short TTLs, and read-through to the authoritative store for strict reads.

### How to choose

- Use **cache-aside + post-commit invalidation + TTL** for many read-heavy services when a bounded stale window is acceptable.
- Add **single-flight/request coalescing**, TTL jitter, and stale-while-revalidate where appropriate to protect the database from stampedes.
- Use **write-through** when cache freshness after acknowledged writes matters and added write latency is acceptable. Define what happens if DB succeeds and cache update fails.
- Use **write-behind** only when the business explicitly accepts the durability window and you can monitor queue depth, replay, ordering, and loss. Redis persistence/replication alone does not make an asynchronous database write atomic or equivalent to a committed DB transaction.
- Use **CDC or transactional outbox invalidation** across services or when direct dual writes are unreliable. Consumers must be idempotent and should use entity versions or ordered partitions when ordering matters.
- For money, inventory, authorization, or other correctness-critical reads, use the authoritative database/transactional service or a consistency strategy that proves the required guarantee. Do not depend on a best-effort cache invalidation.

## Diagnostic checklist

### Redis stale data or database overload

1. Compare cache hit/miss, evictions, TTLs, and Redis latency with database query rate/latency.
2. Check whether writes commit before invalidation and whether invalidation failures are retried/observed.
3. Look for stampedes, hot keys, stale repopulation races, and event lag.
4. Verify behavior after Redis restart/flush: bounded database load, safe cache warmup, and no dependency on cache as the durable source.
5. State the allowed staleness window and route correctness-critical operations accordingly.

## Interview questions

7. **How do you keep Redis synchronized with a database?** State the source of truth, write order, invalidation mechanism, stale window, failure repair, and cache-loss behavior. There is no generic atomic Redis+SQL commit.

8. **When is write-behind unacceptable?** When acknowledged data cannot be lost or delayed, such as ledger-like state, unless the write pipeline has a durable log and a separately proven recovery contract.

## Practice scenarios

<details>
<summary>A service writes to its database and Redis cache. Which write pattern is the safe default?</summary>

For a cache, commonly commit the database first and then invalidate Redis, with a TTL as a backstop. This is still eventually consistent and has stale-fill races. Use an outbox/CDC path for reliable asynchronous invalidation when needed; reserve write-behind for workloads with an explicitly accepted durability window.

</details>

## Senior interview questions

4. **A Redis cache occasionally returns an old value after a database update. How do you prevent and repair stale data?**

   Identify the write order and stale-resurrection race. Commit the database transaction first, then reliably publish an outbox/CDC event to invalidate or refresh Redis; make consumers idempotent and version-aware. Use TTL as a bound, not a consistency guarantee. For strict read-after-write, return the committed value or bypass cache, and monitor event lag, failed invalidations, and reconciliation drift.

## References

- Redis caching: [AWS database caching strategies](https://docs.aws.amazon.com/whitepapers/latest/database-caching-strategies-using-redis/types-of-database-caching.html) and [ElastiCache caching strategies](https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/Strategies.html).
