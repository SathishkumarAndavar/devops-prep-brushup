# Kubernetes platform: request to ready Pod

## Architecture map

```mermaid
flowchart TB
    subgraph CP[Control plane]
        API[API server: authn, authz, admission]
        ETCD[(etcd: desired and observed state)]
        CTRL[Controllers: reconcile desired state]
        SCH[Scheduler: choose a node]
        API <--> ETCD
        API --> CTRL
        API -. pending Pod watch .-> SCH
    end
    USER[kubectl / GitOps controller] --> API
    CTRL --> API
    SCH --> API
    K1[kubelet on selected node] -. watches assigned Pods and reports status .-> API
    K1 --> CRI[Container runtime]
    K1 --> CNI[CNI networking]
    K1 --> CSI[CSI storage, when requested]
    CRI --> POD[Pod containers]
    CNI --> POD
    CSI --> POD
    POD --> READY[Readiness succeeds]
    READY --> EP[EndpointSlice updated]
    CLIENT[Client traffic] --> SVC[Service / ingress]
    SVC --> EP --> POD
```

## `kubectl apply` lifecycle

1. `kubectl` sends the desired object to the API server.
2. The API server authenticates the caller, authorizes the operation, applies admission policy, validates the object, and persists accepted state in etcd.
3. A Deployment controller observes the desired replica count and creates or updates a ReplicaSet.
4. The ReplicaSet controller creates Pods. The scheduler assigns each unscheduled Pod to a node based on requests, constraints, taints/tolerations, affinity, and available capacity.
5. The selected kubelet asks the container runtime to create the Pod sandbox and containers. CNI configures networking; CSI mounts volumes when needed.
6. Startup and readiness probes determine when the workload can receive traffic. Service endpoint state follows readiness.
7. Controllers continue reconciling actual state toward the requested state. A successful API response means the object was accepted, not that the application is ready.

## Rollout diagnosis

```mermaid
flowchart TD
    A[Rollout stalled or unhealthy] --> B{Deployment condition and events?}
    B -- Image or admission error --> C[Check image reference, pull secret, policy]
    B -- Unschedulable --> D[Check requests, taints, affinity, quota, node capacity]
    B -- Container starts then exits --> E[Inspect previous logs, exit code, config, probes]
    B -- Ready but requests fail --> F[Check Service endpoints, DNS, CNI, ingress, NetworkPolicy]
    C --> G[Mitigate or roll back safely]
    D --> G
    E --> G
    F --> G
    G --> H[Verify customer-facing SLIs and observe]
```

Useful first commands: `kubectl rollout status`, `kubectl describe deployment`, `kubectl get pods -o wide`, `kubectl describe pod`, `kubectl logs --previous`, `kubectl get events --sort-by=.lastTimestamp`, and `kubectl get endpointslices`.

## Operational details interviewers probe

- **Requests and limits:** requests guide scheduling; CPU limits can throttle; memory limit breaches can trigger OOM kills.
- **Probes:** readiness controls traffic eligibility; liveness restarts a stuck process; startup probes protect slow initialization.
- **Disruption:** replica count alone does not provide availability; use spread constraints, disruption budgets, spare capacity, and dependency health.
- **Autoscaling:** HPA adjusts replicas from metrics; node autoscaling adds placement capacity. Both have lag and quota constraints.
- **Security:** least-privilege RBAC, workload identity, admission controls, image provenance, restricted Pod settings, and network policies.
- **Upgrade:** validate API deprecations, control-plane/node skew policy, add-on compatibility, surge capacity, drain behavior, and rollback limits.

Related: [Kubernetes question banks](../phase-1-foundations-and-core-batches/07-containers-kubernetes-architecture-batch-2/README.md), [operations and networking](../phase-1-foundations-and-core-batches/08-kubernetes-operations-networking-batch-3/README.md), [security](../phase-1-foundations-and-core-batches/09-kubernetes-security-batch-4/README.md), [source visual index](../source-materials/visuals/README.md).
