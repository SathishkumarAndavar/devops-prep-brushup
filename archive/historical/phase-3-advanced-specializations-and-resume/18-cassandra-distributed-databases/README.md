# Cassandra and Distributed Databases

**Source:** Interview Preparation Plan.pdf, pages 745-772. Original question numbering, answers, examples, code and order are retained. The supplied edition and its visual links are documented in the companion section below.

**Study companion:** Pair the source prompts with the [focused Cassandra guide](../../read.html?path=guides/specializations/cassandra.md) and [data/DR guide](../../read.html?path=guides/08-data-dr.md).

## Visual companion

> These images come from the supplied 775-page PDF. Their physical page numbers are separate from the historical 922-page edition cited in the source note above. See the [complete visual index](../../read.html?path=resources/source-materials/visuals/README.md) and the [editable supplemental flows](../../read.html?path=resources/diagrams/README.md).

No directly matched diagram is embedded for this topic in the supplied PDF. Use the visual index to browse adjacent topics; do not treat a general architecture picture as topic-specific evidence.

### Supplemental quick glance: Cassandra write and read paths

```mermaid
flowchart LR
    APP[Application query] --> COORD[Coordinator selects partition replicas]
    COORD --> RF[Replica nodes write commit log and memtable]
    RF --> ACK{Configured consistency level met?}
    ACK -- Yes --> OK[Acknowledge write]
    ACK -- No --> ERR[Return timeout or unavailable]
    COMPACT[Flush memtables] --> SST[(Immutable SSTables)]
    SST --> MERGE[Compaction and tombstone cleanup]
    APP --> READ[Read by partition key]
    READ --> REPLICAS[Read required replicas]
    REPLICAS --> RECON[Reconcile versions, repair divergence]
    RECON --> APP
```

This is a conceptual flow: exact acknowledgement and reconciliation behavior depends on replication factor, consistency level, topology, and database version. Model queries from their partition key and test repair/compaction behavior. The [database selection and sizing guide](../../read.html?path=guides/08-data-dr.md) compares when a wide-column store fits.


## Original PDF page 745

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Next in the 200-question series:
     - Batch 12 – Cassandra and Distributed Database Engineering (Q41–75): Cassandra
     internals, partitioning, replication, consistency, gossip, compaction, tombstones, hot
     partitions, latency and production troubleshooting.
     The next batch will focus heavily on the kinds of high-throughput, low-latency database
     problems that a large coupon and loyalty platform can encounter.
     You said:
                                                                                                                   Batch 12

     ChatGPT said:
     Batch 12 – Cassandra and Distributed Database Engineering
       35 Questions Q41–Q75
     Rakuten Lead / Principal SRE Interview Preparation
     This batch focuses on Cassandra internals, distributed database architecture, replication,
     consistency, partition design, performance optimization, failure recovery and production
     troubleshooting.
     The examples use a coupon platform handling millions of users, high transaction volume and
     promotional traffic spikes.
     Section 1 – Cassandra architecture and internals
     Q41. What is Apache Cassandra? Why would you choose it over MySQL?
     Answer:
     Apache Cassandra is a distributed, wide-column NoSQL database designed for high
     availability, horizontal scalability and high write throughput.
     Unlike traditional relational databases, Cassandra distributes data across multiple nodes
     using partitioning and replication.
     Feature                         Cassandra                                         MySQL
     Architecture                    Distributed peer-to-peer                          Typically primary/replica
     Data model                      Wide-column                                       Relational
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 746

