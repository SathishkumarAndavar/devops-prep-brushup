# Supplied PDF visual index

Images below are extracted from the supplied **775-page** PDF. Page values are its physical PDF page numbers. They do not map to the 922-page source edition referenced by the historical topic extracts.

| Physical page | Visual | Useful details to inspect | Topic links |
|---:|---|---|---|
| 3 | [E-commerce request architecture](ecommerce-request-architecture-p03.jpg) | Client, CDN, load balancer, gateway, services, queue, cache, database, telemetry | [System design](../../read.html?path=archive/historical/phase-1-foundations-and-core-batches/06-system-design-batch-1/README.md) |
| 3 | [Multi-cluster Kubernetes](multicluster-kubernetes-p03.jpg) | Cluster boundaries, ingress, service-mesh components, cross-cluster paths | [Kubernetes architecture](../../read.html?path=archive/historical/phase-1-foundations-and-core-batches/07-containers-kubernetes-architecture-batch-2/README.md) |
| 3 | [Centralized observability](centralized-observability-p03.jpg) | OpenTelemetry collection, signal-specific backends, storage, alert routing | [Observability](../../read.html?path=archive/historical/phase-2-cloud-platform-sre-and-architecture/13-observability-opentelemetry/README.md) |
| 3 | [Multi-region disaster recovery](multiregion-disaster-recovery-p03.jpg) | Global routing, regional failure domains, replication, recovery automation | [Databases and DR](../../read.html?path=archive/historical/phase-2-cloud-platform-sre-and-architecture/14-databases-distributed-systems-dr/README.md) |
| 3 | [CI/CD and GitOps](cicd-gitops-p03.jpg) | Build and delivery stages, image publication, GitOps reconciliation | [CI/CD](../../read.html?path=archive/historical/phase-2-cloud-platform-sre-and-architecture/12-cicd-gitops-release-engineering/README.md) |
| 5 | [Kubernetes control plane](kubernetes-control-plane-p05.jpg) | API server, etcd, scheduler, controllers, kubelet and runtime responsibilities | [Kubernetes architecture](../../read.html?path=archive/historical/phase-1-foundations-and-core-batches/07-containers-kubernetes-architecture-batch-2/README.md) |
| 8 | [Istio service mesh](istio-service-mesh-p08.jpg) | Sidecars, data plane traffic, control-plane configuration and certificates | [Service mesh](../../read.html?path=archive/historical/phase-3-advanced-specializations-and-resume/20-istio-envoy-service-mesh/README.md) |
| 9 | [DNS and TLS request flow](dns-tls-request-flow-p09.jpg) | Cache lookup, recursive DNS, TCP setup, TLS negotiation, HTTPS request | [Networking](../../read.html?path=archive/historical/phase-2-cloud-platform-sre-and-architecture/10-terraform-aws-gcp-networking/README.md) |
| 13 | [Observability dashboard architecture](observability-dashboard-p13.jpg) | Cluster telemetry collection, dashboards, data stores and query paths | [Observability](../../read.html?path=archive/historical/phase-2-cloud-platform-sre-and-architecture/13-observability-opentelemetry/README.md) |
| 15 | [LLM inference pipeline](llm-inference-pipeline-p15.jpg) | Request validation, model routing, GPU inference, response streaming | [AI and AIOps](../../read.html?path=archive/historical/phase-3-advanced-specializations-and-resume/17-ai-llm-aiops/README.md) |
| 29 | [Kubernetes control-plane detail](kubernetes-control-plane-detail-p29.jpg) | Reconciliation loop and communication between API, scheduler, controllers, and nodes | [Kubernetes architecture](../../read.html?path=archive/historical/phase-1-foundations-and-core-batches/07-containers-kubernetes-architecture-batch-2/README.md) |
| 32 | [Kubernetes Pod lifecycle](kubernetes-pod-lifecycle-p32.jpg) | Manifest submission, scheduling, sandbox/container startup, readiness and deletion | [Kubernetes architecture](../../read.html?path=archive/historical/phase-1-foundations-and-core-batches/07-containers-kubernetes-architecture-batch-2/README.md) |
| 40 | [KMS envelope encryption](kms-envelope-encryption-p40.jpg) | Data keys, key-encryption keys, encrypted data and decryption authorization | [Kubernetes security](../../read.html?path=archive/historical/phase-1-foundations-and-core-batches/09-kubernetes-security-batch-4/README.md) |
| 42 | [Kubernetes networking model](kubernetes-networking-model-p42.jpg) | Pod-to-Pod, Pod-to-Service, external-to-Service, and node-to-node network paths | [Kubernetes operations and networking](../../read.html?path=archive/historical/phase-1-foundations-and-core-batches/08-kubernetes-operations-networking-batch-3/README.md) |
| 46 | [TLS handshake sequence](tls-handshake-sequence-p46.jpg) | Certificate exchange, verification, session establishment and application data | [Networking](../../read.html?path=archive/historical/phase-2-cloud-platform-sre-and-architecture/10-terraform-aws-gcp-networking/README.md) |
| 81 | [Kubernetes production architecture](kubernetes-production-architecture-p81.jpg) | Control-plane and worker boundaries, ingress, workloads and Helm delivery | [Kubernetes operations](../../read.html?path=archive/historical/phase-1-foundations-and-core-batches/08-kubernetes-operations-networking-batch-3/README.md) |
| 82 | [GCP networking](gcp-networking-p82.jpg) | Project/VPC boundaries, subnets, routing, private connectivity and cluster access | [Cloud networking](../../read.html?path=archive/historical/phase-2-cloud-platform-sre-and-architecture/10-terraform-aws-gcp-networking/README.md) |
| 82 | [Secret-management architecture](secret-management-p82.jpg) | Vault, external-secrets operator, Kubernetes Secret and workload boundary | [Kubernetes security](../../read.html?path=archive/historical/phase-1-foundations-and-core-batches/09-kubernetes-security-batch-4/README.md) |
| 82 | [Highly available database architecture](ha-database-p82.jpg) | Availability zones, application tiers, primary/replica placement and recovery paths | [Databases and DR](../../read.html?path=archive/historical/phase-2-cloud-platform-sre-and-architecture/14-databases-distributed-systems-dr/README.md) |
| 82 | [AI-powered SRE architecture](aiops-architecture-p82.jpg) | Telemetry ingestion, agent/tool boundary, knowledge sources and operator approval | [AI and AIOps](../../read.html?path=archive/historical/phase-3-advanced-specializations-and-resume/17-ai-llm-aiops/README.md) |

## Reading these diagrams critically

- Trace the arrows and name the protocol, identity, and timeout at each boundary.
- Identify stateful components, ownership of writes, replication lag, and recovery behavior.
- Mark failure domains and calculate which capacity survives each failure.
- Check where secrets and sensitive telemetry cross trust boundaries.
- Treat vendor names and service configurations as examples from the source, not current recommendations.
- The source CI/CD image misspells “Continuous.” The source image is retained unchanged; the correct spelling is used in this index.

For clean editable reference flows, use the [supplemental request-path diagrams](../../read.html?path=resources/diagrams/production-request-path.md).
