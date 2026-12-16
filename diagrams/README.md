# Architecture and diagram index

The [supplied PDF](../source-materials/Interview%20Preparation%20Plan.pdf) is included in this repository. Its extracted diagrams are indexed in the [source visual library](../source-materials/visuals/README.md). Those images preserve the supplied source; the supplemental diagrams below are editable reference flows and do not claim to reproduce source illustrations.

## Supplemental diagrams

| Diagram | What it explains | Related study material |
|---|---|---|
| [Production request path, sequence, and incident flow](production-request-path.md) | Edge-to-database architecture, successful and failed request behavior, and a signal-led incident decision flow | [System design](../phase-1-foundations-and-core-batches/06-system-design-batch-1/README.md), [Kubernetes operations](../phase-1-foundations-and-core-batches/08-kubernetes-operations-networking-batch-3/README.md), [observability](../phase-2-cloud-platform-sre-and-architecture/13-observability-opentelemetry/README.md), [capacity engineering](../supplemental-practice/16-capacity-reliability-leadership/01-capacity-engineering-q161-q170.md) |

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

The [source visual library](../source-materials/visuals/README.md) maps extracted images to physical pages in the supplied 775-page PDF. The [source inventory](../SOURCE_INVENTORY.md) maps historical topic folders to the separate 922-page edition; do not cross-apply those page numbers. The page-ordered audit trail is in [source-archive](../source-archive/README.md).

## Rendering

Diagrams use Mermaid fenced blocks. GitHub and many Markdown editors render them inline. In other viewers, use Mermaid Live Editor or a Mermaid-compatible preview to render the source blocks.
