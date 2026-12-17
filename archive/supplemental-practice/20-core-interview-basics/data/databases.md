# Databases: core interview question

## Q329. How do OLTP and OLAP workloads differ?

**Answer**

OLTP workloads handle many short, concurrent transactions with selective reads and writes, often requiring strong transactional guarantees. OLAP workloads scan and aggregate larger datasets for analysis. Separate them when analytical load harms application latency, and define ingestion freshness, schema ownership, access control, and recovery between systems. A product can support both patterns, but the workload and SLO still matter.

**Reference:** [PostgreSQL: introduction to SQL](https://www.postgresql.org/docs/current/tutorial-sql.html).

## Q386. Which SQL query patterns should you be comfortable writing in an interview?

**Answer**

Be ready to filter and sort rows, join related tables, aggregate with `GROUP BY`/`HAVING`, and use window functions for per-group ranking. For example, with `customers` and `orders` tables:

```sql
-- Filter, sort, and limit (use the database driver's parameter syntax)
SELECT order_id, status, created_at
FROM orders
WHERE status = $1
ORDER BY created_at DESC
LIMIT 20;

-- Join and aggregate
SELECT c.customer_id, c.name, COUNT(o.order_id) AS order_count
FROM customers AS c
LEFT JOIN orders AS o ON o.customer_id = c.customer_id
GROUP BY c.customer_id, c.name
HAVING COUNT(o.order_id) >= 3
ORDER BY order_count DESC;

-- Select the latest order for each customer
WITH ranked_orders AS (
  SELECT order_id, customer_id, created_at,
         ROW_NUMBER() OVER (
           PARTITION BY customer_id ORDER BY created_at DESC
         ) AS row_num
  FROM orders
)
SELECT order_id, customer_id, created_at
FROM ranked_orders
WHERE row_num = 1;
```

Parameter placeholders differ across drivers and databases. Bind values rather than concatenating untrusted input into SQL, index based on measured query plans, and use `EXPLAIN`/`EXPLAIN ANALYZE` carefully because the latter executes the query.

**Reference:** [PostgreSQL SQL tutorial](https://www.postgresql.org/docs/current/tutorial.html) and [window functions](https://www.postgresql.org/docs/current/tutorial-window.html).
