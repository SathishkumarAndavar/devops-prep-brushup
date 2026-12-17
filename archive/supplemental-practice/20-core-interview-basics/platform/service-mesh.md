# Service mesh: core interview question

## Q336. What does a service mesh provide, and what does it not replace?

**Answer**

A service mesh commonly provides service-to-service traffic management, identity-based mTLS, policy, and telemetry through a control plane and data-plane proxies. It does not replace application authorization, network boundaries, or service reliability practices. Account for proxy resource overhead, certificate and policy lifecycle, control-plane failure behavior, and gradual rollout; adopt it only when these shared capabilities justify the complexity.

**Reference:** [Istio service mesh concepts](https://istio.io/latest/docs/ops/deployment/architecture/).

## Q371. What does Istio mTLS `PERMISSIVE` mode allow, and how do you migrate to `STRICT`?

**Answer**

Istio `PERMISSIVE` mode accepts both mutual-TLS and plaintext traffic for a workload, which can support a staged migration but does not guarantee that every connection is encrypted or authenticated. First inventory participating workloads and non-mesh clients, enable sidecars and identity, observe which callers still use plaintext, and resolve unsupported paths. Then apply `STRICT` at an appropriate workload or namespace scope, verify authorization policies and health, and monitor rejected connections. Use `STRICT` as the intended steady state where mesh mTLS is required; `PERMISSIVE` is not a substitute for an explicit migration plan.

**Reference:** [Istio mTLS migration](https://istio.io/latest/docs/tasks/security/authentication/mtls-migration/).
