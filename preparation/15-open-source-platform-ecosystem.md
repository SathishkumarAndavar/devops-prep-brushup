# Open-source platform engineering: tools, trust, and operating trade-offs

Use this as a map of common open-source building blocks, not a list to memorize. Tool names change; the durable interview signal is whether you can explain ownership, APIs, failure modes, security boundaries, and the operational cost of each layer. Existing guides remain the deep dives for [system design](../read.html?path=preparation/03-system-design.md), [Kubernetes](../read.html?path=preparation/04-kubernetes.md), [security](../read.html?path=preparation/05-networking-security.md), [delivery](../read.html?path=preparation/06-cicd-gitops.md), and [observability](../read.html?path=preparation/07-observability-sre.md).

## Open-source platform map

| Layer | Common projects and standards | Responsibility | Interview boundary to explain |
|---|---|---|---|
| Runtime and orchestration | Kubernetes, containerd, CRI-O, Helm, Kustomize | Run containers and reconcile workload objects | Kubernetes API/control plane versus node runtime; package templating versus overlays |
| Container networking | CNI, Calico, Cilium/eBPF, CoreDNS, Gateway API, Envoy | Pod connectivity, policy, service discovery, and north-south traffic | CNI dataplane versus Service routing versus DNS versus L7 gateway |
| Infrastructure and configuration | OpenTofu, Terraform, Ansible, Packer, Crossplane | Provision cloud resources, configure hosts, build images, or expose infrastructure APIs | Desired-state owner, state/locking, reconciliation loop, and whether a tool is imperative or controller-based |
| Delivery and GitOps | Jenkins, Tekton, Argo CD, Flux, Helm, Kustomize | Validate/build artifacts, then reconcile deployment intent | CI creates and attests artifacts; CD/GitOps changes runtime state; avoid giving every controller overlapping ownership |
| Policy and identity | OPA/Gatekeeper, Kyverno, SPIFFE/SPIRE, Vault/OpenBao | Admission and runtime policy, workload identity, and secret management | Authentication versus authorization; admission-time checks versus runtime detection; policy failure behavior |
| Software supply chain | Syft, Trivy, Grype, Cosign/Sigstore, SLSA, in-toto, SPDX/CycloneDX | Inventory components, find known issues, sign artifacts, and describe how builds were made | A scan is not provenance; an SBOM is inventory, not proof of trust; verify exact image digest and signer identity |
| Observability | Prometheus, Alertmanager, OpenTelemetry, Grafana, Loki, Tempo/Jaeger | Collect metrics, traces, logs, and route alerts | Instrumentation/collection versus storage/query versus alert routing; cardinality, sampling, retention, and data ownership |
| Runtime and host security | Falco, eBPF-based sensors, Linux audit and seccomp | Detect or constrain suspicious runtime behavior | Detection is not prevention; define signal, response, false-positive handling, and evidence retention |
| Developer experience | Backstage and internal platform APIs | Catalog services and expose approved workflows | Portal is a user interface; reliable APIs, templates, ownership, and automation form the platform |

These projects are examples, not interchangeable products. Pick the smallest set that covers an explicit requirement. For each component, name its controller/agent, state store, API, credentials, upgrade owner, and behavior when it is unavailable.

## Reference architecture: source change to observed workload

```mermaid
flowchart LR
    DEV[Developer change] --> SCM[Git review and protected branch]
    SCM --> CI[CI runner: tests, build, dependency checks]
    CI --> SBOM[SBOM + provenance + signature]
    SBOM --> REG[(OCI registry: immutable digest)]
    SCM --> CONFIG[Reviewed deployment config]
    CONFIG --> GITOPS[Argo CD or Flux controller]
    REG --> VERIFY[Admission: digest, signature, policy]
    GITOPS --> APPLY[Apply desired state]
    VERIFY --> APPLY
    APPLY --> K8S[Kubernetes API and controllers]
    K8S --> NET[CNI, DNS, gateway, workload identity]
    NET --> APP[Application and dependencies]
    APP --> OTEL[OpenTelemetry instrumentation / collector]
    OTEL --> BACK[Metrics, logs, traces, alerting backends]
    BACK --> HUMAN[On-call, SLO review, incident action]
    HUMAN --> SCM
```