12/15/26, 6:48 PM                                                  Interview Preparation Plan




     Scaling                         Horizontal                                          Vertical and horizontal options
     Joins                           Not designed for joins                              Supports joins
     Transactions                    Limited, different semantics                        ACID transactions
     Write throughput                High at scale                                       Depends on architecture
     Availability                    Designed for multi-node availability                Depends on deployment
     Rakuten example:
     Consider a coupon platform storing redemption events.
     Cassandra could store high-volume redemption records distributed across many nodes.
     MySQL could manage transactional data requiring relational constraints and multi-row
     transactions.
     Principal-level answer: I wouldn't choose Cassandra simply because it scales horizontally. I
     would evaluate access patterns, consistency requirements, query patterns, write volume and
     operational complexity first.
     Q42. Explain Cassandra architecture.
     Answer:
     Cassandra uses a peer-to-peer distributed architecture. There is no permanent master node
     responsible for all writes.
     Every node can coordinate requests.




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 747

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Main components:
      1. Node: Individual Cassandra server.
      2. Cluster: Collection of Cassandra nodes.
      3. Data center: Logical grouping of nodes.
      4. Partitioner: Determines which nodes own a partition.
      5. Coordinator: Receives and coordinates a client request.
      6. Commit log: Durable write-ahead log.
      7. Memtable: In-memory write structure.
      8. SSTable: Immutable on-disk storage file.
      9. Compaction: Merges SSTables and removes obsolete data when safe.
     Q43. What is a Cassandra coordinator node?
     Answer:
     The coordinator is the node that receives a client request and coordinates the operation with
     the replicas responsible for the requested partition.
     Example:
     Application
             |
     Coordinator: Node 1
             |
             +---- Replica: Node 2
             |
             +---- Replica: Node 3
             |
             +---- Replica: Node 4


     The coordinator:
         Determines the partition key.
         Identifies replicas.
         Sends the request to replicas.
         Tracks acknowledgements.
         Returns the result according to the consistency level.

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 748

12/15/26, 6:48 PM                                                Interview Preparation Plan



     The coordinator does not need to own the data itself.
     Production issue: A badly distributed application workload can overload particular
     coordinators even when the underlying storage nodes appear healthy.
     Q44. Explain Cassandra's data model.
     Answer:
     Cassandra uses a query-oriented data model.
     Main concepts:
         Keyspace.
         Table.
         Partition key.
         Clustering columns.
         Regular columns.
     Example:
     CREATE KEYSPACE coupon_platform
     WITH replication = {
          'class': 'NetworkTopologyStrategy',
          'dc1': 3
     };


     CREATE TABLE coupon_platform.redemptions (
             customer_id UUID,
             redemption_date DATE,
             redemption_time TIMESTAMP,
             coupon_id UUID,
             amount DECIMAL,
             status TEXT,
             PRIMARY KEY (
                    (customer_id, redemption_date),
                    redemption_time,
                    coupon_id
             )
     );


     Here:
             customer_id            and redemption_date form the partition key.
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 749

12/15/26, 6:48 PM                                                Interview Preparation Plan



             redemption_time  and coupon_id are clustering columns.
     The design allows efficient retrieval of a customer's redemption records for a particular date.
     Q45. What is a partition key in Cassandra?
     Answer:
     A partition key determines how data is distributed across Cassandra nodes.
     Cassandra hashes the partition key using its partitioner, then uses the resulting token to
     determine the responsible replicas.
     Example:
     PRIMARY KEY ((customer_id), coupon_id)


     Here, customer_id is the partition key.
     All records for a given customer are stored within the same logical partition.
     Important: A poorly chosen partition key can create hot partitions.
     For example, using a constant partition key:
     PRIMARY KEY ((region), customer_id)


     If most traffic belongs to one region, that partition could become a bottleneck.
     Q46. What are clustering columns?
     Answer:
     Clustering columns determine the ordering of rows within a partition.
     Example:
     CREATE TABLE coupon_events (
             customer_id UUID,
             event_date DATE,
             event_time TIMESTAMP,
             coupon_id UUID,
             status TEXT,


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 750

12/15/26, 6:48 PM                                                Interview Preparation Plan



             PRIMARY KEY (
                    (customer_id, event_date),
                    event_time,
                    coupon_id
             )
     ) WITH CLUSTERING ORDER BY (
             event_time DESC
     );


     The query can efficiently retrieve the latest coupon events for a customer on a particular
     date.
     Clustering columns are especially useful for time-series and event-oriented data.
     Q47. Explain the Cassandra write path.
     Answer:
     A Cassandra write typically follows this path:




     Detailed flow:
      1. Client sends a write.
      2. Coordinator identifies replicas.
      3. Replicas append the mutation to the commit log.
      4. Mutation is applied to the memtable.

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 751

