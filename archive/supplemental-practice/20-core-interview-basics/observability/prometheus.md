# Prometheus and metrics: core interview question

## Q326. What is the difference between a counter, gauge, and histogram?

**Answer**

A counter accumulates events and normally increases until process restart; query its rate over time for throughput. A gauge represents a value that can rise or fall, such as queue depth. A histogram records observations in buckets plus count and sum, allowing aggregatable latency distributions and quantile estimates. Choose metric types based on meaning and control label cardinality.

**Reference:** [Prometheus metric types](https://prometheus.io/docs/concepts/metric_types/).