**Trust boundaries:** source-control approval does not make dependencies safe; CI must protect build identity and secrets; the registry must retain immutable artifacts; deployment must verify the artifact that was tested; admission policy must define fail-open/fail-closed behavior; runtime telemetry must be available during an incident. A secure control can still cause an outage if it has no availability plan or tested recovery path.

## Change-to-production sequence

```mermaid
sequenceDiagram
    autonumber
    participant Dev as Developer
    participant Git as Git / review
    participant CI as CI builder
    participant Reg as Artifact registry
    participant CD as GitOps controller
    participant API as Kubernetes API / admission
    participant Obs as Telemetry and on-call
    Dev->>Git: Submit code and deployment intent
    Git->>CI: Trigger isolated build with short-lived identity
    CI->>CI: Test, scan, create SBOM and provenance
    CI->>Reg: Push image by digest and sign/attest it
    CI-->>Git: Publish digest and build result
    Dev->>Git: Promote digest through reviewed environment config
    Git->>CD: Desired revision changes
    CD->>API: Reconcile resources using scoped credentials
    API->>API: Validate identity, policy, quota, and admission
    API-->>CD: Apply accepted objects and report health
    CD-->>Git: Report sync and health status
    Obs->>Obs: Measure rollout and user-facing SLOs
    Obs-->>Dev: Continue, pause, or revert based on guardrails
```

The registry digest connects build evidence to deployment evidence. Tags are convenient names and can move; release records and policy checks should bind to the immutable digest. GitOps reconciliation restores declared state, so emergency edits need an intentional record-and-reconcile procedure.

## Infrastructure and platform choices

### Infrastructure as code and configuration management

| Need | Typical fit | Critical questions |
|---|---|---|
| Provision cloud APIs from reviewed desired configuration | OpenTofu/Terraform or a provider-native IaC tool | Where is state stored and locked? Who can read secrets in state? How are drift, imports, refactors, and destructive plans reviewed? |
| Configure existing hosts and software packages | Ansible or another configuration-management system | Is the operation idempotent? How are inventory, privilege escalation, partial failure, and serial rollout handled? |
| Bake immutable machine images | Packer or image-builder workflows | Are package sources pinned, image provenance recorded, and rebuilds repeatable? |
| Offer cloud resources through Kubernetes APIs | Crossplane or provider configuration controllers | Who owns the composed resource, credentials, deletion policy, reconciliation retries, and finalizers? |
| Offer a paved path to internal teams | Backstage plus platform APIs/templates | Does the workflow enforce standards and remain self-service, or only add a portal in front of manual tickets? |

Remote state should have access control, encryption, backup/recovery, and concurrency protection. Plans are review artifacts, not guarantees that the world will remain unchanged until apply. Import existing resources deliberately, inspect generated plans, and preserve a tested recovery path before state migrations.

### Kubernetes networking and policy layers

```mermaid
flowchart TD
    POD[Pod creates request] --> DNS[CoreDNS resolves service name]
    DNS --> SVC[Kubernetes Service selects endpoint]
    SVC --> CNI[CNI dataplane routes and enforces L3/L4 policy]
    CNI --> GATEWAY[Gateway / ingress / Envoy handles L7 route]
    GATEWAY --> DEST[Destination workload]
    ADMIT[Admission policy: OPA/Gatekeeper or Kyverno] -. accepts or denies object .-> API[Kubernetes API]
    API --> POD
    NODE[Node runtime: containerd or CRI-O] --> POD
    OBS[eBPF / Hubble / runtime telemetry] -. observe flows and behavior .-> CNI
    OBS -. signals .-> SRE[Logs, metrics, alerts, incident response]
```

The Kubernetes API stores desired objects; controllers make observed state converge. The CRI connects kubelet to a container runtime, while CNI concerns Pod networking. CoreDNS resolves names, Services provide stable service endpoints, a Gateway/Ingress handles HTTP routing, and NetworkPolicy narrows allowed flows when the chosen CNI enforces it. These layers solve different problems; a successful DNS lookup does not prove the packet route, policy, TLS, or application is healthy.

