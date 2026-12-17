# Linux: core interview question

## Q302. A host has a high load average. How do you find the actual bottleneck?

**Answer**

Load average is not CPU utilization: it reflects runnable tasks and tasks in uninterruptible sleep. Check CPU and run queues (`top`, `vmstat`, `pidstat`), blocked tasks and I/O latency (`iostat`, process state), memory pressure and swapping, then inspect the affected process and kernel logs. Compare time-series data and workload changes before changing limits or restarting services.

**Reference:** [`vmstat(8)`](https://man7.org/linux/man-pages/man8/vmstat.8.html) and [`iostat(1)`](https://man7.org/linux/man-pages/man1/iostat.1.html).
