# Production request path: architecture, sequence, and incident flow

> **Supplemental reference.** These diagrams describe a common resilient web service. They are not source-PDF diagrams and should be adapted to the actual system, security boundaries, and service-level objectives.

## 1. Reference architecture

```mermaid
flowchart LR
    U[Client] --> DNS[DNS]
    DNS --> EDGE[CDN / WAF]
    EDGE --> LB[Regional load balancer]
    LB --> ING[Ingress / API gateway]
    subgraph K8S[Kubernetes cluster across zones]
      ING --> SVC[ClusterIP service]
      SVC --> API1[API pod]
      SVC --> API2[API pod]
      DEP[Deployment / ReplicaSet] -. manages .-> API1
      DEP -. manages .-> API2
      API1 --> CACHE[(Cache)]
      API2 --> CACHE
      API1 --> DBPROXY[DB connection pool]
      API2 --> DBPROXY
    end
    DBPROXY --> DB[(Primary database)]
    DB --> REPL[(Standby / replicas)]
    API1 -. telemetry .-> OTEL[OpenTelemetry collector]
    API2 -. telemetry .-> OTEL
    ING -. access logs .-> OTEL
    OTEL --> OBS[Metrics / logs / traces backend]
    OBS --> ALERT[Alerting / on-call]
    HPA[HPA / autoscaler] -. adjusts replicas .-> DEP
```

### Responsibilities and important boundaries

| Layer | Responsibility | Failure or design detail to verify |
|---|---|---|
| DNS and edge | Resolve the service, filter abusive traffic, cache eligible responses, and terminate or pass TLS | DNS TTL affects failover; WAF/CDN policy must preserve required headers and avoid caching personalized responses |
| Regional load balancer | Distribute traffic across healthy ingress endpoints | Health checks must represent usable capacity; cross-zone behavior and connection draining matter |
| Ingress / gateway | Route by host/path, enforce request limits, and apply edge authentication policies | Set timeouts deliberately; avoid retrying non-idempotent requests without an idempotency design |
| Service and pods | Provide stable discovery for replaceable application instances | Readiness controls endpoint eligibility; liveness should detect a stuck process, not transient dependency outages |
| Cache | Reduce repeated reads and protect slower stores | Define TTL, invalidation, stampede protection, and behavior when cache is unavailable |
| Connection pool and database | Bound concurrent work and persist authoritative state | Pool limits must fit database connection capacity; use transactions, query timeouts, and tested failover |
| Telemetry path | Carry metrics, logs, and traces to observability systems | Avoid secrets and high-cardinality labels; applications should remain available if telemetry export is degraded |
| Scaling controls | Add/remove replicas in response to demand | Include startup time, scheduling capacity, quotas, and downstream capacity in scale decisions |

**Traffic path:** client → edge → load balancer → gateway → service → ready pod → dependency → response.

**Telemetry path:** gateway/application → collector → observability backend → alert → responder. Keep it separate from the request's critical dependency path wherever practical.

## 2. Request sequence and failure behavior

```mermaid
sequenceDiagram
    autonumber
    participant C as Client
    participant E as Edge / WAF
    participant G as Gateway
    participant S as Kubernetes Service
    participant A as API pod
    participant K as Cache
    participant D as Database
    participant T as Telemetry collector

    C->>E: HTTPS request + trace context
    E->>G: Forward allowed request
    G->>S: Route after policy and rate checks
    S->>A: Select a ready endpoint
    A->>K: Read by key
    alt Cache hit
        K-->>A: Cached value
    else Cache miss
        K-->>A: Miss
        A->>D: Bounded query with deadline
        D-->>A: Result
        A->>K: Store with TTL (when safe)
    end
    A-)T: Emit span, metrics, and structured log
    A-->>S: Response
    S-->>G: Response
    G-->>E: Response + status
    E-->>C: HTTPS response

    opt Dependency timeout or overload
        D--xA: Timeout / connection failure
        A->>A: Stop retries at deadline, classify error
        A-->>G: Controlled error or fallback
        G-->>C: Bounded response, do not amplify retries
        A-)T: Record dependency error and latency
    end
```

### Sequence invariants