## Security controls across the software supply chain

| Stage | Useful open-source controls | Evidence to retain |
|---|---|---|
| Source | Protected branches, code review, secret scanning, dependency pinning | Commit, approvals, dependency lockfiles, scan findings |
| Build | Isolated ephemeral runners, least-privilege identity, restricted secrets | Builder identity, workflow revision, build logs and inputs |
| Inventory and test | Unit/integration tests, SAST, dependency/image scanning, SBOM generation | Test results, SBOM format/version, scanner/database timestamp, exceptions |
| Artifact | Immutable digest, signature, provenance attestation | Digest, signer identity/issuer, provenance and build dependencies |
| Deploy | Admission verification, namespace policy, workload identity, network policy | Policy decision, deployed digest, service account and relevant configuration |
| Runtime | Patch response, Falco/audit signals, telemetry, incident workflow | Alert context, affected digest, timeline, containment and recovery evidence |

**Do not turn scanners into a single severity gate.** Prioritize exploitability, reachability, exposure, compensating controls, vendor advisories, and business impact; record exception owner and expiry. Rebuild and verify a fixed artifact instead of treating a scanner result as proof that the running workload changed.

**Policy-engine choice:** OPA/Gatekeeper provides policy-as-code with constraints and templates; Kyverno expresses Kubernetes policies as Kubernetes-native resources and also provides mutation, generation, and image verification capabilities. Compare authoring skills, policy lifecycle, audit/reporting, webhook availability, exception governance, and failure mode. Avoid running overlapping admission policies without clear ownership and conflict tests.

## Interview questions: system and platform architecture

1. **Your company has 40 teams and each team deploys Kubernetes differently. What would you centralize, and what would you leave to teams?**

   Centralize secure defaults, cluster lifecycle, identity boundaries, network baselines, observability contracts, and reusable delivery APIs. Keep workload-specific scaling, release cadence, and service-level decisions with teams within those guardrails. Offer a paved path with measured adoption and an exception process; a platform is successful when it reduces cognitive load without becoming a ticket queue or a single failure bottleneck.

2. **How do you decide whether a capability belongs in the application, a shared platform, or an open-source controller?**

   Identify the invariant, required latency/availability, state ownership, and blast radius. Put domain correctness in the service; put repeated cross-team capabilities behind stable platform APIs; use a controller when reconciliation and Kubernetes integration are real requirements. Consider support/upgrade burden, failure coupling, and the cost of operating another control plane.

3. **A team proposes 20 microservices for a product that has one small team. How do you challenge the design?**

   Ask for independent scaling, release, security, and ownership boundaries that justify service separation. Compare the expected deployment independence with network failure modes, data consistency, observability, and on-call burden. A modular monolith can preserve boundaries without introducing distributed transactions and many operational units; revisit decomposition when team and workload evidence changes.

4. **How do you prevent two platform controllers from fighting over the same Kubernetes fields?**

   Define one owner for each object/field set, use field ownership/server-side apply intentionally, and document controller reconciliation boundaries. Inspect managed fields and reconciliation events, test drift and deletion behavior, and avoid both GitOps and a second operator continuously overwriting the same configuration.

5. **Your platform team wants to standardize on one open-source project per category. What selection method do you use?**

   Set functional and nonfunctional requirements, security and maintenance expectations, interoperability needs, migration cost, operational skills, and exit path. Run a bounded proof of concept with failure and upgrade tests; compare total ownership cost rather than popularity or feature count. Record the decision, version baseline, support model, and conditions for reconsideration.

6. **When would you expose infrastructure through Crossplane instead of having each team run Terraform/OpenTofu?**

   Use Crossplane when teams need Kubernetes-native APIs, continuous reconciliation, and a platform-owned composition that hides unsafe infrastructure details. Use Terraform/OpenTofu when a plan/apply workflow, broader provider ecosystem, and explicit reviewed changes fit the operating model. Compare state and credential ownership, drift handling, deletion/finalizer behavior, controller availability, and how teams debug failed reconciliation; neither tool removes the need for governance.

