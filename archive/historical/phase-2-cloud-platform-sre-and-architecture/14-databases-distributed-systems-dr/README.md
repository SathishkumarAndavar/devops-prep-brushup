# Databases, Distributed Systems, and DR

**Source:** Interview Preparation Plan.pdf, pages 610-654. Original numbering, answers, examples and ordering are retained. The supplied edition and its visual links are documented in the companion section below.

**Study companion:** Use the [data and DR guide](../../read.html?path=guides/08-data-dr.md), then compare the focused [Redis/database consistency guide](../../read.html?path=guides/platform/cache-consistency.md&anchor=6-redis-and-database-synchronization-patterns).

## Visual companion

> These images come from the supplied 775-page PDF. Their physical page numbers are separate from the historical 922-page edition cited in the source note above. See the [complete visual index](../../read.html?path=resources/source-materials/visuals/README.md), the [editable supplemental flows](../../read.html?path=resources/diagrams/README.md), and the [Redis/database synchronization guide](../../read.html?path=guides/platform/cache-consistency.md&anchor=6-redis-and-database-synchronization-patterns).

### Multi-region disaster recovery — supplied PDF page 3

![Multi-region disaster recovery, extracted from supplied PDF physical page 3](../../resources/source-materials/visuals/multiregion-disaster-recovery-p03.jpg)

**Review:** Identify write ownership, replication lag, failover authority, split-brain prevention, and tested recovery objectives.

### Highly available database architecture — supplied PDF page 82

![Highly available database architecture, extracted from supplied PDF physical page 82](../../resources/source-materials/visuals/ha-database-p82.jpg)

**Review:** Review zone placement, read/write paths, health detection, failover authority, and replica lag.


## Original PDF page 610

12/15/26, 6:48 PM                                                       Interview Preparation Plan



     Disaster Recovery
       Questions 441–495
     This batch targets Lead/Principal DevOps and SRE interviews, with emphasis on designing
     resilient data platforms, troubleshooting distributed systems, managing stateful workloads
     on Kubernetes and handling production failures.
     A. Database fundamentals and architecture
     441. Explain SQL vs NoSQL databases.
     Scenario: You are designing a payment platform that needs transactional consistency, high
     throughput and flexible application metadata.
     Answer:
     SQL databases                                           NoSQL databases
     Relational data model                                   Document, key-value, wide-column or graph models
     Usually predefined schema                               Often flexible schema
     SQL queries                                             Database-specific query interfaces
     Strong relational constraints                           Different consistency and transaction models
     Examples: PostgreSQL, MySQL                             MongoDB, Redis, Cassandra, DynamoDB
     When to use:
         PostgreSQL/MySQL: Payments, orders, relational transactions.
         MongoDB: Document-oriented application data.
         Redis: Caching, sessions and ephemeral state.
         Cassandra/ScyllaDB: High-volume distributed workloads.
         DynamoDB: Managed key-value/document workloads.
     Principal-level answer: I would choose a database based on access patterns, consistency
     requirements, transaction boundaries, data growth, availability and operational complexity. I
     would not choose NoSQL simply because an application needs to scale.
     442. Explain ACID properties.
     Scenario: A bank transfer moves money from Account A to Account B. The system crashes
     between the two updates.

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 611

12/15/26, 6:48 PM                                                 Interview Preparation Plan



     Answer:
        Atomicity: Both updates happen or neither happens.
        Consistency: Transactions preserve database constraints.
        Isolation: Concurrent transactions behave according to the configured isolation level.
        Durability: Committed changes survive failures according to the database's durability
        guarantees.
     Example SQL
     BEGIN;


     UPDATE accounts
     SET balance = balance - 1000
     WHERE account_id = 'A';


     UPDATE accounts
     SET balance = balance + 1000
     WHERE account_id = 'B';


     COMMIT;


     Senior-level answer: ACID protects transactional correctness. I would additionally use
     appropriate constraints, isolation levels, idempotency and transaction retry handling to
     protect against application-level failures.
     443. Explain database transaction isolation levels.
     Scenario: Two payment requests update the same account simultaneously.
     Common isolation levels:
     Isolation                       Typical behavior
     Read Uncommitted                May allow dirty reads
     Read Committed                  Prevents dirty reads
     Repeatable Read                 Provides stronger consistency for repeated reads
     Serializable                    Strongest standard SQL isolation; behaves as if transactions execute serially
     Actual behavior varies by database implementation.
     Example PostgreSQL
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 612

12/15/26, 6:48 PM                                                Interview Preparation Plan




     BEGIN TRANSACTION ISOLATION LEVEL SERIALIZABLE;


     SELECT balance
     FROM accounts
     WHERE account_id = 'A'
     FOR UPDATE;


     UPDATE accounts
     SET balance = balance - 500
     WHERE account_id = 'A';


     COMMIT;


     Senior-level answer: Stronger isolation can increase contention or transaction retries. I
     would select the weakest isolation level that correctly satisfies the business invariants, and
     ensure the application handles serialization failures.
     444. What is database replication?
     Scenario: Your primary PostgreSQL instance fails, and the application must continue serving
     requests.
     Answer: Replication maintains copies of database data across multiple instances.
     Common types:
         Synchronous replication.
         Asynchronous replication.
         Semi-synchronous replication.
         Physical replication.
         Logical replication.
     Architecture




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 613

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Senior-level answer: Replication improves availability and read scalability, but it does not
     replace backups. I would understand replication lag, consistency guarantees, failover
     behavior and the risk of promoting a stale replica.
     445. Explain synchronous vs asynchronous replication.
     Answer:
     Synchronous                                                         Asynchronous
     Commit waits for required replica acknowledgement                   Primary may commit before replica receives
                                                                         data
     Stronger durability guarantees, depending on                        Lower commit latency
     configuration
     Replica/network latency affects writes                              Potential data loss during primary failure
     Can affect write availability                                       Usually better write availability
     Scenario: A payment database requires strict durability.
     I would evaluate synchronous replication for the required failure domains, while considering
     its effect on transaction latency and availability.
     Senior-level answer: Synchronous replication does not automatically mean zero data loss
     under every failure mode. The exact acknowledgement policy, quorum configuration, storage
     durability and promotion process matter.
     446. What is database failover?
     Scenario: Your primary database node becomes unavailable.
     Failover process:
      1. Detect primary failure.
      2. Determine whether it is a real failure or network partition.
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 614

