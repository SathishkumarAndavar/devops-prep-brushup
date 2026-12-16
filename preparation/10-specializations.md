# Specialist topics: concise review map

Depth matters most in the core topics. For specialist questions, explain the operating model, failure modes, and one concrete trade-off rather than reciting terminology.

## Specialist answer pattern

```mermaid
flowchart LR
    P[Problem and constraint] --> M[Operating model]
    M --> D[Data/identity/network boundary]
    D --> F[Failure and recovery behavior]
    F --> T[Trade-off and evidence]
```

Use the specialist domain to test depth, not as a substitute for requirements. Name the part that the technology owns, the part the application owns, and the operational owner. A good specialist answer ends with a test or rollout that would prove the assumption.

## Service mesh: Istio and Envoy

Explain the control plane's configuration/certificate role and Envoy's data-plane proxy role. Discuss identity, mTLS, traffic policy, telemetry, retries/timeouts, and the added operational cost. A mesh does not remove the need for application deadlines, bounded retries, and dependency-aware design.

```mermaid
sequenceDiagram
    autonumber
    participant A as Service A
    participant EA as Envoy A
    participant EB as Envoy B
    participant B as Service B
    participant CP as Mesh control plane
    CP-->>EA: Route, policy, and workload certificate
    CP-->>EB: Route, policy, and workload certificate
    A->>EA: Local outbound request + deadline
    EA->>EA: Select route; apply bounded timeout/retry policy
    EA->>EB: mTLS request with workload identity
    EB->>EB: Validate identity and authorization policy
    EB->>B: Forward accepted request
    B-->>EB: Response
    EB-->>EA: Response + telemetry
    EA-->>A: Response; record latency and outcome
```

The control plane distributes configuration and certificates; Envoy proxies carry the request data path. Retries at both the application and mesh layers multiply load, so assign one retry owner, propagate an end-to-end deadline, and retry only operations that are safe to repeat.

Reference: [Istio and Envoy bank](../phase-3-advanced-specializations-and-resume/20-istio-envoy-service-mesh/README.md), [source mesh diagram](../source-materials/visuals/istio-service-mesh-p08.jpg).

## Cassandra and distributed databases

Start from access patterns and partition-key design. Explain partition size, replication factor, consistency level, repair/compaction, tombstones, hot partitions, and failure-domain placement. Relate consistency choices to user-visible behavior and recovery. Avoid claims of a universal consistency level or latency.

```mermaid
flowchart LR
    CLIENT[Client request + consistency level] --> COORD[Coordinator chosen for request]
    COORD --> ROUTE[Partition key maps to token range]
    ROUTE --> R1[Replica A: commit log + memtable]
    ROUTE --> R2[Replica B: commit log + memtable]
    ROUTE --> R3[Replica C: commit log + memtable]
    R1 --> ACK{Enough replica acknowledgements?}
    R2 --> ACK
    R3 --> ACK
    ACK -->|Required consistency met| RESP[Coordinator returns success]
    ACK -->|Not met before timeout| ERR[Timeout / unavailable result]
    R1 --> FLUSH[Memtable flush creates SSTables]
    R2 --> FLUSH
    R3 --> FLUSH
    REPAIR[Repair and compaction operations] -. reconcile replica state .-> R1
    REPAIR -. reconcile replica state .-> R2
    REPAIR -. reconcile replica state .-> R3
```

Read and write consistency levels determine how many replicas must respond; replication factor alone does not define the client guarantee. A hot partition remains a key-distribution problem even when average cluster CPU is low. Include replica placement, hinted handoff/repair behavior supported by the chosen version, and what clients observe on timeout.

Reference: [Cassandra bank](../phase-3-advanced-specializations-and-resume/18-cassandra-distributed-databases/README.md), [distributed data/DR guide](08-data-dr.md).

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

Reference: [Java/Kotlin/JVM bank](../phase-3-advanced-specializations-and-resume/19-java-kotlin-jvm/README.md), [Linux/process bank](../phase-2-cloud-platform-sre-and-architecture/11-linux-process-network-monitoring/README.md).

## Ansible and private/hybrid cloud

Discuss inventory and credential boundaries, idempotence, check mode, drift, serial rollout, delegated tasks, secret handling, disconnected environments, and recovery if only part of a fleet is updated. Compare configuration management with immutable-image and Kubernetes approaches by workload and operational constraint.

```mermaid
flowchart LR
    CHANGE[Reviewed playbook change] --> CHECK[Syntax, lint, policy, and secret checks]
    CHECK --> INVENTORY[Resolve approved inventory and host groups]
    INVENTORY --> PREFLIGHT[Connectivity, become, Python, and package-source checks]
    PREFLIGHT --> CHECKMODE[Check mode / diff where supported]
    CHECKMODE --> CANARY[Apply to one host or small serial batch]
    CANARY --> VERIFY{Health and intended state verified?}
    VERIFY -->|No| STOP[Stop batch; capture diff and recover host]
    VERIFY -->|Yes| NEXT[Continue serial rollout]
    NEXT --> DRIFT[Recheck idempotence and configuration drift]
    DRIFT --> DONE[Record completion and remaining exceptions]
```

