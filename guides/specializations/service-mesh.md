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

## Permissive-to-strict mTLS migration

Istio `PERMISSIVE` peer authentication accepts both mTLS and plaintext connections. It is useful as a temporary compatibility phase, not as the final posture when encryption and workload identity are required.

1. Inventory workloads, sidecar injection, gateways, and non-mesh clients.
2. Enable mesh identity and mTLS; observe which callers still use plaintext and fix unsupported paths.
3. Apply `STRICT` at workload or namespace scope in a canary, verify authorization policies and health, then expand.
4. Monitor rejected connections and keep a controlled rollback path for the migration.

Do not treat `PERMISSIVE` as proof that all connections are encrypted. For cross-mesh or external traffic, define the appropriate gateway and trust boundary rather than weakening the in-mesh policy.

## Istio and Anthos / Google Cloud Service Mesh

Istio is the open-source project and API ecosystem. Anthos Service Mesh was Google's Istio-based offering; the current Google Cloud documentation uses **Cloud Service Mesh** and includes migration/continuing-customer guidance for Anthos Service Mesh. It is the same service-mesh problem space, but not every control-plane mode or feature is identical. Compare who operates upgrades, supported APIs, data-plane mode, telemetry integration, and version compatibility.

### Service discovery

Kubernetes Service DNS provides stable names and virtual addresses; EndpointSlices track backend endpoints. Istio watches service and endpoint state and distributes endpoint/routing configuration to Envoy with xDS. Envoy can then load-balance to current healthy endpoints. The mesh complements Kubernetes DNS and readiness; it does not make DNS, network policy, or endpoint health irrelevant.

```mermaid
flowchart LR
    CLIENT[Application request to service DNS name] --> DNS[Kubernetes DNS / Service]
    DNS --> SIDECAR[Source Envoy]
    CONTROL[Istio or managed mesh control plane] -->|xDS: clusters and endpoints| SIDECAR
    CONTROL -->|xDS: listener/route/endpoint config| DEST[Destination Envoy]
    SIDECAR --> DEST
    DEST --> POD[Ready destination Pod]
    API[Kubernetes Service and EndpointSlice] --> CONTROL
```

### Circuit breaking and outlier detection

Istio configures Envoy connection-pool limits, pending-request limits, and outlier detection with a `DestinationRule`. Connection limits reject or queue excess work at the proxy; outlier detection temporarily ejects repeatedly failing endpoints. These are local proxy controls, not one globally shared circuit. Size limits from backend capacity, monitor rejection/ejection signals, and avoid retry policies that multiply overload.

```yaml
trafficPolicy:
  connectionPool:
    tcp:
      maxConnections: 100
    http:
      http1MaxPendingRequests: 50
      maxRequestsPerConnection: 10
  outlierDetection:
    consecutive5xxErrors: 5
    interval: 10s
    baseEjectionTime: 30s
    maxEjectionPercent: 50
```

### Traffic mirroring (shadowing)

Mirroring copies a configured portion of requests to a candidate while the primary response remains authoritative. It is useful for compatibility or performance comparisons, but can duplicate writes, expose production payloads, and add backend load. Disable or isolate candidate side effects, restrict sensitive data, begin at a low percentage, and compare the candidate's telemetry separately.

```yaml
http:
  - route:
      - destination:
          host: reviews.default.svc.cluster.local
          subset: stable
    mirror:
      host: reviews-shadow.default.svc.cluster.local
    mirrorPercentage:
      value: 5.0
```

Use the API supported by the installed Istio/Cloud Service Mesh version and ensure the shadow destination is reachable and has sufficient capacity.

Reference: [Istio and Envoy bank](../../read.html?path=archive/historical/phase-3-advanced-specializations-and-resume/20-istio-envoy-service-mesh/README.md), [source mesh diagram](../../resources/source-materials/visuals/istio-service-mesh-p08.jpg).
