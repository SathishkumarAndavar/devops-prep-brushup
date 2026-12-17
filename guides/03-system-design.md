# System design: high-availability commerce platform

This is a **supplemental reference design**, not a claim about Rakuten's internal architecture. Start with assumptions and let the interviewer change them.

## 1. Requirements to clarify

- Critical journeys: browse, search, cart, checkout, payment, order status.
- Traffic: average and peak requests/second, burst duration, read/write mix, geographic spread.
- Service objectives: user-facing latency percentiles, availability target, and maintenance constraints.
- Correctness: inventory reservation, duplicate checkout prevention, payment status, order history.
- Recovery: supported zone/region failures, RTO, RPO, backup restore expectations.
- Constraints: cloud provider, existing data stores, compliance, budget, team operating model.

## 2. Reference architecture

```mermaid
flowchart LR
    U[Web / mobile clients] --> DNS[Global DNS or traffic manager]
    DNS --> EDGE[CDN and WAF]
    EDGE --> GLB[Regional load balancer]
    GLB --> GW[API gateway / ingress]
    GW --> WEB[Stateless API services]
    WEB --> CACHE[(Catalog / session cache)]
    WEB --> CART[(Cart and order database)]
    WEB --> INV[Inventory reservation service]
    WEB --> PAY[Payment adapter]
    WEB --> OUTBOX[(Transactional outbox)]
    OUTBOX --> BUS[Event broker]
    BUS --> WORK[Async workers]
    WORK --> SEARCH[(Search index)]
    WORK --> NOTIFY[Notifications]
    WEB -. traces, metrics, logs .-> OTEL[Telemetry collector]
    GW -. access signals .-> OTEL
    OTEL --> OBS[Observability platform]
```

The synchronous path returns a bounded result to the customer. The outbox and event broker move non-critical follow-up work outside the request while preserving an event record with the database transaction.

## 3. Checkout sequence

```mermaid
sequenceDiagram
    autonumber
    participant C as Client
    participant G as Gateway
    participant O as Order API
    participant I as Inventory
    participant P as Payment provider
    participant DB as Order database
    participant R as Outbox relay
    participant Q as Event broker

    C->>G: Checkout + idempotency key
    G->>O: Authenticated request with deadline
    O->>DB: Check key / existing order
    DB-->>O: No prior result
    O->>I: Reserve items (bounded deadline)
    I-->>O: Reservation ID or unavailable
    O->>P: Authorize payment (idempotent provider key)
    P-->>O: Authorized / declined / unknown
    alt Authorized
        O->>DB: Commit order, payment state, and outbox event
        DB-->>O: Commit
        O-->>G: Order accepted with stable order ID
        G-->>C: Response
        R->>DB: Read and claim pending outbox event
        DB-->>R: Event payload and ID
        R->>Q: Publish event
        Q-->>R: Acknowledge publication
        R->>DB: Mark event published
    else Declined or known failure
        O->>I: Release reservation
        O-->>G: Controlled failure
        G-->>C: Retry-safe response
    else Payment outcome unknown
        O->>DB: Store pending reconciliation state
        O-->>G: Pending result with order reference
        G-->>C: Do not submit a duplicate payment
    end
```

The diagram is illustrative: real payment workflows depend on provider semantics. Do not claim a distributed transaction spans the order database and payment provider. Use idempotency, explicit states, reconciliation, and compensation for partial failure.

## 4. Important design decisions

| Concern | Starting point | Failure to prevent |
|---|---|---|
| Duplicate requests | Stable idempotency key and stored outcome | Duplicate orders or charges after client retries |
| Inventory | Time-bounded reservation with explicit release/expiry | Overselling or permanently held stock |
| Database | Authoritative order state with transactional outbox | State committed without an event, or event without state |
| Events | At-least-once delivery with idempotent consumers | Duplicate side effects and unbounded retries |
| Cache | Cache-aside for suitable reads with bounded TTL | Stale price/availability or cache stampede |
| Backpressure | Queue limits, concurrency bounds, admission control | Overload propagated into databases and providers |
| Multi-region | Choose write ownership and failover rules per data domain | Split-brain, stale reads, or ambiguous writes |

## State and consistency boundaries

