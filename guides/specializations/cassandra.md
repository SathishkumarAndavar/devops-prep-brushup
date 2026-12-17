# Cassandra specialist guide

[← Specialist topic map](../10-specializations.md#choose-a-specialist-route)

## Cassandra and distributed databases

Start from access patterns and partition-key design. Explain partition size, replication factor, consistency level, repair/compaction, tombstones, hot partitions, and failure-domain placement. Relate consistency choices to user-visible behavior and recovery. Avoid claims of a universal consistency level or latency.

```mermaid
flowchart LR
    CLIENT[Client request + consistency level] --> COORD[Coordinator chosen for request]
    COORD --> ROUTE[Partition key maps to token range]
    ROUTE --> R1[Replica A: commit log + memtable]
    ROUTE --> R2[Replica B: commit log + memtable]
    ROUTE --> R3[Replica C: commit log + memtable]
    R1 --> ACK{Enough replica acknowledgements?}
    R2 --> ACK
    R3 --> ACK
    ACK -->|Required consistency met| RESP[Coordinator returns success]
    ACK -->|Not met before timeout| ERR[Timeout / unavailable result]
    R1 --> FLUSH[Memtable flush creates SSTables]
    R2 --> FLUSH
    R3 --> FLUSH
    REPAIR[Repair and compaction operations] -. reconcile replica state .-> R1
    REPAIR -. reconcile replica state .-> R2
    REPAIR -. reconcile replica state .-> R3
```

Read and write consistency levels determine how many replicas must respond; replication factor alone does not define the client guarantee. A hot partition remains a key-distribution problem even when average cluster CPU is low. Include replica placement, hinted handoff/repair behavior supported by the chosen version, and what clients observe on timeout.

Reference: [Cassandra bank](../../read.html?path=archive/historical/phase-3-advanced-specializations-and-resume/18-cassandra-distributed-databases/README.md), [distributed data/DR guide](../../read.html?path=guides/08-data-dr.md).
