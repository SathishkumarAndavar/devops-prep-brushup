# Source inventory and completeness audit

This file records what source material is currently recoverable for this repository. It is intentionally conservative: a topic summary is not equivalent to the original question-and-answer text.

## Recovered material

| Source set | Coverage currently established | Status |
|---|---:|---|
| Original consolidated guide | Q1–Q239 was reported as available verbatim in prior preparation context | Needs source-by-source import and validation |
| Earlier batch series | A separate historical summary refers to Batches 1–10 / Q1–Q550 | Conflicts with the Q1–Q239 inventory; do not merge counts without checking source artifacts |
| Batch 1 topic summary | Q1–Q55: TLS, HTTP, WebSockets, networking fundamentals, debugging, system design | Topic summary only |
| Batch 2 topic summary | Q56–Q110: containers and Kubernetes architecture/control plane, etcd, scheduler, controllers, kubelet, kube-proxy, CNI, Services, probes, Secrets, capabilities, ServiceAccounts | Topic summary only |
| Batch 3 topic summary | Q111–Q165: advanced Kubernetes scheduling, autoscaling, topology spread, PDBs, rollout strategies, networking, ingress, service mesh and network debugging | Topic summary only |
| Batch 4 | Q166–Q220 | Original content unavailable in recovered summary |
| Batch 5 topic summary | Q221–Q275: Terraform, AWS/GCP networking, multi-cloud | Topic summary only |
| Batch 6 topic summary | Q276–Q330: Linux internals, processes, CPU/memory, cgroups, filesystems, systemd, monitoring | Topic summary only |
| Batch 7 topic summary | Q331–Q385: CI/CD, Jenkins, GitHub Actions, supply chain, GitOps, Argo CD, Helm/Kustomize, deployment strategies | Topic summary only |
| Batch 8 topic summary | Q386–Q440: Prometheus, PromQL, Grafana, metrics backends, logging, OpenTelemetry, SLI/SLO, incident management | Topic summary only |
| Batch 9 topic summary | Q441–Q495: databases, Redis, Kafka, CAP, consistency, Raft, Saga, disaster recovery | Topic summary only |
| Batch 10 topic summary | Q496–Q550: principal architecture, scale, multi-region, IaC, security, cost, capacity, incidents, leadership, migrations | Topic summary only |
| Batch 11 | Q1–Q40: AI/LLM-driven SRE and AIOps | Full set reported recovered; import and verify |
| Batch 12 | Q41–Q75: Cassandra and distributed database engineering | Full set reported recovered; import and verify |
| Batch 13 | Q76–Q110: Java/Kotlin and JVM troubleshooting | Summary only; full Q&A not recovered |
| Batch 14 | Q111–Q140: Istio, Envoy and advanced service mesh | Summary only; full Q&A not recovered |
| Batch 15 | Q141–Q160: Ansible, private cloud and hybrid infrastructure | Full set reported recovered; import and verify |
| Batch 16 | Q161–Q200: capacity engineering, performance, reliability and Principal leadership | Topic/question set was delivered in the conversation; import and verify original wording |
| Resume-based interview set | 28 questions covering introduction, Salesforce, IG Group, Zee Entertainment, Walmart, technical leadership and scenarios | Q&A set reported available in conversation; import and verify against resume |
| Resume | Two-page resume uploaded in the preparation conversation | Use only role/achievement information needed for interview prep; exclude email, phone and other contact details |

## Known source-count conflict

Two historical summaries disagree:
- One describes a consolidated original guide numbered Q1–Q239.
- Another describes ten original batches totaling Q1–Q550.

These may represent different iterations or overlapping material. Until the original files/messages are checked, this repository will not claim that both are separate, non-overlapping sets.

## Import rules

1. Preserve recovered original question wording, answer structure, examples, commands, YAML, and diagrams.
2. Do not replace missing source text with guessed wording while labeling it original.
3. New content must be marked **Reconstructed** or **Supplemental**.
4. Resume-derived examples must not expose personal contact information.
5. When duplicate or conflicting question numbering is found, preserve provenance and explain the numbering rather than silently renumbering.
6. Record each import in the commit history and update this inventory as evidence improves.

## Immediate gaps to resolve

- Locate the exact original consolidated Q1–Q239 guide and compare it with the reported Q1–Q550 batch series.
- Recover the original Batch 4 Q166–Q220.
- Recover full question-and-answer text for Batches 13 and 14.
- Verify the exact original wording and answer details for Batches 11, 12, 15 and 16 before marking their imports complete.