| State | Ownership | Consistency and recovery |
|---|---|---|
| Catalog/search | Catalog service or upstream source | Read replication and bounded staleness; reconcile search from source events |
| Cart | User/session-scoped store | Preserve retry-safe updates; define guest-to-user merge behavior |
| Inventory | Inventory service as the reservation owner | Serialize reservation updates or use atomic conditional changes |
| Payment | Payment provider plus reconciliation state | Use provider idempotency keys and a reconciliation workflow |
| Order | Order database as local business-record owner | Transactionally write order state and outbox event |
| Notifications | Async delivery service | At-least-once delivery with recipient and message de-duplication |

## Failure-domain walkthrough

```mermaid
flowchart TD
    F[Inject a failure] --> P[Determine affected services and user journeys]
    P --> I[State blast radius and data loss window]
    I --> M[Choose mitigation: reject, retry, drain, fail over, or degrade]
    M --> V[Verify recovery in the customer journey]
    V --> Q{Would consistent recovery require operator action?}
    Q -- Yes --> RUN[Document trigger, owner, and decision criteria]
    Q -- No --> AUTO[Define guardrails and reconciliation]
```

For every failure, answer these four questions:

1. What request or state is affected?
2. How is the failure detected?
3. What behavior should the user see while impact remains?
4. How is steady state restored without retry storms or conflicting writes?

## 5. Capacity model

For a CPU-bound service, a first estimate is:

\[
N = \left\lceil \frac{\lambda \cdot c}{u \cdot r} \right\rceil
\]

Where \(\lambda\) is requests/second, \(c\) is CPU-seconds/request, \(u\) is target utilization, and \(r\) is cores/replica. This is only a starting estimate; validate memory, connections, queueing, network, database capacity, startup time, and failure headroom with representative load tests.

## 6. Interview walkthrough

Draw the architecture, trace one successful checkout, then remove one dependency. Explain customer impact, safe response, idempotency, telemetry, and the recovery procedure. Finish with one trade-off you would validate using a load test or game day.

Related material: [source diagrams](../read.html?path=resources/source-materials/visuals/README.md), [original system design questions](../read.html?path=archive/historical/phase-1-foundations-and-core-batches/06-system-design-batch-1/README.md), [capacity study set](../read.html?path=archive/supplemental-practice/16-capacity-reliability-leadership/README.md).

## Senior architect interview questions

Use these as whiteboard prompts. Clarify constraints before drawing, mark trust and consistency boundaries, then identify the first bottleneck and a failure response.

1. **Design checkout for a flash sale with ten times normal traffic and strict payment correctness. What do you draw first?**

   Clarify arrival rate, inventory oversell tolerance, payment idempotency, latency objective, and regional scope. Draw edge/rate limit, stateless API, durable order state, inventory reservation, payment provider, outbox/event stream, and asynchronous fulfillment. Explain reservation expiry, duplicate requests, queue backpressure, and how you shed optional work while preserving correctness-critical writes.

2. **A downstream payment provider times out after your request was sent. How do you avoid charging twice?**

   Use a stable idempotency key and durable operation state; a timeout means outcome unknown, not necessarily failed. Query/reconcile provider status before retrying a non-idempotent action. Bound retries with deadlines and jitter, use a circuit breaker for sustained failure, and expose a reconciliation queue and operator workflow.

3. **How would you evolve this single-region service into active-active multi-region?**

   Start with the business RTO/RPO and data ownership. Keep writes single-owner per entity or define conflict resolution explicitly; asynchronous replication can lose acknowledged writes. Route around a region only after health and data-promotion policy agree. Cover global uniqueness, idempotency, replication lag, stale reads, failback, and tested split-brain fencing.

4. **Traffic is healthy at the load balancer, but checkout latency has doubled. How do you find the bottleneck?**

   Follow a request trace across queue time, application work, database calls, and external dependencies. Compare latency percentiles and saturation by tier, inspect connection pools and lock waits, and verify a recent change. State one falsifiable hypothesis, run a low-risk mitigation, and measure user-facing SLI recovery before declaring success.

## Quick self-check

<details>
<summary>The payment provider times out after receiving an authorization request. How does checkout avoid a duplicate charge?</summary>

Do not treat a timeout as a decline. Persist a pending/reconciliation state, retry with the provider's idempotency key where supported, and query or reconcile the provider result before creating another authorization. Return a stable order reference and make customer retries idempotent. State which data is authoritative and how an operator resolves an ambiguous outcome.

</details>
