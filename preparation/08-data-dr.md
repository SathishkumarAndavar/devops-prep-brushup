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