12/15/26, 6:48 PM                                                Interview Preparation Plan



       5. Replicas acknowledge according to the requested consistency level.
       6. The memtable is flushed to disk as an SSTable.
       7. Background compaction merges SSTables.
     The commit log protects against losing acknowledged writes during process or machine
     failure, subject to the configured durability and storage guarantees.
     Q48. What is a Cassandra read path?
     Answer:
     The read path retrieves data from the relevant replicas.
     It can involve:
        1. Checking the memtable.
        2. Checking row and partition caches, if enabled and applicable.
        3. Consulting Bloom filters.
        4. Checking partition indexes and SSTable metadata.
        5. Reading relevant SSTable data.
        6. Merging results and reconciling versions.
     Example:
     Client
         |
     Coordinator
         |
     Replica
         |
         +-- Memtable
         +-- SSTable 1
         +-- SSTable 2
         +-- SSTable 3
         |
     Merged Result


     Many SSTables, inefficient queries and tombstones can increase read latency.
     Q49. What is the difference between a commit log, memtable and SSTable?
     Answer:

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 752

12/15/26, 6:48 PM                                                  Interview Preparation Plan



     Component                            Purpose                                               Storage
     Commit log                           Write durability and recovery                         Disk
     Memtable                             Buffer recent writes                                  Memory
     SSTable                              Persistent sorted data                                Disk
     Think of the write flow as:
     Write request
             |
     Commit log
             |
     Memtable
             |
     Flush
             |
     SSTable


     An SSTable is immutable. Cassandra creates new SSTables rather than updating existing
     SSTables in place.
     Q50. What is compaction in Cassandra?
     Answer:
     Compaction is a background process that merges SSTables.
     It helps:
          Reduce obsolete versions.
          Remove eligible tombstones.
          Improve read efficiency.
          Control the number of SSTables.
     Common strategies:
     Strategy                Typical workload
     STCS                    General workloads with similarly sized SSTables
     LCS                     Read-heavy workloads where read amplification matters
     TWCS                    Time-series and time-window-oriented data

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 753

12/15/26, 6:48 PM                                                Interview Preparation Plan



     Example:
     nodetool compactionstats
     nodetool tablestats coupon_platform.redemptions


     Production concern: Compaction consumes CPU, disk bandwidth and temporary disk
     space. Running large compactions during a traffic spike can worsen latency.
     Q51. What is a Bloom filter in Cassandra?
     Answer:
     A Bloom filter is a probabilistic data structure used to determine whether an SSTable may
     contain a particular partition.
     It helps avoid unnecessary disk reads.
     It has two possible outcomes:
          Definitely not present.
          Possibly present.
     A false positive is possible, but a false negative is not expected under normal correct
     operation.
     Bloom filters improve read efficiency, especially when data is spread across many SSTables.

     Section 2 – Replication and consistency
     Q52. Explain replication in Cassandra.
     Answer:
     Replication means storing copies of data across multiple nodes.
     Cassandra uses a replication factor to determine the number of replicas for each partition.
     Example:
     CREATE KEYSPACE coupon_platform
     WITH replication = {
         'class': 'NetworkTopologyStrategy',
         'dc1': 3,


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 754

12/15/26, 6:48 PM                                                          Interview Preparation Plan



          'dc2': 3
     };


     This specifies three replicas in each data center.
     For a production deployment, NetworkTopologyStrategy is generally preferred because it
     allows replica placement to account for data-center topology.
     Benefits:
          Node failure tolerance.
          Improved availability.
          Multi-data-center deployment.
          Read availability from multiple replicas.
     Q53. What is the difference between SimpleStrategy and NetworkTopologyStrategy?
     Answer:
     SimpleStrategy                                              NetworkTopologyStrategy
     Intended for simple or single-DC use                        Intended for production topology-aware deployments
     No DC awareness                                             DC-aware
     Places replicas using token-ring                            Places replicas according to configured DCs and rack
     ordering                                                    awareness
     Example production configuration:
     CREATE KEYSPACE coupon_platform
     WITH replication = {
          'class': 'NetworkTopologyStrategy',
          'singapore_dc': 3,
          'tokyo_dc': 3
     };



     Q54. Explain consistency levels in Cassandra.
     Answer:
     Consistency level determines how many replica responses are required before a request
     succeeds.

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 755

