# Service mesh: core interview question

## Q336. What does a service mesh provide, and what does it not replace?

**Answer**

A service mesh commonly provides service-to-service traffic management, identity-based mTLS, policy, and telemetry through a control plane and data-plane proxies. It does not replace application authorization, network boundaries, or service reliability practices. Account for proxy resource overhead, certificate and policy lifecycle, control-plane failure behavior, and gradual rollout; adopt it only when these shared capabilities justify the complexity.

**Reference:** [Istio service mesh concepts](https://istio.io/latest/docs/ops/deployment/architecture/).

## Q371. What does Istio mTLS `PERMISSIVE` mode allow, and how do you migrate to `STRICT`?

**Answer**

Istio `PERMISSIVE` mode accepts both mutual-TLS and plaintext traffic for a workload, which can support a staged migration but does not guarantee that every connection is encrypted or authenticated. First inventory participating workloads and non-mesh clients, enable sidecars and identity, observe which callers still use plaintext, and resolve unsupported paths. Then apply `STRICT` at an appropriate workload or namespace scope, verify authorization policies and health, and monitor rejected connections. Use `STRICT` as the intended steady state where mesh mTLS is required; `PERMISSIVE` is not a substitute for an explicit migration plan.

**Reference:** [Istio mTLS migration](https://istio.io/latest/docs/tasks/security/authentication/mtls-migration/).

## Q393. How do Istio and Anthos Service Mesh relate?

**Answer**

Istio is the open-source service-mesh project and API ecosystem. Anthos Service Mesh was Google's managed/distributed offering built around Istio; Google Cloud's current product documentation uses the name Cloud Service Mesh and covers continuing Anthos Service Mesh customers. They are related implementations, not separate wire protocols. Compare the supported control-plane mode, APIs, upgrade ownership, feature/version support, telemetry integration, and operational responsibilities rather than assuming every upstream Istio feature is available identically in every managed mode.

Keep the service mesh as its own topic: understand the shared data-plane/control-plane concepts first, then distinguish upstream Istio operation from Google's managed Cloud/Anthos Service Mesh model.

**References:** [Istio architecture](https://istio.io/latest/docs/ops/deployment/architecture/) and [Google Cloud Service Mesh overview](https://cloud.google.com/service-mesh/docs/overview).

## Q394. How does service discovery work in Kubernetes with Istio or Cloud Service Mesh?

**Answer**

Kubernetes Services and DNS provide stable service names and virtual addresses; EndpointSlices track the ready backend endpoints. Istio's control plane watches service and endpoint state and distributes routing/endpoint configuration to Envoy proxies through xDS, so proxies can load-balance to current endpoints. The mesh augments traffic handling and discovery; it does not remove Kubernetes service naming, DNS, endpoint readiness, or the need to debug name resolution and network reachability. Managed Cloud Service Mesh uses supported control-plane and data-plane modes with version-specific behavior.

**References:** [Istio architecture](https://istio.io/latest/docs/ops/deployment/architecture/) and [Kubernetes Services](https://kubernetes.io/docs/concepts/services-networking/service/).

## Q395. How does an Istio circuit breaker protect a service?

**Answer**

Istio configures Envoy connection-pool limits and outlier detection for a destination. Connection-pool limits bound connections, pending requests, or requests per connection; outlier detection can temporarily eject endpoints that repeatedly fail. These are local proxy controls, not a global circuit shared by all clients. Set limits from measured capacity, monitor rejections/ejections, and use bounded application deadlines and retries so retries do not amplify overload.

```yaml
apiVersion: networking.istio.io/v1
kind: DestinationRule
metadata:
  name: reviews
spec:
  host: reviews.default.svc.cluster.local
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

Verify the API against the installed Istio/Cloud Service Mesh version and ensure the values reflect backend and proxy capacity.

**Reference:** [Istio circuit breaking](https://istio.io/latest/docs/tasks/traffic-management/circuit-breaking/).

## Q396. What is Istio traffic mirroring, and what must be safe before enabling it?

**Answer**

Traffic mirroring (shadowing) sends a copy of live requests to a candidate service out of band; the mirror response is not returned to the caller. It can compare behavior before shifting live traffic, but it can also duplicate writes, leak sensitive payloads, and nearly double backend work. Mirror only to an isolated candidate with side effects disabled or idempotently contained, scrub or restrict sensitive data, and start with a small percentage while monitoring capacity.

```yaml
apiVersion: networking.istio.io/v1
kind: VirtualService
metadata:
  name: reviews
spec:
  hosts:
    - reviews.default.svc.cluster.local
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

The mirror destination must exist and be reachable in the mesh. Validate supported syntax for the installed Istio version; compare candidate telemetry separately because the mirror response does not affect the primary request.

**Reference:** [Istio traffic mirroring](https://istio.io/latest/docs/tasks/traffic-management/mirroring/).
