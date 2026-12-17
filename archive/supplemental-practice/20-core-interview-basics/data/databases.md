# Databases: core interview question

## Q329. How do OLTP and OLAP workloads differ?

**Answer**

OLTP workloads handle many short, concurrent transactions with selective reads and writes, often requiring strong transactional guarantees. OLAP workloads scan and aggregate larger datasets for analysis. Separate them when analytical load harms application latency, and define ingestion freshness, schema ownership, access control, and recovery between systems. A product can support both patterns, but the workload and SLO still matter.

**Reference:** [PostgreSQL: introduction to SQL](https://www.postgresql.org/docs/current/tutorial-sql.html).