12/15/26, 6:48 PM                                                Interview Preparation Plan



     Important consistency levels include:
          ONE
          TWO
          THREE
          QUORUM
          ALL
          LOCAL_ONE
          LOCAL_QUORUM
          EACH_QUORUM
          SERIAL
          LOCAL_SERIAL
     Example:
     If replication factor is 3:
     QUORUM = 2 acknowledgements


     For a read at QUORUM, Cassandra must receive responses from two replicas.
     Consistency levels let applications trade latency and availability against stronger consistency
     guarantees.
     Q55. Explain QUORUM consistency with an example.
     Answer:
     Suppose a partition has three replicas:
     Replica A
     Replica B
     Replica C


     For a replication factor of 3:
                                                    QU ORU M = ⌊3/2⌋ + 1 = 2

     A write at QUORUM needs two replica acknowledgements.
     A read at QUORUM needs responses from two replicas.
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 756

12/15/26, 6:48 PM                                                Interview Preparation Plan




     If read and write replica sets overlap, timestamp-based reconciliation can provide read-after-
     write consistency under the relevant Cassandra assumptions.
     However, quorum does not mean every request is globally serializable. Concurrent writes,
     timestamps, failure conditions and data-center topology still matter.
     Q56. What is the difference between LOCAL_QUORUM and QUORUM?
     Answer:
        QUORUM: Requires acknowledgements from a quorum of replicas across the replica
        set, potentially spanning data centers.
        LOCAL_QUORUM: Requires a quorum of replicas in the coordinator's local data center.
     Example:
     DC1: 3 replicas
     DC2: 3 replicas


     If an application runs in DC1, LOCAL_QUORUM can complete using the DC1 replicas.
     This generally reduces cross-region latency.
     For multi-region applications, I would evaluate local consistency requirements and replication
     behaviour carefully rather than automatically choosing QUORUM for every request.
     Q57. What is Cassandra's tunable consistency?
     Answer:
     Cassandra allows clients to select consistency levels per operation.
     For example:
     Coupon metadata read: LOCAL_ONE
     Redemption write: LOCAL_QUORUM


     This is useful because not every operation has the same business requirements.
     For a coupon platform:
         Browsing coupon descriptions might tolerate slightly stale data.

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 757

12/15/26, 6:48 PM                                                Interview Preparation Plan



         Redemption eligibility and transaction records may need stronger coordination with the
         authoritative transactional system.
     The choice must follow business semantics, not just performance benchmarks.
     Q58. Explain the CAP theorem in the context of Cassandra.
     Answer:
     CAP says that during a network partition, a distributed system cannot simultaneously
     guarantee both linearizable consistency and availability for every request.
     Cassandra is commonly described as an AP-oriented distributed database because it is
     designed to remain available across many partition scenarios, with tunable consistency.
     However, its behaviour depends on consistency level, topology and failure conditions.
     Example:
     If a replica is unavailable:
           A request at ONE may still succeed.
           A request at ALL will fail.
           A request at QUORUM may succeed if enough replicas are reachable.
     Principal-level answer: CAP is not a simple label that predicts every operation. I would
     reason about the actual failure scenario, consistency level, business impact and recovery
     behaviour.
     Q59. What is eventual consistency?
     Answer:
     Eventual consistency means that replicas may temporarily hold different values but can
     converge when updates are propagated and reconciliation occurs.
     Example:
     Time 1:
     Replica A = ACTIVE
     Replica B = ACTIVE


     Time 2:
     Replica A = REDEEMED
     Replica B = ACTIVE


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 758

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Time 3:
     Replica A = REDEEMED
     Replica B = REDEEMED


     The application must decide whether this behaviour is acceptable.
     For coupon redemption, duplicate redemption is a business-critical risk. I would not rely on
     eventual consistency alone to enforce a single-use coupon rule.
     Q60. How does Cassandra resolve conflicting writes?
     Answer:
     Cassandra uses timestamps to reconcile competing mutations. In ordinary last-write-wins
     reconciliation, the mutation with the greatest timestamp takes precedence.
     Example:
     Replica A:
     status = ACTIVE
     timestamp = 100


     Replica B:
     status = REDEEMED
     timestamp = 110


     The mutation with timestamp 110 wins during reconciliation.
     This introduces an important risk: incorrect client clock configuration or manually supplied
     timestamps can cause unexpected write resolution.
     Use well-managed clocks, avoid unsafe timestamp manipulation and understand the
     application consequences of last-write-wins behaviour.
     Q61. What is hinted handoff?
     Answer:
     Hinted handoff allows a coordinator to store a hint for an unavailable replica when a write
     succeeds on other replicas.
     When the unavailable replica returns, Cassandra can replay the hint to help it catch up.

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 759