12/15/26, 6:48 PM                                                Interview Preparation Plan



      3. Select an eligible replica.
      4. Promote the replica.
      5. Redirect application traffic.
      6. Re-establish replication.
      7. Verify data consistency and service health.
     Architecture




     Senior-level answer: I would use automated failover only with reliable quorum or fencing
     mechanisms. Otherwise, a network partition can create split-brain, where two nodes both
     believe they are primary.
     447. What is split-brain in a distributed database?
     Scenario: A network partition isolates the primary from the monitoring system, but the
     primary remains reachable by some applications.
     Answer: Split-brain occurs when multiple nodes independently act as authoritative writers
     for the same logical data.
     Risks:
          Conflicting writes.
          Divergent datasets.
          Data corruption.
          Difficult recovery and reconciliation.
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 615

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Prevention:
         Quorum-based leader election.
         Fencing or STONITH.
         Lease mechanisms with careful timing assumptions.
         Single-writer enforcement.
         Network partition handling.
     Senior-level answer: I would design leadership and write authorization separately from
     simple health checks. A node must lose authority to write before another node is allowed to
     become the writer.
     448. What is database connection pooling?
     Scenario: A Kubernetes deployment scales from 10 to 200 Pods. PostgreSQL suddenly runs
     out of connections.
     Answer: Connection pooling reuses a limited number of database connections across many
     application requests.
     Architecture




     Common tools:
        PgBouncer.
        ProxySQL.
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 616

12/15/26, 6:48 PM                                                Interview Preparation Plan



        RDS Proxy.
        Application-native connection pools.
     Example PgBouncer configuration
     [databases]
     payments = host=postgres port=5432 dbname=payments


     [pgbouncer]
     listen_addr = *
     listen_port = 6432
     pool_mode = transaction
     max_client_conn = 1000
     default_pool_size = 50


     Senior-level answer: I would calculate the connection budget across all services, account
     for replicas and failover capacity, and use pooling to prevent application autoscaling from
     overwhelming the database.
     449. How do you troubleshoot slow SQL queries?
     Scenario: Payment API latency increases because a database query becomes slow.
     Investigation:
     EXPLAIN ANALYZE
     SELECT *
     FROM payments
     WHERE customer_id = 123;


     Check:
        Execution plan.
        Sequential scans.
        Index usage.
        Join strategy.
        Row estimates versus actual rows.
        Lock waits.
        Buffer/cache behavior.
        Disk I/O.
        Query concurrency.

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 617

12/15/26, 6:48 PM                                                Interview Preparation Plan



     PostgreSQL diagnostic queries
     SELECT pid, state, wait_event_type, wait_event, query
     FROM pg_stat_activity
     WHERE state <> 'idle';


     Senior-level answer: I would establish whether the issue is query execution, lock contention,
     resource saturation or connection-pool exhaustion. I would validate index changes using
     actual execution plans and representative workloads.
     450. What is database indexing? Explain B-tree and hash indexes.
     Scenario: A customer lookup query scans millions of rows.
     Answer: An index provides a data structure that helps the database locate rows efficiently.
     B-tree index
     CREATE INDEX idx_customer_email
     ON customers(email);


     Useful for:
         Equality.
         Range searches.
         Sorting.
         Prefix-oriented patterns in supported configurations.
     Hash index
     CREATE INDEX idx_customer_id_hash
     ON customers USING HASH(customer_id);


     Primarily useful for equality comparisons in PostgreSQL.
     Senior-level answer: Indexes improve reads but consume storage and increase write
     overhead. I would build indexes around real query patterns, inspect query plans and
     periodically identify unused or redundant indexes.


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 618

12/15/26, 6:48 PM                                                Interview Preparation Plan



     451. What is database deadlock? How do you troubleshoot it?
     Scenario: Two payment transactions lock records in opposite order.
     Example
     Transaction A:
     BEGIN;
     UPDATE accounts SET balance = balance - 100
     WHERE account_id = 'A';


     UPDATE accounts SET balance = balance + 100
     WHERE account_id = 'B';


     Transaction B performs the same updates in reverse order.
     Answer: A deadlock occurs when transactions wait cyclically for locks held by one another.
     Prevention:
         Acquire locks in consistent order.
         Keep transactions short.
         Avoid unnecessary locks.
         Retry aborted transactions safely.
         Monitor deadlock frequency.
     Senior-level answer: The database typically detects a deadlock and aborts one transaction.
     I would inspect deadlock logs and transaction patterns rather than merely increasing lock
     timeouts.
     452. What is database sharding?
     Scenario: A single database cannot handle the growing storage and query load of a global
     application.
     Answer: Sharding partitions data across multiple database instances.
     Common strategies:
         Range-based sharding.
         Hash-based sharding.
         Directory-based sharding.
         Tenant-based sharding.
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 619

12/15/26, 6:48 PM                                                    Interview Preparation Plan




     Architecture




     Senior-level answer: Sharding improves horizontal scalability but complicates transactions,
     joins, rebalancing and operations. I would choose a stable shard key with a balanced
     distribution and avoid keys that create hotspots.
     453. What is database partitioning? How is it different from sharding?
     Answer:
     Partitioning                                                Sharding
     Divides data into partitions                                Distributes data across separate database nodes
     May exist within one database instance                      Usually involves multiple instances
     Helps query pruning and maintenance                         Enables horizontal capacity and distribution
     Can be transparent to applications                          Often requires routing and coordination
     PostgreSQL example
     CREATE TABLE orders (
             order_id BIGINT,
             created_at DATE,
             customer_id BIGINT
     )


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 620