7. **When do you choose Helm, Kustomize, or plain manifests for a platform template?**

   Compare packaging/reuse needs, environment overlays, templating complexity, reviewability, and ownership. Helm packages versioned charts with values and lifecycle semantics; Kustomize composes declarative patches/overlays; plain manifests can be clearest for a small stable set. Render and validate the exact output, test upgrades and rollback, and avoid turning configuration into an unreviewable template language.

## Interview questions: infrastructure and Kubernetes

1. **Terraform/OpenTofu reports that a production database will be replaced after a refactor. What do you do before applying?**

   Stop and inspect the full plan, resource address changes, provider schema, lifecycle settings, and state ownership. Use a declarative move/refactor or carefully reviewed import/state operation when identity is unchanged; back up and lock state, then verify a no-op or expected plan. Never use routine targeting or manual state edits as a shortcut around understanding the proposed replacement.

2. **A manually created cloud resource must become managed by IaC. How do you adopt it safely?**

   Identify owner, dependencies, mutable settings, and import identifier. Write matching resource configuration, import in a reviewed plan/apply workflow, then inspect the resulting plan for unexpected changes and add missing dependencies/outputs. Test state backup and recovery; import records an object but does not infer intent or relationships.

3. **A team wants to use Ansible on every server at boot and Terraform every minute to fix drift. What risks do you raise?**

   Separate provisioning from configuration ownership and set an intentional reconciliation cadence. Repeated provisioning can create API load and obscure changes; configuration at boot can fail on unavailable package sources or create non-repeatable instances. Make operations idempotent, observable, bounded, and safe to retry; use image baking or a configuration controller where that fits better.

4. **How would you compare Cilium and Calico for a production Kubernetes network?**

   Compare required CNI modes, cloud integration, policy model, routing/overlay needs, observability, encryption, performance at target scale, kernel/OS constraints, and support skills. Test network policy semantics, MTU, kube-proxy replacement if relevant, upgrade/rollback, and failure behavior. Do not assume eBPF is automatically faster or that features work identically in every managed cluster.

5. **A NetworkPolicy is present but Pods still communicate. How do you find out why?**

   Verify the installed CNI enforces policy, selectors match labels/namespaces, policy direction and default-deny rules are correct, and another policy does not allow traffic. Check host-network and non-Pod paths, DNS exceptions, and provider-specific implementation. Prove enforcement with controlled connectivity tests and flow visibility rather than trusting YAML presence.

## Interview questions: security and software supply chain

1. **A critical vulnerability is found in a library, but your production image scan shows no finding. Can you declare the service safe?**

   No. Verify scanner coverage, package inventory/SBOM, image digest, vulnerability database freshness, language package detection, and whether the vulnerable code is present/reachable. Cross-check vendor advisories and exploitability, identify affected running workloads, mitigate exposure, and track a fixed rebuild or an evidence-backed exception with expiry.

2. **What is the difference between an SBOM, a signature, and build provenance?**

   An SBOM inventories components; a signature binds an identity/key to an artifact or attestation; provenance describes how an artifact was built, including builder and inputs. None alone proves code is vulnerability-free. Verify the artifact digest, trusted signer/builder policy, provenance claims, and the consumer's allowed source/revision.

3. **A build job needs production deployment privileges and can run pull-request code. How do you redesign it?**

   Separate untrusted validation from privileged release jobs. Use short-lived federated identities, branch/environment protection, narrow per-environment roles, isolated ephemeral runners, and approvals for production promotion. Do not expose deployment secrets to forked or user-controlled code; audit token permissions and test whether a modified workflow can exfiltrate credentials.

4. **Should admission reject every image when the signature service or registry is unavailable?**

   Decide by workload risk and fail-open/fail-closed consequences. For new or privileged deployments, fail-closed may be appropriate if signing evidence is mandatory; protect availability with local verification/cache design, redundant dependencies, alerting, and a documented break-glass path. For existing traffic, admission does not normally evict already-running Pods, so plan separately for runtime and recovery behavior.

