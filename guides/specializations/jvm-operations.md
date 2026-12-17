# JVM operations specialist guide

[← Specialist topic map](../10-specializations.md#choose-a-specialist-route)

## Java/Kotlin/JVM operations

Explain heap versus native memory, garbage-collection pauses, thread pools, file descriptors, CPU throttling, startup/warm-up, and container memory limits. Diagnose with time-correlated metrics, thread dumps, heap/GC evidence, and the deployment/configuration timeline. Do not assume high heap use alone proves a memory leak.

```mermaid
flowchart LR
    REQ[Request allocation] --> YOUNG[Young heap generation]
    YOUNG -->|short-lived objects collected| FREE[Reusable heap space]
    YOUNG -->|survive collection| OLD[Old heap generation]
    OLD --> GC{Old-generation pressure / GC pause?}
    GC -->|yes| PAUSE[Pause time and CPU affect tail latency]
    GC -->|no| SERVE[Continue request processing]
    THREADS[Thread stacks + direct buffers + metaspace] --> CGROUP[Container memory limit]
    HEAP[Java heap] --> CGROUP
    PAUSE --> SIGNAL[Correlate GC logs, allocation, p99, throttling, and OOM events]
    CGROUP --> SIGNAL
```

The container limit covers heap plus native memory, thread stacks, direct buffers, metaspace, and runtime overhead. A bigger heap can reduce collection frequency while making full-heap pauses and container OOM risk worse; tune against allocation rate, live set, pause targets, and the actual memory limit.

Reference: [Java/Kotlin/JVM bank](../../read.html?path=archive/historical/phase-3-advanced-specializations-and-resume/19-java-kotlin-jvm/README.md), [Linux/process bank](../../read.html?path=archive/historical/phase-2-cloud-platform-sre-and-architecture/11-linux-process-network-monitoring/README.md).