12/15/26, 6:48 PM                                                Interview Preparation Plan



     PARTITION BY RANGE (created_at);


     CREATE TABLE orders_2026_12
     PARTITION OF orders
     FOR VALUES FROM ('[REDACTED PHONE]')
     TO ('[REDACTED PHONE]');


     Senior-level answer: Partitioning is often a good first step for large tables, particularly time-
     series or historical data. Sharding is a more significant distributed architecture decision.
     454. What is database backup strategy? Explain full, incremental and
     differential backups.
     Scenario: A production database must recover from accidental deletion and infrastructure
     failure.
     Answer:
          Full backup: Captures a complete backup.
          Incremental backup: Captures changes since the previous backup.
          Differential backup: Captures changes since the last full backup.
          Transaction log/WAL backup: Enables point-in-time recovery when configured correctly.
     Architecture




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 621

12/15/26, 6:48 PM                                                Interview Preparation Plan



     Senior-level answer: I would combine backups with transaction-log retention, cross-
     account or cross-region copies, encryption and regularly tested restores. A successful
     backup job does not prove that recovery will work.
     455. Explain RPO and RTO.
     Scenario: A business requires a database recovery strategy after a regional outage.
     Answer:
        RPO: Recovery Point Objective — maximum acceptable data loss measured in time.
        RTO: Recovery Time Objective — maximum acceptable time to restore service.
     Example
     RPO = 5 minutes
     RTO = 30 minutes


     The recovery design must be capable of restoring service within 30 minutes while losing no
     more than approximately five minutes of data.
     Senior-level answer: RPO and RTO are business requirements, not simply infrastructure
     settings. I would validate them through actual disaster-recovery exercises, including DNS
     changes, data recovery, application validation and dependency recovery.
     456. How do you implement PostgreSQL point-in-time recovery?
     Scenario: A developer accidentally deletes important production records at 10:15 AM. The
     team wants to restore the database to 10:14 AM.
     Answer: Point-in-time recovery uses a base backup and a sequence of archived WAL files to
     restore the database to a selected time.
     Typical configuration concepts
     archive_mode = on
     archive_command = '...'
     wal_level = replica


     Recovery target concept


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 622

12/15/26, 6:48 PM                                                Interview Preparation Plan




     recovery_target_time = '[REDACTED PHONE]:14:00+00'
     recovery_target_action = 'promote'


     Senior-level answer: I would restore into a separate instance, validate the recovered state
     and then perform a controlled cutover. I would not immediately overwrite the original
     production database because the original may contain data required for reconciliation.
     457. How do you design a highly available PostgreSQL architecture?
     Scenario: A critical application requires database failover across availability zones.
     Architecture




     Design elements:
         Primary and standby nodes.
         Synchronous or asynchronous replication according to RPO.
         Automated leader election.
         Fencing.
         Connection pooling.
         Backup and WAL archiving.
         Monitoring of replication lag.
         Tested failover and recovery.


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 623

12/15/26, 6:48 PM                                                Interview Preparation Plan



     Senior-level answer: I would use a managed database service when it meets requirements,
     or a carefully operated HA solution such as Patroni for self-managed PostgreSQL. I would
     separately design backups, because replication can replicate accidental deletes and logical
     corruption.
     458. How do you manage stateful applications in Kubernetes?
     Scenario: You need to run PostgreSQL or MongoDB on Kubernetes.
     Answer: Stateful applications require stable identities, persistent storage, careful scheduling
     and controlled lifecycle management.
     Key Kubernetes resources:
         StatefulSet.
         Headless Service.
         PersistentVolumeClaim.
         StorageClass.
         PersistentVolume.
         PodDisruptionBudget.
         Secrets and configuration.
         Backup operator or external backup service.
     Example StatefulSet
     apiVersion: apps/v1
     kind: StatefulSet
     metadata:
         name: postgres
         namespace: database
     spec:
         serviceName: postgres
         replicas: 1
         selector:
             matchLabels:
                    app: postgres
         template:
             metadata:
                    labels:
                     app: postgres
             spec:
                    containers:
                     - name: postgres



https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 624

12/15/26, 6:48 PM                                                Interview Preparation Plan



                        image: postgres:16
                        ports:
                            - containerPort: 5432
                        volumeMounts:
                            - name: data
                                mountPath: /var/lib/postgresql/data
         volumeClaimTemplates:
             - metadata:
                     name: data
                    spec:
                     accessModes: ["ReadWriteOnce"]
                     storageClassName: gp3
                     resources:
                        requests:
                            storage: 100Gi


     Senior-level answer: Kubernetes manages scheduling and lifecycle, but it does not
     automatically make a database highly available. I would use an operator or managed
     database service for production, with tested backup, failover and recovery procedures.

     B. Redis, caching and distributed data systems
     459. What is Redis? Explain its architecture and use cases.
     Scenario: Your application repeatedly queries PostgreSQL for user sessions and frequently
     accessed product information.
     Answer: Redis is an in-memory data store supporting key-value operations and several data
     structures.
     Common use cases:
         Caching.
         Session storage.
         Rate limiting.
         Distributed locks.
         Pub/Sub.
         Queues and streams.
         Leaderboards.
     Architecture

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 625

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Commands
     redis-cli PING
     redis-cli INFO memory
     redis-cli INFO replication
     redis-cli DBSIZE


     Senior-level answer: Redis is excellent for low-latency access, but I would not automatically
     treat it as a durable system of record. I would select persistence, replication and eviction
     policies based on the data's business importance.
     460. What is Redis persistence? Explain RDB vs AOF.
     Answer:
     RDB                                                                  AOF
     Point-in-time snapshots                                              Records write operations
     Compact backup files                                                 Usually larger persistence files
     Faster restart in many cases                                         Can provide lower potential data loss
     Snapshot interval determines data loss window                        Depends on fsync policy
     Example configuration

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 626