12/15/26, 6:48 PM                                                Interview Preparation Plan



     Example:
     Replica A: Available
     Replica B: Available
     Replica C: Down


     Coordinator records hint for C.


     Replica C recovers.
     Hint is replayed.


     Hinted handoff is a repair aid, not a replacement for anti-entropy repair.
     Q62. What is anti-entropy repair?
     Answer:
     Repair synchronizes replica data by comparing partition information and streaming
     differences.
     Cassandra repair commonly uses Merkle trees to identify differences between replicas.
     Example:
     nodetool repair coupon_platform redemptions


     For large production clusters, repair must be planned carefully.
     Consider:
          Repair scope.
          Streaming bandwidth.
          Disk utilization.
          CPU load.
          Compaction pressure.
          Repair completion and consistency.
     Skipping repair for extended periods can leave replicas divergent and increase the risk of
     stale or missing data.



https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 760

12/15/26, 6:48 PM                                                Interview Preparation Plan



     Section 3 – Cassandra performance and troubleshooting
     Q63. What is a hot partition? How would you troubleshoot it?
     Answer:
     A hot partition occurs when a disproportionate amount of traffic targets one partition.
     Example:
     PRIMARY KEY ((campaign_id), customer_id)


     If a major promotional campaign sends most redemption traffic to one campaign_id , the
     partition can become a bottleneck.
     Symptoms:
           High latency for a particular query.
           Uneven node utilization.
           High coordinator or replica load.
           Request timeouts.
           Skewed partition sizes.
     Possible solutions:
        1. Redesign the partition key.
        2. Introduce bucketing or sharding.
        3. Distribute writes across multiple partition keys.
        4. Avoid unbounded partition growth.
        5. Validate the new design using production-like load tests.
     Example:
     Instead of:
     campaign_id


     Use a carefully selected composite distribution key:
     (campaign_id, bucket_id)


     The application must know how to calculate and query the bucket.
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 761

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Q64. What are tombstones in Cassandra?
     Answer:
     Tombstones are deletion markers used to record deleted data.
     Because Cassandra is distributed, deleting a record immediately from every replica is not
     safe.
     Tombstones allow replicas to reconcile deletion with older copies.
     Example:
     DELETE FROM coupon_platform.redemptions
     WHERE customer_id = '...'
         AND redemption_date = '[REDACTED PHONE]'
         AND redemption_time = '[REDACTED PHONE]T10:00:00Z'
         AND coupon_id = '...';


     The delete creates a tombstone.
     Tombstones are eventually removed during compaction after the relevant grace period and
     safe replica-repair conditions are satisfied.
     Too many tombstones can cause read latency and tombstone-related query failures.
     Q65. How do you troubleshoot high tombstone warnings?
     Answer:
     First, identify the affected table and query.
     Useful commands:
     nodetool tablestats coupon_platform
     nodetool compactionstats
     nodetool tpstats


     Investigate:
         High deletion volume.
         Expiring TTL data.
         Poorly bounded partitions.
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 762

12/15/26, 6:48 PM                                                Interview Preparation Plan



          Queries scanning many deleted cells.
          Compaction backlog.
          Repair schedule and replica health.
     Mitigation:
          Redesign data retention.
          Avoid frequent row-by-row deletes where a time-bucket design is better.
          Use TTL carefully.
          Keep compaction healthy.
          Ensure repair processes run correctly.
     Do not simply lower tombstone warning thresholds. That hides symptoms rather than fixing
     the data-model problem.
     Q66. What is TTL in Cassandra?
     Answer:
     TTL stands for Time To Live. It automatically expires data after a configured period.
     Example:
     INSERT INTO coupon_platform.coupon_events (
             customer_id,
             event_date,
             event_time,
             coupon_id,
             status
     )
     VALUES (
             123,
             '[REDACTED PHONE]',
             '[REDACTED PHONE]T10:00:00Z',
             456,
             'REDEEMED'
     )
     USING TTL 2592000;


     The TTL is 30 days.
     When the TTL expires, Cassandra marks the data for expiration using tombstone semantics.

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 763

