# Phase 2 — Cloud, platform, SRE and architecture

Original pages 429–704. Batch numbering and topic boundaries are preserved.

For cross-topic study, use the [topic-first question library](../read.html?path=question-library/README.md). This phase remains unchanged as the historical source archive.

## Visual study aids

Topic pages include a **Visual companion** section where the supplied PDF has a relevant diagram. Browse the [source visual index](../read.html?path=resources/source-materials/visuals/README.md) for cloud networking, DNS/TLS, CI/CD, observability, and disaster-recovery images. The [editable request path, sequence, and incident flow](../read.html?path=resources/diagrams/production-request-path.md) connects service behavior with incident triage. Supplied-PDF physical page numbers refer to its 775-page edition; the ranges below refer to the separate historical 922-page edition.

For a curated provider-first route, see the [AWS, Google Cloud, and Azure comparison](../read.html?path=guides/14-cloud-platforms-and-networking.md). It separates each provider's network model, diagrams AWS and GCP packet paths, and adds cross-cloud networking and interview questions. The [networking and security guide](../read.html?path=guides/05-networking-security.md) includes a detailed TLS 1.2/1.3 handshake sequence.

10. [Terraform/AWS/GCP networking — Batch 5, Q221–Q275](../read.html?path=archive/historical/phase-2-cloud-platform-sre-and-architecture/10-terraform-aws-gcp-networking/README.md)
11. [Linux/process/network/monitoring — Batch 6, Q276–Q330](../read.html?path=archive/historical/phase-2-cloud-platform-sre-and-architecture/11-linux-process-network-monitoring/README.md)
12. [CI/CD/GitOps/release engineering — Batch 7, Q331–Q385](../read.html?path=archive/historical/phase-2-cloud-platform-sre-and-architecture/12-cicd-gitops-release-engineering/README.md)
13. [Observability/OpenTelemetry — Batch 8, Q386–Q440](../read.html?path=archive/historical/phase-2-cloud-platform-sre-and-architecture/13-observability-opentelemetry/README.md)
14. [Databases/distributed systems/DR — Batch 9, Q441–Q495](../read.html?path=archive/historical/phase-2-cloud-platform-sre-and-architecture/14-databases-distributed-systems-dr/README.md)
15. [Principal SRE/leadership — Batch 10, Q496–Q550](../read.html?path=archive/historical/phase-2-cloud-platform-sre-and-architecture/15-principal-sre-leadership/README.md)

Each topic file retains original PDF page headings. Use those page numbers to locate diagrams in the original source PDF.

## Fast review route

```mermaid
flowchart LR
    CLOUD[Cloud and network boundaries] --> OPS[Linux and network operations]
    OPS --> DELIVERY[CI/CD and GitOps]
    DELIVERY --> SIGNALS[Observability and incident response]
    SIGNALS --> DATA[Databases and DR]
    DATA --> LEAD[Principal SRE leadership]
```

For each step, explain the customer impact, the evidence you would inspect, and the recovery signal. Use the linked **Study companion** in a topic file when you need the curated walkthrough.