12/15/26, 6:48 PM                                                Interview Preparation Plan




     save 900 1
     save 300 10
     save 60 10000


     appendonly yes
     appendfsync everysec


     Commands
     redis-cli CONFIG GET save
     redis-cli CONFIG GET appendonly
     redis-cli INFO persistence


     Senior-level answer: I would choose RDB for efficient snapshots and AOF when a more
     granular recovery point is required. Some deployments use both. Persistence settings must
     be validated against latency, disk capacity and recovery objectives.
     461. Explain Redis replication and Sentinel.
     Scenario: A Redis primary instance fails and your application must continue accessing
     cached data.
     Answer:
         Replication maintains copies of Redis data on replicas.
         Sentinel monitors Redis instances, detects failures and coordinates failover.
         Sentinel-enabled clients discover the current primary.
     Architecture




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 627

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Commands
     redis-cli INFO replication
     redis-cli SENTINEL masters
     redis-cli SENTINEL get-master-addr-by-name mymaster


     Senior-level answer: Redis replication is generally asynchronous, so failover can lose
     recently acknowledged writes. Sentinel improves availability but does not provide a
     consensus-backed guarantee of zero data loss.
     462. What is Redis Cluster? How does it differ from Sentinel?
     Answer:
     Redis Sentinel                                                      Redis Cluster
     High availability for a primary-replica deployment                  Sharding and high availability
     No automatic data sharding                                          Distributes keys across hash slots
     One primary serves the dataset                                      Multiple primaries serve different slots
     Clients discover primary                                            Clients must support cluster redirection
     Architecture




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 628

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Commands
     redis-cli -c cluster nodes
     redis-cli -c cluster info
     redis-cli -c cluster slots


     Senior-level answer: I would use Sentinel for primary-replica HA without sharding, and Redis
     Cluster when the dataset or throughput requires horizontal distribution. I would account for
     multi-key operation restrictions and hash-slot placement.
     463. What is cache-aside architecture?
     Scenario: A product catalogue API receives millions of reads, and database latency is
     increasing.
     Answer: Cache-aside means the application checks the cache first and reads from the
     database on a cache miss.
     Flow




     Example

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 629

12/15/26, 6:48 PM                                                Interview Preparation Plan




     def get_product(product_id):
             key = f"product:{product_id}"


             value = redis.get(key)
             if value is not None:
                    return value


             value = database.get_product(product_id)


             if value is not None:
                    redis.setex(key, 300, serialize(value))


             return value


     Senior-level answer: Cache-aside is simple and effective, but I would explicitly handle
     invalidation, TTL, concurrent cache misses and stale data. The database remains the source
     of truth.
     464. What is cache stampede? How do you prevent it?
     Scenario: A popular product's cache entry expires, causing thousands of concurrent
     requests to hit PostgreSQL.
     Answer: A cache stampede occurs when many requests simultaneously miss an expired or
     unavailable cache entry and overload the backing system.
     Mitigations:
         Distributed locking or request coalescing.
         TTL jitter.
         Background refresh.
         Stale-while-revalidate.
         Prewarming hot keys.
         Rate limiting.
     TTL jitter example
     import random


     ttl = 300 + random.randint(0, 60)
     redis.setex("product:123", ttl, value)




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 630

12/15/26, 6:48 PM                                                    Interview Preparation Plan



     Senior-level answer: I would use request coalescing for hot keys, TTL jitter to avoid
     synchronized expiry and stale responses when business rules permit. A lock should have
     bounded duration and safe ownership checks.
     465. Explain cache eviction policies in Redis.
     Answer: When Redis reaches its configured memory limit, its eviction policy determines
     what happens to keys.
     Policy                                  Behavior
      noeviction                             Rejects writes that need additional memory
      allkeys-lru                            Evicts least recently used keys across all keys
      allkeys-lfu                            Evicts least frequently used keys
      volatile-lru                           Evicts least recently used keys with TTL
      volatile-ttl                           Evicts keys with the shortest TTL
     Commands
     redis-cli CONFIG GET maxmemory
     redis-cli CONFIG GET maxmemory-policy
     redis-cli INFO memory


     Senior-level answer: I would choose the policy based on access patterns and whether non-
     expiring keys must be protected. I would monitor memory fragmentation, eviction counts and
     rejected writes.
     466. How do you implement distributed locking using Redis?
     Scenario: Multiple workers must ensure that only one process generates a monthly report at
     a time.
     Basic lock acquisition
     SET report:lock worker-123 NX PX 30000


             NX : Set only if the key does not exist.
             PX : Set an expiration in milliseconds.



https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 631

12/15/26, 6:48 PM                                                Interview Preparation Plan



     Safe release: The lock owner must verify its ownership before deleting the key. Never blindly
     delete a shared lock key.
     Python-style example
     token = generate_unique_token()


     acquired = redis.set(
             "report:lock",
             token,
             nx=True,
             px=30000
     )


     if acquired:
             try:
                    generate_report()
             finally:
                    release_lock_if_owner_matches(token)


     Senior-level answer: Redis-based locks require careful handling of expiry, pauses, network
     partitions and stale lock holders. For operations where duplicate execution would be harmful,
     I would also use fencing tokens or database-enforced idempotency. A simple Redis lock
     alone does not guarantee correctness under every failure mode.
     467. What is Redis Pub/Sub vs Redis Streams?
     Answer:
     Pub/Sub                                                            Streams
     Real-time message delivery                                         Persistent append-only log
     No message history for disconnected subscribers                    Messages can be read later
     No consumer-group acknowledgement                                  Consumer groups and acknowledgements
     Suitable for transient notifications                               Suitable for durable work distribution
     Streams example
     redis-cli XADD orders * order_id 123 status CREATED


     redis-cli XGROUP CREATE orders order-workers 0 MKSTREAM


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 632