12/15/26, 6:48 PM                                                Interview Preparation Plan



     Production consideration: TTL is useful for temporary coupon events and retention-
     controlled records, but it should not be used carelessly for financial or audit records that
     require long-term retention.
     Q67. What are the common reasons for high Cassandra read latency?
     Answer:
     Common causes:
       1. Too many SSTables.
       2. High tombstone density.
       3. Poor partition-key design.
       4. Oversized partitions.
       5. Disk saturation.
       6. Compaction backlog.
       7. Replica unavailability.
       8. Cross-data-center reads.
       9. Inefficient application queries.
     10. Garbage collection pauses.
     Troubleshooting:
     nodetool tablestats coupon_platform
     nodetool compactionstats
     nodetool tpstats
     nodetool status
     iostat -xz 1


     Correlate Cassandra metrics with application p95/p99 latency.
     Q68. What are the common reasons for high Cassandra write latency?
     Answer:
     Possible causes:
         Commit log disk latency.
         CPU saturation.
         Network packet loss.
         Replica overload.
         Too many concurrent writes.

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 764

12/15/26, 6:48 PM                                                Interview Preparation Plan



         Garbage collection pauses.
         Memtable flush pressure.
         Compaction contention.
         Unhealthy coordinator nodes.
     I would examine:
     nodetool tpstats
     nodetool compactionstats
     nodetool netstats
     iostat -xz 1


     I would also inspect write latency at the application driver, because client-side queueing and
     timeouts can make database latency appear worse than the actual server processing time.
     Q69. What is the difference between STCS, LCS and TWCS?
     Answer:
     Strategy           Full name                                        Suitable workload
     STCS               Size-Tiered Compaction Strategy                  General write-heavy workloads
     LCS                Leveled Compaction Strategy                      Read-heavy workloads
     TWCS               Time-Window Compaction Strategy                  Time-series and TTL-based workloads
     STCS: Groups similarly sized SSTables for compaction.
     LCS: Organizes SSTables into levels to improve read predictability, usually at the cost of
     more write amplification.
     TWCS: Groups SSTables by time windows. It can work well when data is written with
     reasonably consistent time characteristics and expires according to retention policies.
     Do not choose a compaction strategy solely based on generic recommendations. Benchmark
     using realistic data and access patterns.
     Q70. How would you troubleshoot Cassandra node failure?
     Answer:
     Start with cluster health:

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 765

12/15/26, 6:48 PM                                                Interview Preparation Plan




     nodetool status
     nodetool describecluster
     nodetool netstats
     nodetool tpstats


     Investigate:
       1. Is the node process running?
       2. Is the machine healthy?
       3. Is disk space available?
       4. Is the network reachable?
       5. Are other nodes reporting failures?
       6. Is the node experiencing GC pauses?
       7. Is the node overloaded?
       8. Are replicas still available at the application's consistency level?
     After recovering the node, validate streaming, hints, repair requirements and application
     latency.
     Avoid immediately running destructive cleanup or replacement commands without
     understanding the node's data and cluster topology.
     Q71. How do you perform Cassandra backup and restore?
     Answer:
     Cassandra supports snapshot-based backups and incremental backup options.
     Example:
     nodetool snapshot coupon_platform


     This creates snapshots of SSTable files.
     For a production backup strategy:
         Schedule consistent snapshots.
         Export backup files to durable external storage.
         Maintain encryption and access control.
         Track backup metadata.
         Validate retention.
         Perform periodic restore drills.
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 766

