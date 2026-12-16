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

Reference: [Istio and Envoy bank](../phase-3-advanced-specializations-and-resume/20-istio-envoy-service-mesh/README.md), [source mesh diagram](../source-materials/visuals/istio-service-mesh-p08.jpg).

## Cassandra and distributed databases

Start from access patterns and partition-key design. Explain partition size, replication factor, consistency level, repair/compaction, tombstones, hot partitions, and failure-domain placement. Relate consistency choices to user-visible behavior and recovery. Avoid claims of a universal consistency level or latency.

Reference: [Cassandra bank](../phase-3-advanced-specializations-and-resume/18-cassandra-distributed-databases/README.md), [distributed data/DR guide](08-data-dr.md).

## Java/Kotlin/JVM operations

Explain heap versus native memory, garbage-collection pauses, thread pools, file descriptors, CPU throttling, startup/warm-up, and container memory limits. Diagnose with time-correlated metrics, thread dumps, heap/GC evidence, and the deployment/configuration timeline. Do not assume high heap use alone proves a memory leak.

Reference: [Java/Kotlin/JVM bank](../phase-3-advanced-specializations-and-resume/19-java-kotlin-jvm/README.md), [Linux/process bank](../phase-2-cloud-platform-sre-and-architecture/11-linux-process-network-monitoring/README.md).

## Ansible and private/hybrid cloud

Discuss inventory and credential boundaries, idempotence, check mode, drift, serial rollout, delegated tasks, secret handling, disconnected environments, and recovery if only part of a fleet is updated. Compare configuration management with immutable-image and Kubernetes approaches by workload and operational constraint.

Reference: [Ansible/private cloud bank](../phase-3-advanced-specializations-and-resume/21-ansible-private-hybrid-cloud/README.md).

## AI, LLMs, and AIOps

For inference, cover model serving, GPU scheduling, batching, queueing, token limits, latency, cost, model rollout, and fallback. For operational agents, define allowed tools, least privilege, evidence links, human approval for risky actions, audit logs, and a measurable success criterion. Keep deterministic controls around any model-generated action.

Reference: [AI/LLM/AIOps bank](../phase-3-advanced-specializations-and-resume/17-ai-llm-aiops/README.md), [LLM inference diagram](../source-materials/visuals/llm-inference-pipeline-p15.jpg), [AIOps diagram](../source-materials/visuals/aiops-architecture-p82.jpg).

## Cloud providers and IaC

Translate the design into provider-neutral concepts first: identity, network boundaries, routing, managed Kubernetes, load balancing, DNS, encryption, and quotas. Then name the AWS/GCP/Azure service only when it changes the design. For Terraform, explain state ownership, locking, module boundaries, plan review, drift, secret separation, and safe resource replacement.

Reference: [Terraform/AWS/GCP bank](../phase-2-cloud-platform-sre-and-architecture/10-terraform-aws-gcp-networking/README.md), [source visual index](../source-materials/visuals/README.md).

## Quick self-check

<details>
<summary>An incident assistant recommends restarting a production database. What guardrails do you require?</summary>

Keep the assistant read-only by default, require evidence links and an explicit confidence/uncertainty statement, and scope tools to least privilege. A restart is a high-impact action: require human approval, a documented runbook, a preflight check, an auditable action record, and a verification/rollback plan. Measure whether the assistant improves time-to-triage without increasing unsafe actions.

</details>
