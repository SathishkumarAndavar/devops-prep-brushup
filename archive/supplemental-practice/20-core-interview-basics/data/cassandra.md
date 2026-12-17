# Cassandra: core interview question

## Q330. Why is partition-key design central to Cassandra?

**Answer**

The partition key determines data placement and which nodes serve a query. A poor key can create oversized partitions, uneven load, or queries that require expensive scans. Model tables around required query patterns, distribute writes, bound partition growth, and choose replication and consistency levels based on the availability and consistency trade-off.

**Reference:** [Apache Cassandra data modeling](https://cassandra.apache.org/doc/latest/cassandra/developing/data-modeling/data-modeling_rdbms.html).
