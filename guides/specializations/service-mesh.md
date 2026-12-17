# Service mesh specialist guide

[← Specialist topic map](../10-specializations.md#choose-a-specialist-route)

## Service mesh: Istio and Envoy

Explain the control plane's configuration/certificate role and Envoy's data-plane proxy role. Discuss identity, mTLS, traffic policy, telemetry, retries/timeouts, and the added operational cost. A mesh does not remove the need for application deadlines, bounded retries, and dependency-aware design.

```mermaid
sequenceDiagram
    autonumber
    participant A as Service A
    participant EA as Envoy A
    participant EB as Envoy B
    participant B as Service B
    participant CP as Mesh control plane
    CP-->>EA: Route, policy, and workload certificate
    CP-->>EB: Route, policy, and workload certificate
    A->>EA: Local outbound request + deadline
    EA->>EA: Select route, apply bounded timeout/retry policy
    EA->>EB: mTLS request with workload identity
    EB->>EB: Validate identity and authorization policy
    EB->>B: Forward accepted request
    B-->>EB: Response
    EB-->>EA: Response + telemetry
    EA-->>A: Response, record latency and outcome
```

The control plane distributes configuration and certificates; Envoy proxies carry the request data path. Retries at both the application and mesh layers multiply load, so assign one retry owner, propagate an end-to-end deadline, and retry only operations that are safe to repeat.

Reference: [Istio and Envoy bank](../../read.html?path=archive/historical/phase-3-advanced-specializations-and-resume/20-istio-envoy-service-mesh/README.md), [source mesh diagram](../../resources/source-materials/visuals/istio-service-mesh-p08.jpg).
