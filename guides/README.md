# Interview preparation curriculum

This is the curated route through the repository for a Lead or Principal DevOps/SRE interview. Read these guides in order, study the detailed architecture/sequence/decision diagrams beside each explanation, redraw them from memory, then use the linked question banks for depth and repetition. The [diagram atlas](../read.html?path=resources/diagrams/README.md&anchor=curated-topic-diagram-map) links the visuals by topic.

Each guide includes senior interviewer scenarios with answer cues, followed by a short **Quick self-check**. Answer aloud, draw the relevant flow where useful, explain trade-offs, and name the evidence or assumption that would change your design. The dashboard search opens these prompts in a focused walkthrough alongside the matching guide and diagrams.

## Topic-first question library

Use the [question library](../read.html?path=question-library/README.md) to browse the original question-and-answer records by DevOps, cloud, CI/CD, IaC, Kubernetes, AI, observability, data, security, and other subtopics. Its source-order aliases retain provenance; overlapping batches and repeated numbering are intentionally not deduplicated.

## Start here

1. [Choose a study plan](../read.html?path=guides/01-study-plan.md) for the time you have.
2. Learn the [answer frameworks](../read.html?path=guides/02-answer-frameworks.md) so technical and leadership answers stay clear.
3. Practice the [high-availability commerce design](../read.html?path=guides/03-system-design.md) on a whiteboard.
4. Review [Kubernetes internals](../read.html?path=guides/04-kubernetes.md), [networking and security](../read.html?path=guides/05-networking-security.md), and [CI/CD and GitOps](../read.html?path=guides/06-cicd-gitops.md) as distinct core domains.
5. Study [observability and SRE](../read.html?path=guides/07-observability-sre.md), [data and disaster recovery](../read.html?path=guides/08-data-dr.md), and [capacity and leadership](../read.html?path=guides/09-capacity-leadership.md) as separate operational tracks.
6. Choose one focused [specialist route](../read.html?path=guides/10-specializations.md) and rehearse with the [mock interview plan](../read.html?path=guides/11-mock-interview.md).
7. Use the [platform follow-up topic map](../read.html?path=guides/13-node-selection-storage-cache.md) to choose independently between Kubernetes scheduling/compute, cloud object storage, and cache consistency.
8. Use the [cloud platforms and networking guide](../read.html?path=guides/14-cloud-platforms-and-networking.md) for provider-specific network paths, Terraform, and VPNs; use the [open-source platform map](../read.html?path=guides/15-open-source-platform-ecosystem.md) for cross-layer project responsibilities.
9. Study the [AI engineering map](../read.html?path=guides/ai/README.md) by selecting separate AI/ML, MLOps, LLM inference, RAG, vector database, or agent tracks.
10. Run the [hands-on drills and runbooks](../read.html?path=guides/12-labs-and-runbooks.md), then use the [interactive interview drill](../read.html?path=tools/practice/README.md) for timed scenario practice and local self-review.

## Curriculum map

```mermaid
flowchart LR
    PLAN[Study plan] --> CORE[Design + Kubernetes]
    CORE --> PLATFORM[Network + delivery]
    PLATFORM --> OPERATE[SRE + data resilience]
    OPERATE --> LEAD[Capacity + leadership]
    LEAD --> MOCK[Mock + labs]
    MOCK --> REVIEW[Weak-area review]
    REVIEW --> MOCK
```

