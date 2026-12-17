# Capacity and reliability: core interview question

## Q339. How can Little's Law help estimate service concurrency?

**Answer**

Little's Law states that average number of items in a stable system equals arrival rate multiplied by average time in the system: `L = λW`. For a service, this can estimate in-flight request concurrency from throughput and latency, but it is not a capacity limit or tail-latency guarantee. Validate with load tests, queueing behavior, resource saturation, and peak workload distributions.

**Reference:** [Google SRE Workbook: Capacity planning](https://sre.google/workbook/capacity-planning/).