5. **A secret is found in a Git commit and then deleted in a follow-up commit. Is the incident resolved?**

   Treat the credential as compromised: revoke/rotate it, inspect access logs and downstream use, remove copies from build artifacts/caches where feasible, and establish whether history/forks mirrored it. Search for related credentials and reduce lifetime/scope. Add secret scanning and prevention controls, then document the exposure window and verified containment.

6. **How would you use Kyverno or Gatekeeper without blocking every deployment during a policy rollout?**

   Start in audit/warn mode where supported, measure violations, assign owners, and fix or time-bound exceptions. Test matching scope, webhook availability, API upgrades, latency, and failure policy in a representative cluster. Enforce gradually by namespace/risk tier and alert on policy-controller health; do not make an untested global deny rule the first production rollout.

7. **How would you issue and rotate database credentials for short-lived Kubernetes workloads?**

   Prefer workload identity to authenticate the Pod, then retrieve short-lived or dynamic credentials from a secret manager such as Vault/OpenBao. Scope credentials to the service and database role, set lease/rotation behavior, avoid logging values, and define what happens when the secret service is unavailable. Test rotation with live connections and revoke access after workload termination; a Kubernetes Secret alone does not solve credential lifecycle.

8. **Falco reports an unexpected shell inside a production container. What is your response?**

   Preserve alert context (container digest, Pod identity, node, syscall/event, process ancestry, and timestamp), assess blast radius, and contain using the approved workload/node procedure. Correlate with Kubernetes audit events, image provenance, and application logs; do not delete evidence before collection. Tune the rule only after confirming whether this was expected behavior, a compromised image, or an instrumentation false positive.

## Interview questions: CI/CD and GitOps

1. **When should CI deploy directly, and when should a GitOps controller reconcile the cluster?**

   CI should build/test and publish an immutable artifact; a GitOps controller is useful when declarative desired state, drift visibility, and pull-based credentials improve the operating model. Avoid both systems independently applying the same manifests. Define promotion approvals, secret delivery, controller permissions, reconciliation health, and emergency change handling.

2. **Argo CD reports Synced, but the application is unhealthy. What does that tell you?**

   Sync status means desired resources were applied or match the tracked revision; it is not proof of user-facing health. Inspect resource health, rollout conditions, service endpoints, telemetry, and business SLIs. Use health gates and progressive exposure; do not advance solely on successful API writes.

3. **A GitOps prune would delete a namespace or database. How do you make deletion safe?**

   Identify ownership and dependency order; protect critical resources with explicit prune/delete controls or approval, backup, and retention policy. Preview the diff, require an authorized approval for destructive changes, and test recovery. Garbage collection is useful but can amplify a mistaken source deletion quickly.

4. **A release needs a database migration and application change. How do you prevent a GitOps rollback from breaking data?**

   Use backward-compatible expand-and-contract changes, separate destructive cleanup into a later release, and define migration ownership and completion signals. Rollback application code only while it remains compatible with the new schema; reconcile desired state and handle one-way data changes with an explicit restore/replay plan.

5. **What does “build once, promote many” mean in practice?**

   Build one artifact, identify it by immutable digest, and promote that same digest through environments. Bind tests, SBOM, signature, provenance, and deployment records to the digest. Environment-specific configuration is reviewed separately; rebuilding per environment breaks the evidence chain and can change what was tested.

6. **A self-hosted CI runner was compromised. What do you rotate, investigate, and change first?**

   Revoke runner and cloud credentials, signing access, registry tokens, and active sessions; quarantine the runner and preserve logs/images. Identify which repositories, artifacts, secrets, and deployment environments the runner could reach. Rebuild from a known image, use ephemeral isolated runners, split untrusted PR workloads from privileged release jobs, and verify artifact provenance before redeploying.

## Interview questions: observability and operations

1. **Why would you use OpenTelemetry Collector instead of sending telemetry directly from every service to each backend?**

   A collector can centralize batching, retry, filtering, enrichment, routing, and protocol translation while reducing vendor coupling in application code. It also adds another tier that can drop or delay data; size queues/memory, protect sensitive attributes, monitor exporter failures, and decide what should happen when collectors are unavailable.

