# Kafka and messaging: core interview question

## Q332. Why should a message consumer be idempotent?

**Answer**

Many brokers can redeliver after a timeout, retry, consumer restart, or lost acknowledgement. An idempotent consumer makes repeated processing of the same event produce the same intended state, commonly by recording an event identifier or using an atomic deduplication/update strategy. Commit or acknowledge only after durable processing, and monitor retry and dead-letter queues.

**Reference:** [Apache Kafka design documentation](https://kafka.apache.org/documentation/#design).