12/15/26, 6:48 PM                                                Interview Preparation Plan




     redis-cli XREADGROUP GROUP order-workers worker-1 \
         COUNT 10 STREAMS orders >


     Senior-level answer: I would use Pub/Sub for transient notifications and Streams for
     workloads requiring replay, consumer groups and pending-message management. For large-
     scale event streaming, Kafka may be a better fit.

     C. Kafka and event-driven architecture
     468. Explain Kafka architecture.
     Scenario: An e-commerce platform needs to process millions of orders, payments and
     inventory events asynchronously.
     Answer: Apache Kafka is a distributed event-streaming platform.
     Core components:
         Producer: Publishes records.
         Topic: Logical event stream.
         Partition: Unit of parallelism and ordering.
         Broker: Stores topic partitions.
         Consumer: Reads records.
         Consumer group: Coordinates parallel consumption.
         Replication: Maintains copies of partitions.
     Architecture




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 633

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Senior-level answer: Kafka decouples producers from consumers and supports replayable
     event processing. I would design partitioning, replication, retention and consumer capacity
     based on throughput, ordering and recovery requirements.
     469. What is a Kafka topic and partition?
     Scenario: Your orders topic receives 100,000 events per second.
     Answer:
        Topic: A logical category of messages.
        Partition: An ordered log of records within a topic.
        Offset: Position of a record within a partition.
     Example
     orders
         partition-0: offset 0, 1, 2, 3
         partition-1: offset 0, 1, 2, 3
         partition-2: offset 0, 1, 2, 3


     Senior-level answer: Kafka ordering is guaranteed within a partition, not across an entire
     topic. I would choose a partition key that preserves required entity ordering while distributing
     traffic evenly.     470. How does Kafka replication work?
     Scenario: One Kafka broker becomes unavailable.
     Answer: Kafka replicates partitions across multiple brokers.
     Important concepts:
         Leader replica.
         Follower replicas.
         In-sync replicas (ISR).
         Replication factor.
         Acknowledgement policy.
         Leader election.
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 634

12/15/26, 6:48 PM                                                Interview Preparation Plan



     Example topic creation
     kafka-topics.sh \
         --bootstrap-server kafka:9092 \
         --create \
         --topic orders \
         --partitions 12 \
         --replication-factor 3


     Inspect topic
     kafka-topics.sh \
         --bootstrap-server kafka:9092 \
         --describe \
         --topic orders


     Senior-level answer: I would use replication factor three across independent brokers and
     availability zones where supported. I would monitor under-replicated partitions, offline
     partitions and ISR shrinkage.
     471. Explain Kafka producer acknowledgement levels.
     Answer:
     Setting                     Meaning
      acks=0                     Producer does not wait for broker acknowledgement
      acks=1                     Waits for leader acknowledgement
      acks=all                   Waits for required in-sync replica acknowledgements
     Example production-oriented producer settings
     acks=all
     enable.idempotence=true
     retries=[REDACTED PHONE]
     max.in.flight.requests.per.connection=5




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 635

12/15/26, 6:48 PM                                                Interview Preparation Plan



     Senior-level answer: I would use acks=all with appropriate min.insync.replicas and
     idempotent producers for important events. These settings reduce duplicate and data-loss
     risks but must be understood alongside broker failure and ISR behavior.
     472. What is a Kafka consumer group?
     Scenario: Multiple workers process orders concurrently.
     Answer: A consumer group allows multiple consumers to share the processing of topic
     partitions.
     Example




     Important rule: Within one consumer group, a partition is assigned to at most one active
     consumer at a time.
     Senior-level answer: Parallelism within a group is bounded by the number of partitions.
     Adding more consumers than partitions will not increase active partition-processing
     parallelism.
     473. What is consumer lag? How do you troubleshoot it?
     Scenario: Kafka producers publish 50,000 events per second, but consumers process only
     30,000.


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 636

12/15/26, 6:48 PM                                                Interview Preparation Plan



     Answer: Consumer lag measures the gap between the latest available offsets and the
     consumer's committed offsets.
     Check consumer groups
     kafka-consumer-groups.sh \
         --bootstrap-server kafka:9092 \
         --describe \
         --group payments-consumer


     Investigate:
          Consumer throughput.
          Processing latency.
          Database dependency latency.
          Partition count and assignment.
          Rebalance frequency.
          Failed messages and retries.
          Consumer CPU and memory.
          Producer traffic spikes.
     Senior-level answer: I would distinguish growing lag from temporary lag and determine
     whether the bottleneck is processing, partition parallelism or a downstream dependency.
     Increasing consumer count is ineffective if all partitions are already assigned.
     474. What is Kafka consumer offset management?
     Answer: Offsets track the consumer's progress through each partition.
     Two common strategies:
         Automatic offset commits.
         Manual offset commits.
     Example configuration
     enable.auto.commit=false


     Processing sequence
     1. Read event.
     2. Process event.


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 637