2. **A Prometheus deployment becomes unstable after a team adds user ID as a metric label. Why does this happen?**

   Every distinct label set creates time series; unbounded identity values can explode cardinality, memory, ingestion, and query cost. Remove high-cardinality dimensions from metrics and use traces/logs for request-level identifiers. Add cardinality review, series limits/alerts, and measure impact before and after the change.

3. **When would you use metrics, logs, and traces for the same incident?**

   Metrics show aggregate trends and alertable symptoms, logs provide event detail, and traces show a request's path and latency across dependencies. Correlate them with stable service/resource attributes and trace IDs; avoid high-cardinality metrics and uncontrolled sensitive data in logs. Sampling and retention should reflect investigation and compliance needs.

4. **A telemetry pipeline is saturated during an outage. What do you preserve first?**

   Preserve signals needed to understand customer impact and restore service: golden SLIs, key dependency latency/error, deployment version, and incident events. Apply bounded queues, backpressure, and sampling with an explicit priority policy; never let telemetry exhaust application resources. Track dropped data and restore richer collection after stabilization.

5. **Several teams send telemetry through one OpenTelemetry Collector tier. How do you avoid a shared observability outage?**

   Define tenant/resource attribution, pipeline isolation, memory limits, queue/retry bounds, backpressure behavior, and exporter-failure alerts. Use horizontal scaling and appropriate receiver/exporter topology while checking duplicate delivery, tail-sampling state, and data residency. Load-test bursts and backend outages; telemetry buffering must not grow without bound or starve application nodes.

## Practical review checklist

- Draw the data path and the control path separately; identify which components are in the request critical path.
- For every controller, record desired-state source, reconciliation interval, credentials, state, retry/backoff, deletion behavior, and ownership boundary.
- For every security control, define prevention/detection, failure mode, exception owner, audit evidence, and recovery procedure.
- For every release, connect source commit → build identity → artifact digest → attestation → deployment revision → runtime health.
- For every open-source dependency, record version policy, vulnerability response, upgrade tests, project maintenance signals, and an exit/migration path.

## Primary project documentation

- [Kubernetes cluster architecture](https://kubernetes.io/docs/concepts/architecture/) and [Kubernetes concepts](https://kubernetes.io/docs/concepts/).
- [Terraform plan](https://developer.hashicorp.com/terraform/cli/commands/plan), [state](https://developer.hashicorp.com/terraform/cli/state), and [configuration-driven import](https://developer.hashicorp.com/terraform/language/import/single-resource).
- [OpenTofu state locking](https://opentofu.org/docs/language/state/locking/) and [state encryption](https://opentofu.org/docs/language/state/encryption/).
- [Argo CD automated sync](https://argo-cd.readthedocs.io/en/stable/user-guide/auto_sync/) and [sync safety options](https://argo-cd.readthedocs.io/en/stable/user-guide/sync-options/).
- [Flux Kustomization reconciliation](https://fluxcd.io/flux/components/kustomize/kustomizations/).
- [Prometheus instrumentation practices](https://prometheus.io/docs/practices/instrumentation/) and [alerting rules](https://prometheus.io/docs/prometheus/latest/configuration/alerting_rules/).
- [Cilium networking and policy](https://docs.cilium.io/en/stable/network/kubernetes/policy/), [OPA Gatekeeper](https://open-policy-agent.github.io/gatekeeper/website/docs/howto/), and [Kyverno image verification](https://kyverno.io/docs/policy-types/image-validating-policy/).
- [OWASP Top 10:2025](https://top10.owasp.org/2025/0x00_2025-Introduction/), [SLSA provenance](https://slsa.dev/spec/v1.2/provenance), and [Sigstore Cosign verification](https://docs.sigstore.dev/cosign/verifying/verify/).

Project behavior and release details evolve. Use the linked official documentation for version-specific syntax and support guarantees; this guide focuses on stable interview concepts and operational trade-offs.
