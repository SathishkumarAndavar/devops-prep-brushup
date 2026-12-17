# Interview preparation curriculum

This is the curated route through the repository for a Lead or Principal DevOps/SRE interview. Read these guides in order, study the detailed architecture/sequence/decision diagrams beside each explanation, redraw them from memory, then use the linked question banks for depth and repetition. The [diagram atlas](../read.html?path=diagrams/README.md&anchor=curated-topic-diagram-map) links the visuals by topic.

Each guide includes senior interviewer scenarios with answer cues, followed by a short **Quick self-check**. Answer aloud, draw the relevant flow where useful, explain trade-offs, and name the evidence or assumption that would change your design. The dashboard search opens these prompts in a focused walkthrough alongside the matching guide and diagrams.

## Start here

1. [Choose a study plan](../read.html?path=preparation/01-study-plan.md) for the time you have.
2. Learn the [answer frameworks](../read.html?path=preparation/02-answer-frameworks.md) so technical and leadership answers stay clear.
3. Practice the [high-availability commerce design](../read.html?path=preparation/03-system-design.md) on a whiteboard.
4. Review [Kubernetes internals](../read.html?path=preparation/04-kubernetes.md), [networking and security](../read.html?path=preparation/05-networking-security.md) (DNS records, TLS 1.2/1.3, and load-balancer algorithms), and [CI/CD and GitOps](../read.html?path=preparation/06-cicd-gitops.md).
5. Connect operations through [observability and incident response](../read.html?path=preparation/07-observability-sre.md), [data and disaster recovery](../read.html?path=preparation/08-data-dr.md) (database models, sizing formulas, and MySQL vs PostgreSQL), and [capacity and leadership](../read.html?path=preparation/09-capacity-leadership.md).
6. Use [specialist topic notes](../read.html?path=preparation/10-specializations.md) for Ansible collections, variable flow, and idempotency; then rehearse with the [mock interview plan](../read.html?path=preparation/11-mock-interview.md).
7. Run the [hands-on drills and runbooks](../read.html?path=preparation/12-labs-and-runbooks.md), then repeat the mock with a new failure scenario.
8. Use the [node selection, cloud storage, and cache guide](../read.html?path=preparation/13-node-selection-storage-cache.md) for GKE Autopilot hardware fallbacks, AWS EKS instance types, GCS buckets, Redis/database consistency, and PDB vs. PriorityClass.
9. Use the [AWS, Google Cloud, and Azure comparison](../read.html?path=preparation/14-cloud-platforms-and-networking.md) for network paths, Terraform interpolation/state/collection questions, and VPN types and failover.
10. Use the [open-source platform ecosystem guide](../read.html?path=preparation/15-open-source-platform-ecosystem.md) to connect infrastructure, Kubernetes networking, GitOps, policy, software supply-chain security, and observability projects.
11. Study [AI/ML, MLOps, LLM inference, RAG, vector databases, and agents](../read.html?path=preparation/ai/README.md) as separate systems with separate evaluation and failure modes.
12. Use the [interactive interview drill](../read.html?path=practice-tools/README.md) to practice scenarios aloud, reveal follow-up cues, and track self-scores locally.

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

| Order | Skill area | What you should be able to explain | Existing question bank |
|---:|---|---|---|
| 1 | System design | Requirements, architecture, request path, bottlenecks, failure behavior, and trade-offs | [Batch 1](../read.html?path=phase-1-foundations-and-core-batches/06-system-design-batch-1/README.md), [capacity Q161–Q200](../read.html?path=supplemental-practice/16-capacity-reliability-leadership/README.md) |
| 2 | Kubernetes | API object lifecycle, scheduling, networking, storage, scaling, security, and upgrades | [Architecture Batch 2](../read.html?path=phase-1-foundations-and-core-batches/07-containers-kubernetes-architecture-batch-2/README.md), [operations Batch 3](../read.html?path=phase-1-foundations-and-core-batches/08-kubernetes-operations-networking-batch-3/README.md), [security Batch 4](../read.html?path=phase-1-foundations-and-core-batches/09-kubernetes-security-batch-4/README.md) |
| 3 | Cloud and networking | AWS/GCP/Azure service boundaries, DNS, TLS, routing, load balancing, private access, and failure boundaries | [Provider comparison and Q&A](../read.html?path=preparation/14-cloud-platforms-and-networking.md), [Cloud networking source bank](../read.html?path=phase-2-cloud-platform-sre-and-architecture/10-terraform-aws-gcp-networking/README.md), [network operations](../read.html?path=phase-2-cloud-platform-sre-and-architecture/11-linux-process-network-monitoring/README.md) |
| 4 | Delivery | Reproducible builds, artifact safety, GitOps reconciliation, progressive release, and rollback | [CI/CD and GitOps](../read.html?path=phase-2-cloud-platform-sre-and-architecture/12-cicd-gitops-release-engineering/README.md) |
| 5 | SRE and observability | SLIs/SLOs, error budgets, telemetry, alert quality, incident command, and learning | [Observability](../read.html?path=phase-2-cloud-platform-sre-and-architecture/13-observability-opentelemetry/README.md), [Principal SRE](../read.html?path=phase-2-cloud-platform-sre-and-architecture/15-principal-sre-leadership/README.md) |
| 6 | Data and resilience | Consistency, replication, queues, backup/restore, failover, and RTO/RPO | [Data and DR](../read.html?path=phase-2-cloud-platform-sre-and-architecture/14-databases-distributed-systems-dr/README.md) |
| 7 | Specialist depth | Service mesh, Cassandra, JVM, automation, capacity, and resume evidence | [Phase 3](../read.html?path=phase-3-advanced-specializations-and-resume/README.md), [resume practice](../read.html?path=supplemental-practice/17-resume-based-interview/README.md) |
| 8 | Platform follow-ups | Node placement, cloud storage, cache consistency, disruption budgets, and scheduling priority | [Practical follow-up guide](../read.html?path=preparation/13-node-selection-storage-cache.md) |
| 9 | Open-source platform engineering | Infrastructure control, CNI/networking, GitOps, policy, artifact trust, telemetry, and platform ownership | [Open-source ecosystem guide](../read.html?path=preparation/15-open-source-platform-ecosystem.md) |
| 10 | AI systems | AI/ML foundations, MLOps lifecycle, LLM inference, RAG retrieval, vector indexes, and agent safety | [AI engineering map](../read.html?path=preparation/ai/README.md), [historical AI question bank](../read.html?path=phase-3-advanced-specializations-and-resume/17-ai-llm-aiops/README.md) |

## Source and authorship

The guides in this folder are **supplemental explanations**. Historical question sets remain in their original folders and retain separate numbering. The [supplied 775-page PDF](../source-materials/Interview%20Preparation%20Plan.pdf) and its [visual index](../read.html?path=source-materials/visuals/README.md) are reference material; the historical topic inventory describes a different 922-page edition.