12/15/26, 6:48 PM                                                Interview Preparation Plan




     A backup is useful only if it can be restored.
     I would measure actual recovery time and verify that the restored cluster contains the
     required data.

     Section 4 – Advanced distributed database engineering
     Q72. What is the difference between Cassandra and Redis?
     Answer:
     Redis and Cassandra solve different problems.
     Feature          Cassandra                                                Redis     Primary use      Distributed persistent storage                           In-memory data store/cache
     Data persistence Durable SSTables and commit log                          Configurable persistence
     Latency          Generally higher                                         Very low for in-memory operations
     Data volume      Designed for large distributed datasets                  Constrained by memory and architecture
     Use cases        Event history, high-volume records                       Cache, counters, sessions, rate limiting
     For Rakuten:
         Redis could hold frequently accessed coupon metadata or carefully designed short-
         lived state.
         Cassandra could hold high-volume event records and customer activity history.
     I would not use either as a substitute for a transactional system without validating the
     consistency and business requirements.
     Q73. What is the difference between Cassandra and DynamoDB?
     Answer:
     Feature               Cassandra                                                   DynamoDB
     Deployment            Self-managed or managed distributions                       AWS-managed
     Scaling               Cluster/node management or managed service                  AWS-managed capacity
     Data model            Wide-column                                                 Key-value/document

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 767

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Operations Repair, compaction, node management                                    Less infrastructure maintenance
     Consistency Tunable consistency                                                   Configurable consistency options
     Portability Multiple deployment options                                           AWS-specific service
     Choose based on deployment environment, operational capabilities, cost, consistency,
     workload and portability requirements.
     Q74. How would you design a Cassandra data model for a high-throughput coupon
     redemption platform?
     Answer:
     I would begin with access patterns rather than designing a normalized relational schema.
     Example access patterns:
       1. Fetch redemptions for a customer by date.
       2. Fetch redemptions for a coupon by campaign.
       3. Retrieve recent redemption events.
       4. Track transaction status.
     A possible customer-oriented table:
     CREATE TABLE coupon_redemptions_by_customer (
             customer_id UUID,
             bucket_date DATE,
             redemption_time TIMESTAMP,
             redemption_id UUID,
             coupon_id UUID,
             status TEXT,
             amount DECIMAL,
             PRIMARY KEY (
                    (customer_id, bucket_date),
                    redemption_time,
                    redemption_id
             )
     ) WITH CLUSTERING ORDER BY (
             redemption_time DESC
     );


     A separate campaign-oriented table may be required:

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 768

12/15/26, 6:48 PM                                                Interview Preparation Plan




     CREATE TABLE coupon_redemptions_by_campaign (
             campaign_id UUID,
             bucket_date DATE,
             shard_id INT,
             redemption_time TIMESTAMP,
             redemption_id UUID,
             customer_id UUID,
             status TEXT,
             PRIMARY KEY (
                    (campaign_id, bucket_date, shard_id),
                    redemption_time,
                    redemption_id
             )
     );


     The shard ID distributes writes across multiple partitions. The application must calculate and
     manage it.
     Important design decisions:
         Bound partition sizes.
         Avoid unbounded time-series partitions.
         Define retention and TTL.
         Use appropriate replication.
         Avoid inefficient ALLOW FILTERING queries.
         Benchmark with realistic promotional traffic.
     Business-critical warning: Cassandra should not independently guarantee that a single-use
     coupon cannot be redeemed twice merely through an eventual-consistency write. Use an
     authoritative atomic redemption mechanism or a carefully designed idempotency and
     transaction workflow.
     Q75. How would you architect a multi-region Cassandra deployment for Rakuten?
     Answer:
     I would consider a multi-data-center architecture with replica placement aligned to the
     application's geography.




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 769

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Example keyspace:
     CREATE KEYSPACE coupon_platform
     WITH replication = {
          'class': 'NetworkTopologyStrategy',
          'singapore_dc': 3,
          'japan_dc': 3
     };


     Architecture considerations:
       1. Use LOCAL_QUORUM for appropriate local operations.
       2. Configure cross-DC replication.
       3. Design rack-aware replica placement.
       4. Monitor inter-DC replication and network health.
       5. Plan repair and backup processes.
       6. Define recovery procedures for DC failures.
       7. Test failover and restoration.
       8. Avoid assuming that local consistency guarantees global transactional consistency.
     Principal-level consideration:
     For coupon redemption, I would explicitly identify which data can tolerate asynchronous
     replication and which operations require stronger coordination. I would not promise globally
     exactly-once redemption just because Cassandra is deployed in two regions.