12/15/26, 6:48 PM                                                Interview Preparation Plan



     3. Persist result.
     4. Commit offset.


     Senior-level answer: I would generally commit after successful processing when using at-
     least-once delivery. If the consumer crashes after writing the result but before committing,
     the event may be processed again, so the operation must be idempotent.
     475. Explain Kafka delivery semantics: at-most-once, at-least-once and
     exactly-once.
     Answer:
     Semantics Behavior
     At-most-      Messages may be lost, but are not intentionally retried
     once
     At-least-once Messages may be processed more than once
     Exactly-once Designed to avoid duplicate effects within supported transactional processing
                   boundaries
     Example:
         At-most-once: Commit offset before processing.
         At-least-once: Process first, then commit.
         Exactly-once: Kafka transactions can atomically coordinate Kafka output records and
         consumed offsets.
     Senior-level answer: I would not claim end-to-end exactly-once merely because Kafka
     transactions are enabled. External database writes require an appropriate integration
     pattern, such as an idempotent consumer or transactional outbox/inbox.
     476. What is the Kafka transactional outbox pattern?
     Scenario: An order is saved in PostgreSQL, but publishing its Kafka event fails. Downstream
     services never receive the order.
     Answer: The transactional outbox pattern writes business data and an event record in the
     same database transaction. A separate publisher delivers the event to Kafka.
     Architecture


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 638

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Example
     BEGIN;


     INSERT INTO orders(order_id, status)
     VALUES ('123', 'CREATED');


     INSERT INTO outbox(event_id, event_type, payload)
     VALUES ('evt-123', 'ORDER_CREATED', '{"order_id":"123"}');


     COMMIT;


     Senior-level answer: The outbox solves the dual-write problem. The publisher can retry
     safely, while consumers must still handle duplicate delivery through idempotency.
     477. What is Kafka retention? Explain retention by time and size.
     Answer: Kafka retains records according to configured policies rather than deleting them
     immediately after consumption.
     Example
     kafka-configs.sh \
         --bootstrap-server kafka:9092 \
         --entity-type topics \
         --entity-name orders \




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 639

12/15/26, 6:48 PM                                                Interview Preparation Plan



         --alter \
         --add-config retention.ms=604800000


     This example configures seven days of time-based retention.
     Other concepts:
             retention.bytes
         Segment size.
         Segment rolling.
         Log compaction.
     Senior-level answer: I would select retention based on replay requirements, storage cost,
     regulatory obligations and consumer recovery time. Kafka retention is independent of
     whether every consumer has read the records.
     478. What is Kafka log compaction?
     Scenario: You maintain a stream of customer profile updates and need the latest known
     value per customer.
     Answer: Log compaction retains the latest record for each key, eventually removing
     superseded values according to compaction rules.
     Example
     customer-1 -> name=John
     customer-1 -> name=John Smith
     customer-1 -> name=John Smith, city=Chennai


     After compaction, the latest value for customer-1 is retained.
     Senior-level answer: Compaction is useful for change streams, state reconstruction and
     key-based snapshots. It is not the same as ordinary time-based retention, and tombstone
     records require appropriate retention handling.
     479. What is Kafka rebalancing? Why does it happen?
     Scenario: A consumer group experiences processing pauses whenever a new consumer
     joins.
     Answer: Rebalancing redistributes partition ownership among consumers.

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 640

12/15/26, 6:48 PM                                                Interview Preparation Plan



     Common triggers:
        Consumer joins.
        Consumer leaves.
        Consumer failure.
        Subscription changes.
        Partition count changes.
     Commands
     kafka-consumer-groups.sh \
         --bootstrap-server kafka:9092 \
         --describe \
         --group orders


     Senior-level answer: I would use an appropriate partition assignment strategy and
     cooperative rebalancing where supported, configure session and heartbeat settings
     carefully, and avoid long blocking operations inside consumer polling loops.
     480. How do you design a Kafka cluster for high availability?
     Scenario: A business-critical event platform must survive broker and availability-zone
     failures.
     Architecture




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 641

