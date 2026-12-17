# Specialist topics: focused review routes

Depth matters most in the core topics. Treat each specialist domain as its own route; explain its operating model, failure modes, and one concrete trade-off rather than reciting terminology.

## Choose a specialist route

| Domain | Focus | Study guide | Related source bank |
|---|---|---|---|
| Service mesh (Istio / Anthos Service Mesh) | Istio/Envoy ownership, discovery, identity, circuit breaking, mirroring, and telemetry; compare Google's current Cloud Service Mesh model | [Focused guide](specializations/service-mesh.md) | [Istio/Envoy batch](../read.html?path=archive/historical/phase-3-advanced-specializations-and-resume/20-istio-envoy-service-mesh/README.md) |
| Cassandra | Partitioning, replication, consistency, repair, and hot partitions | [Focused guide](specializations/cassandra.md) | [Cassandra batch](../read.html?path=archive/historical/phase-3-advanced-specializations-and-resume/18-cassandra-distributed-databases/README.md) |
| Java/Kotlin/JVM | Heap/native memory, GC, thread pools, and container limits | [Focused guide](specializations/jvm-operations.md) | [JVM batch](../read.html?path=archive/historical/phase-3-advanced-specializations-and-resume/19-java-kotlin-jvm/README.md) |
| Ansible | Configuration management, collections, variable flow, and idempotency | [Focused guide](specializations/ansible.md) | [Ansible batch](../read.html?path=archive/historical/phase-3-advanced-specializations-and-resume/21-ansible-private-hybrid-cloud/README.md) |
| AI systems | AI/ML, MLOps, LLM inference, RAG, vector databases, and agents | [AI engineering map](ai/README.md) | [AI/LLM/AIOps batch](../read.html?path=archive/historical/phase-3-advanced-specializations-and-resume/17-ai-llm-aiops/README.md) |
| Cloud platforms and IaC | Provider boundaries, networking, Terraform, and VPNs | [Cloud guide](../read.html?path=guides/14-cloud-platforms-and-networking.md) | [Terraform/AWS/GCP batch](../read.html?path=archive/historical/phase-2-cloud-platform-sre-and-architecture/10-terraform-aws-gcp-networking/README.md) |

Use the topic guides for focused study. The cross-specialty scenarios below deliberately combine domains.


## Specialist answer pattern

```mermaid
flowchart LR
    P[Problem and constraint] --> M[Operating model]
    M --> D[Data/identity/network boundary]
    D --> F[Failure and recovery behavior]
    F --> T[Trade-off and evidence]
```

Use the specialist domain to test depth, not as a substitute for requirements. Name the part that the technology owns, the part the application owns, and the operational owner. A good specialist answer ends with a test or rollout that would prove the assumption.

## AI, ML, LLM systems, and agents

These disciplines have separate lifecycles and design questions, so they now have a dedicated [AI engineering study map](ai/README.md): AI/ML foundations, MLOps, LLM inference, RAG, vector databases, and agents/AIOps. The historical [AI/LLM/AIOps source bank](../read.html?path=archive/historical/phase-3-advanced-specializations-and-resume/17-ai-llm-aiops/README.md) remains available for original prompts.

## Cloud providers and IaC

Translate the design into provider-neutral concepts first: identity, network boundaries, routing, managed Kubernetes, load balancing, DNS, encryption, and quotas. Then name the AWS/GCP/Azure service only when it changes the design. For Terraform, explain state ownership, locking, module boundaries, plan review, drift, secret separation, and safe resource replacement.

Reference: [Terraform/AWS/GCP bank](../read.html?path=archive/historical/phase-2-cloud-platform-sre-and-architecture/10-terraform-aws-gcp-networking/README.md), [source visual index](../read.html?path=resources/source-materials/visuals/README.md).

For provider-specific network diagrams and an AWS/GCP/Azure service comparison, use the [cloud platform and networking guide](../read.html?path=guides/14-cloud-platforms-and-networking.md).

## Cross-specialty architecture interviewer questions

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