https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 770

12/15/26, 6:48 PM                                                Interview Preparation Plan



     Batch 12 – Production troubleshooting cheat sheet
     These are useful commands to remember for the interview.
     Command                                                      Purpose
      nodetool status                                             Node and cluster health
      nodetool info                                               Node information
      nodetool tpstats                                            Thread pool statistics
      nodetool compactionstats                                    Compaction activity
      nodetool tablestats                                         Table-level statistics
      nodetool netstats                                           Network and streaming status
      nodetool repair                                             Replica synchronization
      nodetool snapshot                                           Create snapshot
      nodetool describecluster                                    Cluster information
      nodetool gcstats                                            Garbage collection statistics

     Principal-level scenario questions to practise
        Scenario 1: Promotional traffic spike
        Coupon redemption traffic increases 15x. Cassandra p99 latency rises from 15 ms to 500
        ms.
        What do you investigate first?
        Expected areas: hot partitions, coordinator saturation, disk latency, compaction, tombstones, replica
        health and client-driver queueing.

        Scenario 2: Regional network failure
        Singapore loses connectivity to Japan. Both regions are receiving coupon redemption
        requests.
        How do you prevent inconsistent business outcomes?
        Expected areas: consistency levels, local quorum, business ownership, idempotency, transaction
        authority and controlled failover.

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 771

12/15/26, 6:48 PM                                                Interview Preparation Plan




        Scenario 3: Sudden tombstone-related read failures
        An application begins receiving tombstone warnings and read timeouts after a retention
        policy change.
        How do you resolve this without destabilizing production?
        Expected areas: data model, TTL, partition sizes, compaction, repair and gradual remediation.

        Scenario 4: One Cassandra node is overloaded
        One node has 95% CPU utilization, while the rest of the cluster is at 35%.
        How do you determine whether this is a hot partition or coordinator imbalance?
        Expected areas: request distribution, partition-level workload analysis, token ownership, driver
        routing and coordinator metrics.

     Batch 12 – Revision checklist
        Preparation progress                                                                           0/18
               Cassandra architecture and peer-to-peer design
               Partition keys and clustering columns
               Write and read paths
               Commit log, memtable and SSTables
               Compaction strategies
               Bloom filters
               Replication factor and NetworkTopologyStrategy
               QUORUM vs LOCAL_QUORUM
               CAP and eventual consistency
               Last-write-wins and timestamps
               Hinted handoff and repair
               Hot partitions and data modeling

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 772

12/15/26, 6:48 PM                                                Interview Preparation Plan



               Tombstones and TTL
               Read and write latency troubleshooting
               Node failure and recovery
               Backup and restore
               Cassandra vs Redis vs DynamoDB
               Multi-region architecture and business consistency
       Batch 12 completed
     Progress:
         Original preparation: 550 questions.
         Batch 11: AI/LLM-driven SRE and AIOps — 40 questions.
         Batch 12: Cassandra and Distributed Database Engineering — 35 questions.
         Completed in this additional series: 75 / 200.
     Next: Batch 13 – Java/Kotlin and JVM Production Troubleshooting (Q76–Q110).
     That batch will cover JVM internals, garbage collection, heap dumps, thread dumps,
     deadlocks, memory leaks, Java microservices performance, Kotlin coroutines, connection
     pools and troubleshooting JVM applications running inside Kubernetes.
     You said:
                                                                                              Batch 13

     ChatGPT said:
     Batch 13 – Java/Kotlin and JVM Production Troubleshooting
       35 Questions Q76–Q110
     Rakuten Lead / Principal SRE Interview Preparation
     This batch focuses on Java, Kotlin, JVM internals, garbage collection, memory management,
     thread dumps, deadlocks, microservices performance and production troubleshooting in
     Kubernetes.
     For this role, you don't necessarily need to be a Java application developer. However, as a
     Principal SRE, you must understand how JVM-based applications behave under heavy
     production traffic and how to diagnose failures without relying entirely on application
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