12/15/26, 6:48 PM                                                Interview Preparation Plan



     Design:
         Brokers across failure domains.
         Replication factor of three where appropriate.
          min.insync.replicas configured to match durability needs.
         Idempotent producers.
         Capacity planning for broker loss.
         Monitoring of ISR, disk, network and request latency.
         Tested upgrades and recovery.
     Senior-level answer: I would test whether the cluster can sustain normal workload with one
     broker unavailable. I would also evaluate partition distribution, replication traffic, disk
     capacity and controller quorum rather than assuming three brokers automatically guarantee
     HA.
     481. How do you troubleshoot Kafka broker disk saturation?
     Scenario: Kafka brokers run out of disk, and producers begin failing.
     Commands
     df -h
     du -sh /var/lib/kafka/*
     iostat -xz 5


     Inspect topics and partitions:
     kafka-topics.sh \
         --bootstrap-server kafka:9092 \
         --describe


     Investigation:
         Retention settings.
         Topic growth.
         Log compaction.
         Partition skew.
         Replica placement.
         Under-replicated partitions.
         Unexpected producer traffic.

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 642

12/15/26, 6:48 PM                                                Interview Preparation Plan



     Senior-level answer: I would identify which topics and partitions are consuming storage,
     confirm retention and compaction behavior, then safely expand capacity or adjust policies. I
     would not manually delete active Kafka partition directories.

     D. Distributed systems, consistency and reliability
     482. Explain the CAP theorem.
     Scenario: A distributed database has three nodes across different regions. A network
     partition prevents two nodes from communicating.
     Answer: CAP describes trade-offs between:
          Consistency (C): Reads see the latest successful write according to the system's
          consistency model.
          Availability (A): Every request to a non-failing node receives a response.
          Partition tolerance (P): The system continues operating despite network partitions.
     When a network partition occurs, a distributed system must make trade-offs between
     consistency and availability.
     Architecture




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 643

12/15/26, 6:48 PM                                                   Interview Preparation Plan



     Senior-level answer: CAP does not mean a system can only ever have two properties. It
     describes behavior during network partitions. I would choose consistency and availability
     behavior based on business requirements, especially whether conflicting writes are
     acceptable.
     483. What is eventual consistency?
     Scenario: A user updates a profile in one region, but another region temporarily returns the
     old profile.
     Answer: Eventual consistency means replicas may temporarily disagree, but converge if
     updates stop and synchronization succeeds.
     Example
     T0: User updates profile in Region A.
     T1: Region A stores the new value.
     T2: Region B still has the old value.
     T3: Replication sends the update.
     T4: Both regions contain the new value.


     Where useful:
         Product catalogue replication.
         Social media feeds.
         Distributed caches.
         Analytics pipelines.
     Senior-level answer: I would use eventual consistency where temporary staleness is
     acceptable. For payments, inventory reservations or financial balances, I would define
     stronger correctness controls and avoid assuming eventual convergence is sufficient.
     484. What is quorum-based replication?
     Scenario: A distributed database stores three replicas and must decide whether a write or
     read has sufficient replica participation.
     Answer: A quorum is a minimum number of replicas required to participate in an operation.
     For a simple replicated system with N replicas:
                                                                 R+W >N


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 644

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Where:
         R: Read quorum.
         W : Write quorum.
         N : Total replicas.

     For example, with three replicas:
     N = 3
     R = 2
     W = 2


     R + W = 4 > 3


     This creates an overlap between read and write quorums under the model's assumptions.
     Senior-level answer: Quorum intersection helps with consistency but is not by itself a
     complete consistency guarantee. Versioning, conflict resolution, leader behavior, failure
     handling and the database's actual replication protocol also matter.
     485. Explain leader election in distributed systems.
     Scenario: A distributed scheduler has five nodes, and only one should assign jobs.
     Answer: Leader election selects one node to coordinate an operation or act as the
     authoritative leader.
     Common approaches:
         Raft consensus.
         Paxos.
         ZooKeeper-based coordination.
         etcd leases and elections.
     Architecture




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 645

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Senior-level answer: I would use a proven consensus implementation instead of
     implementing leader election from scratch. I would also use leases, fencing or equivalent
     safeguards to prevent an old leader from continuing to perform authoritative writes.
     486. What is the Raft consensus algorithm?
     Scenario: A distributed configuration service must maintain a consistent sequence of
     updates across multiple nodes.
     Answer: Raft is a consensus algorithm that manages replicated logs using leader election
     and log replication.
     Key concepts:
         Leader.
         Follower.
         Candidate.
         Term.
         Log replication.
         Majority quorum.
         Commit index.
     Simplified flow




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 646

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Senior-level answer: Raft ensures nodes agree on committed log entries under its fault
     assumptions. It is useful for systems such as etcd and Consul. I would understand quorum
     requirements before changing cluster membership.
     487. What is idempotency in distributed systems?
     Scenario: A payment request times out. The client retries, but the original payment may
     already have succeeded.
     Answer: An idempotent operation can be repeated without causing additional unintended
     effects.
     Example API
     POST /payments
     Idempotency-Key: payment-123
     Content-Type: application/json


     Implementation concept
     1. Receive idempotency key.
     2. Check whether the key already exists.
     3. If completed, return stored result.
     4. Otherwise process transaction.
     5. Store result atomically with transaction state.


     Senior-level answer: I would enforce idempotency at the business transaction boundary,
     with a unique constraint or equivalent atomic mechanism. A cache-only idempotency key
     may be insufficient if it can expire or be lost independently of the payment record.
     488. What is the difference between at-least-once and at-most-once
     processing in distributed systems?
     Answer:
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 647

12/15/26, 6:48 PM                                                Interview Preparation Plan



        At-most-once: An event is processed zero or one times. Loss is possible.
        At-least-once: An event is retried until acknowledged, so duplicates are possible.
     Example
     Producer -> Queue -> Consumer


     Consumer processes event.
     Consumer crashes before acknowledgement.
     Queue redelivers event.


     Senior-level answer: I would generally favor at-least-once delivery for important business
     events, combined with idempotent consumers and durable processing state. Exactly-once
     effects require coordination with the destination system.
     489. What is the Saga pattern?
     Scenario: An order workflow involves payment, inventory reservation and shipping. There is
     no single database transaction across all services.
     Answer: Saga coordinates a sequence of local transactions, with compensating actions
     when a later step fails.
     Architecture




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 648

12/15/26, 6:48 PM                                                Interview Preparation Plan



     Example
     T1: Create order
     T2: Reserve inventory
     T3: Charge payment
     T4: Schedule shipping


     If T3 fails:
     C1: Release inventory
     C2: Cancel order


     Senior-level answer: I would use Saga when a business workflow crosses service
     boundaries. Compensating actions must be explicitly designed because they are not always
     perfect inverses of the original operations.
     490. What is the difference between orchestration and choreography in Saga?
     Answer:
     Orchestration                                               Choreography
     Central coordinator controls workflow                       Services react to events
     Explicit workflow visibility                                More decentralized
     Easier to understand complex sequences                      Can reduce central coordination
     Coordinator becomes an important dependency                 Event dependencies can become difficult to trace
     Example orchestration
     Order service
             |
     Saga orchestrator
             |
     Inventory -> Payment -> Shipping


     Example choreography
     OrderCreated
             -> InventoryReserved
             -> PaymentCompleted
             -> ShippingScheduled


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 649

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Senior-level answer: I would prefer orchestration for complex workflows with branching,
     timeouts and compensations. Choreography is useful for simpler event-driven interactions,
     but requires strong observability and event-contract governance.
     491. Explain the circuit breaker pattern.
     Scenario: A payment service depends on an unstable third-party bank API. Repeated failures
     consume all application threads.
     Answer: A circuit breaker prevents continuous calls to an unhealthy dependency.
     States:
         Closed: Requests flow normally.
         Open: Calls are rejected or short-circuited.
         Half-open: A limited number of test requests are allowed.
     Architecture




     Senior-level answer: I would combine circuit breakers with timeouts, bounded retries,
     bulkheads and fallback behavior. The fallback must preserve business correctness; a
     payment service must never report a successful payment merely because its dependency is
     unavailable.


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 650

12/15/26, 6:48 PM                                                Interview Preparation Plan



     492. Explain bulkhead isolation and retry with exponential backoff.
     Scenario: One slow downstream service consumes all available worker threads in your API.
     Answer:
     Bulkheads isolate resources so one failing dependency does not exhaust the entire
     application.
     Exponential backoff increases retry intervals after failures.
     Example
     import random
     import time


     for attempt in range(5):
             try:
                    call_dependency()
                    break
             except TemporaryError:
                    delay = min(30, 2 ** attempt)
                    time.sleep(delay + random.random())


     Important safeguards:
          Maximum attempts.
          Overall request deadline.
          Jitter.
          Retry only transient failures.
          Avoid retrying non-idempotent operations without safeguards.
          Concurrency limits.
     Senior-level answer: Retries can amplify an outage if every client retries simultaneously. I
     would use jitter, deadlines, concurrency limits and retry budgets, and avoid retries at multiple
     layers unless their combined behavior is understood.
     493. What is backpressure in distributed systems?
     Scenario: Kafka consumers cannot keep up with incoming events, and the downstream
     database is becoming overloaded.


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 651

12/15/26, 6:48 PM                                                Interview Preparation Plan



     Answer: Backpressure is a mechanism that prevents a faster producer from overwhelming a
     slower consumer.
     Possible approaches:
         Bounded queues.
         Rate limiting.
         Admission control.
         Consumer pause/resume.
         Load shedding.
         Autoscaling within downstream capacity.
         Buffer limits.
     Architecture




     Senior-level answer: I would make backpressure explicit throughout the pipeline. Unlimited
     buffering merely converts a throughput problem into a memory or disk failure.
     494. How do you design disaster recovery across AWS and GCP?
     Scenario: Your primary application runs in AWS, but the business requires recovery in GCP if
     the AWS region becomes unavailable.
     Architecture


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 652

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Design considerations:
       1. Define business-approved RPO and RTO.
       2. Replicate or back up data across cloud boundaries.
       3. Maintain infrastructure definitions in Terraform.
       4. Replicate container images and required artifacts.
       5. Prepare GCP networking, IAM and secrets.
       6. Validate DNS and traffic failover.
       7. Test application dependencies.
       8. Conduct regular disaster-recovery exercises.
       9. Monitor replication lag and recovery readiness.
      10. Document controlled failback to AWS.
     Senior-level answer: I would choose between backup-and-restore, pilot-light, warm-
     standby and active-active architectures based on business RTO, RPO and cost. Cross-cloud
     failover is not complete until data, identity, networking, secrets, dependencies and
     operational access are all recoverable.
     495. Design an enterprise data platform for 1,000+ microservices.
     Scenario: A global enterprise operates thousands of Kubernetes workloads across AWS and
     GCP. Services use PostgreSQL, Redis and Kafka. You must provide high availability, data
     protection, event streaming and disaster recovery.
     Architecture


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 653

12/15/26, 6:48 PM                                                    Interview Preparation Plan




     Platform design
     Layer                                     Recommended design
     Relational data                           Managed PostgreSQL with HA and PITR
     Cache                                     Redis replication or cluster based on workload
     Event streaming                           Kafka with replication and durable retention
     Database connectivity                     Connection pooling and bounded connections
     Data access                               Service-specific credentials and least privilege
     Event reliability                         Transactional outbox and idempotent consumers
     Backup                                    Encrypted backups and transaction-log archival
     Recovery                                  Cross-region and cross-cloud recovery plans
     Monitoring                                Replication lag, connections, disk, latency and consumer lag
     Governance                                Data classification, retention and access auditing
     Principal-level answer:
     I would establish a database platform with standardized operational patterns rather than let
     every team independently deploy and operate stateful systems.
     My key design decisions would be:

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 654

12/15/26, 6:48 PM                                                Interview Preparation Plan



      1. Managed versus self-managed: Prefer managed databases where they satisfy
         availability, compliance and performance requirements. Use Kubernetes operators only
         where self-management provides a meaningful benefit.
      2. Isolation: Separate workloads by criticality, ownership and resource requirements.
      3. Connection management: Set database connection budgets based on maximum
         application replicas and failover capacity.
      4. Event reliability: Use durable event contracts, transactional outbox, idempotent
         consumers and dead-letter handling.
      5. Data protection: Combine replication with independent backups and regularly tested
         point-in-time recovery.
      6. Failure handling: Design for network partitions, stale replicas, broker failures and
         dependency outages.
      7. Disaster recovery: Define measurable RPO/RTO for each business service, not one
         generic target for the entire platform.
      8. Operational automation: Automate provisioning, patching, backup verification, capacity
         alerts and recovery procedures.
      9. Security: Enforce encryption, secret rotation, least privilege, audit logging and data-
         retention controls.
     10. Testing: Run database failover, Kafka broker-loss, Redis failover and regional recovery
         exercises.
     The central principle is that database HA, event durability and disaster recovery are different
     capabilities. A reliable enterprise platform needs all three.

       Batch 9 complete — Questions 441–495
     Progress: 495 / 500+ questions.
     Batch 9 covered:
         PostgreSQL, MySQL and NoSQL fundamentals.
         ACID, isolation, replication, failover and split-brain.
         Database indexing, sharding and partitioning.
         Backup, PITR, RPO and RTO.
         Redis persistence, Sentinel, Cluster and caching.
         Kafka architecture, replication, consumer groups and delivery guarantees.
         Transactional outbox and event-driven architecture.
         CAP theorem, quorum, Raft and leader election.
         Saga, circuit breakers, retries and backpressure.

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