| Order | Skill area | What you should be able to explain | Study guide / source bank |
|---:|---|---|---|
| 1 | System design | Requirements, architecture, request path, bottlenecks, failure behavior, and trade-offs | [Batch 1](../read.html?path=archive/historical/phase-1-foundations-and-core-batches/06-system-design-batch-1/README.md), [capacity Q161–Q200](../read.html?path=archive/supplemental-practice/16-capacity-reliability-leadership/README.md) |
| 2 | Kubernetes | API object lifecycle, scheduling, networking, storage, scaling, security, and upgrades | [Architecture Batch 2](../read.html?path=archive/historical/phase-1-foundations-and-core-batches/07-containers-kubernetes-architecture-batch-2/README.md), [operations Batch 3](../read.html?path=archive/historical/phase-1-foundations-and-core-batches/08-kubernetes-operations-networking-batch-3/README.md), [security Batch 4](../read.html?path=archive/historical/phase-1-foundations-and-core-batches/09-kubernetes-security-batch-4/README.md) |
| 3 | Cloud and networking | AWS/GCP/Azure service boundaries, DNS, TLS, routing, load balancing, private access, and failure boundaries | [Provider comparison and Q&A](../read.html?path=guides/14-cloud-platforms-and-networking.md), [Cloud networking source bank](../read.html?path=archive/historical/phase-2-cloud-platform-sre-and-architecture/10-terraform-aws-gcp-networking/README.md), [network operations](../read.html?path=archive/historical/phase-2-cloud-platform-sre-and-architecture/11-linux-process-network-monitoring/README.md) |
| 4 | Delivery | Reproducible builds, artifact safety, GitOps reconciliation, progressive release, and rollback | [CI/CD and GitOps](../read.html?path=archive/historical/phase-2-cloud-platform-sre-and-architecture/12-cicd-gitops-release-engineering/README.md) |
| 5 | SRE and observability | SLIs/SLOs, error budgets, telemetry, alert quality, incident command, and learning | [Observability](../read.html?path=archive/historical/phase-2-cloud-platform-sre-and-architecture/13-observability-opentelemetry/README.md), [Principal SRE](../read.html?path=archive/historical/phase-2-cloud-platform-sre-and-architecture/15-principal-sre-leadership/README.md) |
| 6 | Data and resilience | Consistency, replication, queues, backup/restore, failover, and RTO/RPO | [Data and DR](../read.html?path=archive/historical/phase-2-cloud-platform-sre-and-architecture/14-databases-distributed-systems-dr/README.md) |
| 7 | Specialist systems | Service mesh, Cassandra, JVM operations, and Ansible automation; choose one domain at a time | [Specialist route map](../read.html?path=guides/10-specializations.md), [Phase 3 source banks](../read.html?path=archive/historical/phase-3-advanced-specializations-and-resume/README.md) |
| 8 | Kubernetes scheduling and compute | Pod placement, GKE/EKS capacity choices, architecture compatibility, and disruption policy | [Focused guide](../read.html?path=guides/platform/kubernetes-scheduling-compute.md), [Kubernetes guide](../read.html?path=guides/04-kubernetes.md) |
| 9 | Cloud object storage and identity | Location, storage class, data protection, and workload access | [Focused guide](../read.html?path=guides/platform/cloud-object-storage.md) |
| 10 | Cache and data consistency | Source of truth, invalidation, stale reads, and recovery behavior | [Focused guide](../read.html?path=guides/platform/cache-consistency.md), [data and DR](../read.html?path=guides/08-data-dr.md) |
| 11 | Open-source platform engineering | Infrastructure control, CNI/networking, GitOps, policy, artifact trust, telemetry, and platform ownership | [Open-source platform map](../read.html?path=guides/15-open-source-platform-ecosystem.md) |
| 12 | AI systems | AI/ML foundations, MLOps lifecycle, LLM inference, RAG retrieval, vector indexes, and agent safety | [AI engineering map](../read.html?path=guides/ai/README.md), [historical AI question bank](../read.html?path=archive/historical/phase-3-advanced-specializations-and-resume/17-ai-llm-aiops/README.md) |
| 13 | Helm release lifecycle | Chart rendering, template flow control, hooks, post-renderers, and release ownership | [Focused Helm operations guide](../read.html?path=guides/platform/helm-operations.md), [Kubernetes guide](../read.html?path=guides/04-kubernetes.md) |

## Source and authorship

The guides in this folder are **supplemental explanations**. Historical question sets remain in their original folders and retain separate numbering. The [supplied 775-page PDF](../resources/source-materials/Interview%20Preparation%20Plan.pdf) and its [visual index](../read.html?path=resources/source-materials/visuals/README.md) are reference material; the historical topic inventory describes a different 922-page edition.
