# Architecture and diagram index

The [supplied PDF](../resources/source-materials/Interview%20Preparation%20Plan.pdf) is included in this repository. Its extracted diagrams are indexed in the [source visual library](../read.html?path=resources/source-materials/visuals/README.md). Those images preserve the supplied source; the supplemental diagrams below are editable reference flows and do not claim to reproduce source illustrations.

## Supplemental diagrams

| Diagram | What it explains | Related study material |
|---|---|---|
| [Production request path, sequence, and incident flow](../read.html?path=resources/diagrams/production-request-path.md) | Edge-to-database architecture, successful and failed request behavior, and a signal-led incident decision flow | [System design](../read.html?path=archive/historical/phase-1-foundations-and-core-batches/06-system-design-batch-1/README.md), [Kubernetes operations](../read.html?path=archive/historical/phase-1-foundations-and-core-batches/08-kubernetes-operations-networking-batch-3/README.md), [observability](../read.html?path=archive/historical/phase-2-cloud-platform-sre-and-architecture/13-observability-opentelemetry/README.md), [capacity engineering](../read.html?path=archive/supplemental-practice/16-capacity-reliability-leadership/01-capacity-engineering-q161-q170.md) |

## Curated topic diagram map

Every preparation guide contains at least one Mermaid diagram. The guides include the diagrams beside the explanation so the visual and its important details can be read together. Use this index to jump to a topic:

| Topic | Diagram focus | Detailed guide |
|---|---|---|
| Study plan | Recall loop: explain → draw → trace → break → recover | [Study plans](../read.html?path=guides/01-study-plan.md) |
| Answer frameworks | Troubleshooting evidence ladder and metric qualification | [Answer frameworks](../read.html?path=guides/02-answer-frameworks.md) |
| System design | Commerce architecture, checkout sequence, and failure domains | [System design](../read.html?path=guides/03-system-design.md) |
| Kubernetes | Control plane, Pod lifecycle, rollout diagnosis, probes, and disruption policy | [Kubernetes](../read.html?path=guides/04-kubernetes.md) |
| Networking and security | DNS/TCP/TLS, TLS 1.2/1.3 messages, balancing, identity, and trust boundaries | [Networking and security](../read.html?path=guides/05-networking-security.md) |
| CI/CD and GitOps | Immutable artifact promotion, rollout gates, and rollback | [CI/CD and GitOps](../read.html?path=guides/06-cicd-gitops.md) |
| Observability and SRE | Telemetry path, Prometheus scrape/query/alerting, incident flow, and SLO-to-action loop | [Observability and SRE](../read.html?path=guides/07-observability-sre.md) |
| Data and disaster recovery | Replication/failover, Redis synchronization, and recovery decisions | [Data and DR](../read.html?path=guides/08-data-dr.md) |
| Capacity and leadership | Workload-to-node scale-out path, lag, and incident roles | [Capacity and leadership](../read.html?path=guides/09-capacity-leadership.md) |
| Specialist topics | Mesh request path, Cassandra write path, JVM memory, Ansible rollout, and variable flow/idempotency | [Specialist route map](../read.html?path=guides/10-specializations.md) |
| AI engineering | ML lifecycle, LLM inference sequence, RAG retrieval, vector query/index, and agent tool boundary | [AI engineering map](../read.html?path=guides/ai/README.md) |
| Mock interview | Timed interview journey, failure injection, and review loop | [Mock interview](../read.html?path=guides/11-mock-interview.md) |
| Hands-on labs | Evidence-led path across host, Kubernetes, network, and SLO symptoms | [Labs and runbooks](../read.html?path=guides/12-labs-and-runbooks.md) |
| Platform follow-up routes | Kubernetes scheduling/compute, cloud object storage, and cache consistency in separate guides | [Platform topic map](../read.html?path=guides/13-node-selection-storage-cache.md) |
| Cloud platforms | AWS, Google Cloud, Azure packet paths, Terraform map/state flow, VPN topology, and cross-provider network model | [Cloud comparison and networking](../read.html?path=guides/14-cloud-platforms-and-networking.md) |
| Open-source platform ecosystem | Source-to-runtime trust chain, CI/CD sequence, CNI/policy layers, and project boundaries | [Open-source platform engineering](../read.html?path=guides/15-open-source-platform-ecosystem.md) |

## Choose a visual

```mermaid
flowchart LR
    QUESTION[What do you need to explain?] -->|Source-page visual| INDEX[Browse the supplied visual index]
    QUESTION -->|End-to-end service behavior| PATH[Use the editable production request path]
    QUESTION -->|Practice a failure| INCIDENT[Trace the incident decision flow]
    PATH --> GUIDE[Pair it with a preparation guide]
    INCIDENT --> GUIDE
```

## Finding original page visuals

The [source visual library](../read.html?path=resources/source-materials/visuals/README.md) maps extracted images to physical pages in the supplied 775-page PDF. The [source inventory](../read.html?path=SOURCE_INVENTORY.md) maps historical topic folders to the separate 922-page edition; do not cross-apply those page numbers. The page-ordered audit trail is in [source-archive](../read.html?path=archive/source-records/README.md).

## Rendering

Diagrams use Mermaid fenced blocks. GitHub and many Markdown editors render them inline. In other viewers, use Mermaid Live Editor or a Mermaid-compatible preview to render the source blocks.
