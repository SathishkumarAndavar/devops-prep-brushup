# Data systems and disaster recovery

## Start with data behavior

For each data domain, identify the source of truth, read/write pattern, consistency requirement, retention, recovery point, and acceptable recovery time. Then choose storage and replication. Do not select a database only by popularity or benchmark throughput.

## Database types, use cases, and first-order sizing formulas

Choose the data model from the access pattern and correctness contract. “NoSQL” is a broad category, not one consistency model or one scaling strategy. Many systems combine multiple stores; keep one authoritative owner for each fact and define how derived indexes/caches are rebuilt.

| Type | Data/access shape | Good fit | Main trade-off / interview question |
|---|---|---|---|
| **Relational (OLTP)** | Rows, joins, constraints, transactions | Orders, payments, inventory, user/account records requiring constraints and multi-row transactions | How will write contention, connection limits, schema changes, and replicas be handled? |
| **Key-value** | Lookup/update by a known key | Sessions, carts, feature flags, simple low-latency state; Redis or DynamoDB depending on durability/access needs | Is this a cache or durable source of truth? What are TTL, hot-key, and consistency requirements? |
| **Document** | Aggregate documents, flexible nested fields | Catalogs, profiles, content, application objects often read/written as a whole | Which queries need indexes? How large can documents grow, and what needs cross-document transactions? |
| **Wide-column** | Partition key plus clustering columns; data modeled around known queries | High write volume, time-ordered events, globally distributed workloads | Are partition keys well distributed? What are consistency, repair, and denormalization costs? |
| **Graph** | Vertices and relationships with traversals | Fraud rings, dependency maps, recommendation paths, identity relationships | Are deep relationship traversals central enough to justify graph operations and graph-specific scaling? |
| **Time-series** | Timestamped measurements/events, often append-heavy | Metrics, telemetry, device readings, financial tick data | What are ingest rate, cardinality, retention, downsampling, and late-arriving-data rules? |
| **Search/index** | Inverted indexes and relevance queries | Full-text search, filtering, log/event exploration | Usually a derived index: how is it rebuilt, refreshed, and reconciled with the source of truth? |
| **Columnar warehouse / OLAP** | Compressed columns and large scans/aggregations | BI, reporting, historical analysis, batch analytics | How are data freshness, scan cost, partitioning, and concurrent queries controlled? |
| **In-memory cache** | Hot, derived values with low-latency reads | Cache-aside, rate limits, ephemeral coordination when semantics are understood | What is the cache-loss behavior, staleness window, eviction policy, and stampede protection? |

### Sizing equations to structure an estimate

These equations are starting points for a capacity model, not vendor sizing guarantees. Use representative load tests to measure safe per-node, per-partition, or per-replica capacity; include failover headroom and uneven key distribution.