Check mode is not a universal prediction of every module's behavior. Keep credentials in a secret manager, limit privilege escalation, and define how disconnected hosts receive trusted packages and how partial rollout is resumed safely.

Reference: [Ansible/private cloud bank](../phase-3-advanced-specializations-and-resume/21-ansible-private-hybrid-cloud/README.md).

## AI, LLMs, and AIOps

For inference, cover model serving, GPU scheduling, batching, queueing, token limits, latency, cost, model rollout, and fallback. For operational agents, define allowed tools, least privilege, evidence links, human approval for risky actions, audit logs, and a measurable success criterion. Keep deterministic controls around any model-generated action.

```mermaid
flowchart LR
    USER[User or alert event] --> AUTH[Identity, input validation, and rate limit]
    AUTH --> RETRIEVE[Retrieve approved context / runbook]
    RETRIEVE --> REDACT[Redact secrets and minimize sensitive context]
    REDACT --> QUEUE[Bounded queue and deadline]
    QUEUE --> MODEL[Model service: batch, GPU/CPU, token budget]
    MODEL --> EVAL[Validate output against schema and policy]
    EVAL --> DECIDE{Action risk}
    DECIDE -->|Read-only / low risk| SUGGEST[Evidence-linked recommendation]
    DECIDE -->|Production change / destructive| HUMAN[Human approval + scoped tool]
    HUMAN --> EXEC[Audited, reversible execution]
    SUGGEST --> OBS[Measure quality, latency, cost, and unsafe suggestions]
    EXEC --> OBS
    MODEL -->|Timeout / unavailable| FALLBACK[Fallback to deterministic runbook or normal on-call]
    EVAL -->|Invalid or unsafe output| FALLBACK
```

Separate model inference from action execution. Establish evaluation data, quality thresholds, timeout behavior, fallback, data-retention rules, and a kill switch before giving an agent tools. Treat generated explanations as untrusted until checked against live evidence.

Reference: [AI/LLM/AIOps bank](../phase-3-advanced-specializations-and-resume/17-ai-llm-aiops/README.md), [LLM inference diagram](../source-materials/visuals/llm-inference-pipeline-p15.jpg), [AIOps diagram](../source-materials/visuals/aiops-architecture-p82.jpg).

## Cloud providers and IaC

Translate the design into provider-neutral concepts first: identity, network boundaries, routing, managed Kubernetes, load balancing, DNS, encryption, and quotas. Then name the AWS/GCP/Azure service only when it changes the design. For Terraform, explain state ownership, locking, module boundaries, plan review, drift, secret separation, and safe resource replacement.

Reference: [Terraform/AWS/GCP bank](../phase-2-cloud-platform-sre-and-architecture/10-terraform-aws-gcp-networking/README.md), [source visual index](../source-materials/visuals/README.md).

For provider-specific network diagrams and an AWS/GCP/Azure service comparison, use the [cloud platform and networking guide](14-cloud-platforms-and-networking.md).

## Specialist architect interviewer questions

1. **A Java service's p99 latency degrades after a release, while average CPU is unchanged. What do you inspect?**

   Compare traces and latency distributions by endpoint and release; inspect allocation rate, GC pause/time, heap occupancy, thread and connection pools, lock contention, and downstream waits. Use safe profiling and a representative load test. Roll back or disable the implicated change if user impact is material; avoid changing heap flags before establishing whether GC is the cause.

2. **A service mesh rollout increases latency and produces intermittent 503s. How do you separate mesh from application failure?**

   Compare sidecar and application metrics, proxy access logs, route/cluster health, retries/timeouts, mTLS identity, and endpoint readiness. Trace one request across both proxy hops and check connection pool saturation or retry amplification. Roll out config gradually, keep a tested bypass/rollback path, and ensure mesh policy does not obscure application ownership.

3. **A Cassandra-like workload has uneven latency and one node is overloaded. What design issues do you check?**

   Inspect partition-key distribution, hot partitions, query fan-out, compaction/repair pressure, tombstones, consistency level, and replica placement. Model queries first and avoid unbounded partitions. Test rebalancing and node loss while measuring tail latency; adding nodes does not fix a hot key if requests still converge on the same partition.

4. **An AI inference service has expensive GPU nodes and bursty demand. How do you control cost without breaking latency objectives?**

   Measure queue time, batch size, token/compute throughput, model load time, GPU utilization, and cold-start impact. Separate latency tiers, use safe batching and queue limits, scale on queue age plus accelerator utilization, and keep warm capacity for the strict SLO. Benchmark quantization/model changes for quality and latency, and define overload behavior instead of allowing an unbounded queue.

## Quick self-check

<details>
<summary>An incident assistant recommends restarting a production database. What guardrails do you require?</summary>

Keep the assistant read-only by default, require evidence links and an explicit confidence/uncertainty statement, and scope tools to least privilege. A restart is a high-impact action: require human approval, a documented runbook, a preflight check, an auditable action record, and a verification/rollback plan. Measure whether the assistant improves time-to-triage without increasing unsafe actions.

</details>