1. **Propagate one request deadline.** Each hop gets only the remaining budget; nested timeouts should be shorter than the caller's timeout.
2. **Bound concurrency and retries.** Use connection pools, queue limits, retry budgets, exponential backoff with jitter, and circuit breaking where appropriate. Retries are additional load.
3. **Preserve request identity.** Pass trace context and a stable request or idempotency key where duplicate writes are possible.
4. **Keep telemetry safe.** Record route templates and bounded dimensions, not raw secrets or unbounded user identifiers.
5. **Return explicit outcomes.** Distinguish validation failures, dependency timeouts, overload rejection, and unexpected server errors.

## 3. Incident decision flow

```mermaid
flowchart TD
    START([Alert or customer report]) --> IMPACT[Confirm user impact, scope, and start time]
    IMPACT --> SEV{Is an SLO or critical journey at risk?}
    SEV -- Yes --> MITIGATE[Declare incident, assign lead, communicate, reduce impact]
    SEV -- No --> TRIAGE[Open focused investigation and preserve evidence]
    MITIGATE --> SIGNALS[Compare latency, traffic, errors, saturation, and traces]
    TRIAGE --> SIGNALS
    SIGNALS --> EDGE{Edge or routing symptoms?}
    EDGE -- Yes --> EDGECHECK[Check DNS, TLS, WAF, LB health, ingress routes]
    EDGE -- No --> APP{Application saturation or recent change?}
    APP -- Yes --> APPCHECK[Check rollout, pod readiness, CPU throttling, memory, queues]
    APP -- No --> DEP{Dependency latency or errors?}
    DEP -- Yes --> DEPCHECK[Check cache, DB pool, query latency, quotas, downstream health]
    DEP -- No --> PATH[Check network, node, zone, storage, and telemetry gaps]
    EDGECHECK --> HYPOTHESIS[Form one testable hypothesis]
    APPCHECK --> HYPOTHESIS
    DEPCHECK --> HYPOTHESIS
    PATH --> HYPOTHESIS
    HYPOTHESIS --> ACTION[Choose smallest safe mitigation, record expected effect]
    ACTION --> VERIFY{Did user-facing signals recover?}
    VERIFY -- No --> SIGNALS
    VERIFY -- Yes --> STABLE[Watch through a representative period, avoid premature closure]
    STABLE --> CLOSE[Communicate resolution, timeline, and follow-up owners]
    CLOSE --> LEARN[Review causes and improve prevention, detection, and recovery]
```

### Triage order

| Check | Signals | Useful comparison |
|---|---|---|
| Impact | SLI/SLO burn, affected journeys, regions, tenants, status codes | Current window vs baseline and unaffected regions |
| Traffic | Request rate, concurrency, payload size, queue ingress | Expected demand vs sudden or skewed demand |
| Latency | p50, p95, p99 and trace span duration | Endpoint and dependency spans; avoid averages alone |
| Errors | Rate and type: 4xx, 5xx, timeout, retry, throttling | Before/after deployment and by dependency |
| Saturation | CPU throttling, memory pressure, queue depth, pool waits, disk/network pressure | Per pod/node/shard, not only fleet averages |
| Change history | Deployments, config, certificates, traffic policy, schema, provider events | Align timestamps with symptom onset |

## 4. Design review checklist

- **Availability:** Name failure domains and prove the surviving capacity can carry expected peak demand.
- **Latency:** Define end-to-end and per-dependency deadlines from the user journey's latency objective.
- **Overload:** Specify admission control, queue limits, load shedding, and graceful degradation.
- **Data:** State consistency expectations, backup/restore objectives, replication lag tolerance, and tested recovery steps.
- **Security:** Mark trust boundaries; define identity, authorization, TLS/mTLS, secret handling, and audit needs.
- **Operations:** Identify owner, dashboard, actionable alerts, runbook, rollback path, and game-day scenario.
- **Cost:** Tie replicas, retention, cross-zone/region traffic, and standby capacity to an explicit reliability target.

## 5. How to use these diagrams in an interview

1. Start with requirements: users, peak load, latency/error objectives, data guarantees, regions, and budget.
2. Draw the request path and mark trust boundaries and failure domains.
3. Walk one successful request, then one timeout or zone failure.
4. Explain observability and the first signals you would inspect during an incident.
5. State trade-offs and the assumptions that need a load test, failure test, or product decision.