| Estimate | Formula | Use and limits |
|---|---|---|
| **Application/database replicas** | `N = ceil(peak demand / safe measured throughput per replica)` | Use for read pools or stateless query tiers. Define safe throughput at the required latency/error SLO; avoid assuming linear scaling. |
| **Concurrent in-flight requests** | `L = arrival rate × average latency` (Little's Law) | Estimate average concurrency and connection demand. Convert units consistently; tail latency and bursts need separate testing. |
| **Raw retained storage** | `bytes = writes/second × average record bytes × retention seconds` | First-order time-series/log estimate before indexes, compression, replication, and metadata. |
| **Provisioned storage** | `raw bytes × replication factor × index/overhead factor` | Use when factors are measured or conservatively estimated. Replication factor is not the same as backup retention. |
| **Read-cache hit ratio** | `hits / (hits + misses)` | Pair with origin query rate and stale-read/error objectives; a high hit ratio alone does not prove correctness or lower cost. |
| **Shards/partitions** | `ceil(peak throughput / safe measured throughput per shard)` | Initial lower bound only. Add room for skew, rebalance, maintenance, and one shard/zone failure; validate query fan-out and partition-key distribution. |
| **Replication network bandwidth** | `write bytes/second × replication streams × protocol/encoding overhead` | Estimate inter-zone/region capacity and cost; benchmark actual log amplification, compression, and replica lag. |
| **RTO/RPO** | RTO = time to restore service; RPO = acceptable age of lost data | Set as service requirements, then prove with failover and restore exercises; these are not sizing equations. |

**Worked example:** A telemetry service ingests 2,000 records/second at 600 bytes per record and retains 30 days. Raw data is `2,000 × 600 × 30 × 24 × 3,600 = 3,110,400,000,000` bytes, or about **3.11 TB decimal**. With three stored copies and a measured 1.4× index/metadata factor, the rough provision is `3.11 × 3 × 1.4 ≈ 13.1 TB`, before snapshots, compression effects, growth, and operational headroom. State every assumption in the interview.

**Practical selection questions:** Is the access pattern key lookup, relational join, document fetch, relationship traversal, or analytical scan? What is the consistency boundary? What is the expected peak read/write rate and data retention? Which queries must meet p99? How will partition skew, failover, backup restore, and schema evolution be tested?

## Replication and failover flow

```mermaid
flowchart LR
    CLIENT[Client request] --> ROUTE[Regional routing]
    ROUTE --> APP[Application tier]
    APP --> PRIMARY[(Write leader / primary)]
    PRIMARY --> LOG[Replication stream / log]
    LOG --> REPLICA[(Replica or remote region)]
    OBS[Replication lag and health] --> DECIDE{Failover policy}
    PRIMARY --> OBS
    REPLICA --> OBS
    DECIDE -->|primary healthy| PRIMARY
    DECIDE -->|primary unavailable and policy permits| FENCE[Fence old writer]
    FENCE --> PROMOTE[Promote eligible replica]
    PROMOTE --> ROUTE
```

This is a conceptual flow. Actual database failover and consistency semantics vary. Promotion must prevent two writers from accepting conflicting state. A replica can be available but stale; failover policy must define how much data loss is acceptable.

## RTO and RPO

- **RTO:** maximum target time to restore service after a disruption.
- **RPO:** maximum target data loss measured in time before disruption.

These are requirements, not properties guaranteed by a diagram. Demonstrate them with restore and failover exercises. Include detection time, decision time, provisioning, DNS/client caching, application warm-up, and data reconciliation in the measured RTO.

## Backups and restore

Backups need access controls, encryption, retention, integrity checks, and isolation from production credentials. Test point-in-time restore and application-level validation. A backup job succeeding does not prove that the service can be restored within its target.

## Redis and database synchronization

When Redis is a cache, the database normally remains the source of truth. A database commit and Redis update are separate operations, so choose the write order, allowed stale window, and repair path explicitly.

```mermaid
flowchart LR
    READ[Read] --> HIT{Redis hit?}
    HIT -- Yes --> RET[Return cached value]
    HIT -- No --> DBREAD[Read database]
    DBREAD --> FILL[Populate cache with version and TTL]
    FILL --> RET
    WRITE[Write] --> COMMIT[Commit database transaction]
    COMMIT --> EVENT[Outbox / CDC event]
    EVENT --> INVALIDATE[Invalidate or refresh cache]
```

| Pattern | Write behavior | Main trade-off |
|---|---|---|
| Cache-aside | Commit DB, then invalidate Redis; load Redis on read miss | Simple and rebuildable; races and invalidation failures can leave stale data |
| Write-through | Cache layer synchronously persists the write to DB before acknowledging | Smaller stale-read window, higher write latency, and partial-failure repair still required |
| Write-behind | Durable queue accepts the change and writes to DB asynchronously | Fast acknowledgement with a durability window, lag, replay, and ordering risk |
| CDC/outbox | Commit DB plus outbox record; consumer invalidates or refreshes Redis | Supports multiple writers; event lag, duplicates, and ordering must be handled |

For read-after-write guarantees, return the committed value or bypass Redis for that request. A TTL bounds stale duration but does not make the cache strongly consistent. See [resume practice Q18](../supplemental-practice/17-resume-based-interview/02-rakuten-resume-questions-q15-q28.md#q18-how-do-you-choose-between-mysqlpostgresql-redis-cassandra-and-mongodb) for write sequences, cache stampedes, and the stale-resurrection race.

## Disaster recovery decision flow

```mermaid
flowchart TD
    D[Disruption detected] --> I{Is data or service integrity affected?}
    I -- Data corruption --> S[Identify clean point and isolate writes]
    I -- Service outage --> H{Primary still safe to use?}
    H -- Yes --> MIT[Mitigate capacity or dependency failure]
    H -- No --> F{RPO/RTO and replica evidence permit failover?}
    F -- Yes --> PROM[Fence old writer and promote]
    F -- No --> EXT[Restore or recover primary in place]
    PROM --> V[Verify writes, reads, and reconciliation]
    S --> V
    MIT --> V
    EXT --> V
```

Choose recovery behavior by data class:

| Data class | Preferred test | Failure to prove |
|---|---|---|
| Transactional records | Point-in-time restore and end-to-end reconciliation | Records lost or duplicated after recovery |
| Cached derived data | Loss and rebuild test | Cache recovery overloading origin |
| Queues and events | Replay, dead-letter, and consumer-idempotency test | Duplicate side effects or lost oldest work |
| Search/index | Rebuild and shadow-read test | Stale or partial search results |
| Configuration | Restore, drift check, and secret/config scope test | Unknown desired state or unavailable dependencies |

## Common failure questions

| Failure | Questions to answer |
|---|---|
| Replica lag | Which reads can be stale? How is lag detected and bounded? |
| Network partition | Which side accepts writes? What consistency guarantee is sacrificed? |
| Region loss | Who initiates failover? Is capacity and quota already available? |
| Bad migration | Can the app roll back against the new schema? How are old/new versions compatible? |
| Corruption or deletion | Is there an isolated recovery point? How do you identify a clean restore point? |
| Queue backlog | What is oldest-message age? Can consumers catch up without overloading dependencies? |

Related: [database and DR questions](../phase-2-cloud-platform-sre-and-architecture/14-databases-distributed-systems-dr/README.md), [multi-region source diagram](../source-materials/visuals/multiregion-disaster-recovery-p03.jpg), [capacity and leadership study](../supplemental-practice/16-capacity-reliability-leadership/README.md), and the detailed [Redis/database consistency Q&A](../supplemental-practice/17-resume-based-interview/02-rakuten-resume-questions-q15-q28.md#q18-how-do-you-choose-between-mysqlpostgresql-redis-cassandra-and-mongodb).

## Quick self-check

<details>
<summary>The database commit succeeds, but Redis invalidation fails. What is the safe response?</summary>

The database remains authoritative. Record/retry invalidation through a durable outbox or CDC path, make the consumer idempotent, and use a bounded TTL or version check as a backstop. Explain the stale-read window and how cache fills avoid resurrecting older data. Do not claim the two stores committed atomically.

</details>
