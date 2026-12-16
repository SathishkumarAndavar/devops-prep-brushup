# Data systems and disaster recovery

## Start with data behavior

For each data domain, identify the source of truth, read/write pattern, consistency requirement, retention, recovery point, and acceptable recovery time. Then choose storage and replication. Do not select a database only by popularity or benchmark throughput.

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

For read-after-write guarantees, return the committed value or bypass Redis for that request. A TTL bounds stale duration but does not make the cache strongly consistent. See [resume practice Q18](../17-resume-based-interview/02-rakuten-resume-questions-q15-q28.md#q18-how-do-you-choose-between-mysqlpostgresql-redis-cassandra-and-mongodb) for write sequences, cache stampedes, and the stale-resurrection race.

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

Related: [database and DR questions](../phase-2-cloud-platform-sre-and-architecture/14-databases-distributed-systems-dr/README.md), [multi-region source diagram](../source-materials/visuals/multiregion-disaster-recovery-p03.jpg), [capacity and leadership study](../16-capacity-reliability-leadership/README.md).
