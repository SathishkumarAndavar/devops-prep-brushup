# Kubernetes architecture: core interview question

## Q316. What is the difference between a Pod and a Deployment?

**Answer**

A Pod is the smallest schedulable Kubernetes unit and contains one or more co-located containers that share networking and selected storage. A Deployment manages a desired number of interchangeable Pod replicas through a ReplicaSet and supports controlled rollout and rollback. Applications should normally reference a stable Service rather than a Pod IP because Pods are replaceable.

**Reference:** [Kubernetes Deployments](https://kubernetes.io/docs/concepts/workloads/controllers/deployment/).

## Q360. What are a Helm chart and a Helm release, and how do you update one safely?

**Answer**

A chart is a versioned package of Kubernetes templates and defaults; a release is an installed instance of that chart with its configuration and revision history. Review values, render manifests with `helm template`, lint the chart, then use a controlled `helm upgrade --install` workflow. Inspect history and rollback behavior, test CRD and hook implications, and ensure GitOps or another controller has one clear owner for the live resources.

**Reference:** [Helm introduction](https://helm.sh/docs/intro/using_helm/) and [Helm chart best practices](https://helm.sh/docs/chart_best_practices/).

## Q370. What happens when Kubernetes terminates a Pod, and how should an application shut down gracefully?

**Answer**

When a Pod is deleted, Kubernetes starts its termination grace period, marks its endpoints as terminating/not ready for normal new traffic, runs any `preStop` hook, then sends the container's stop signal (normally `SIGTERM`). The process should stop accepting new work, drain in-flight requests, and exit before `terminationGracePeriodSeconds` expires; Kubernetes force-kills remaining processes after the grace period. The `preStop` hook consumes time from that same grace period, so avoid using it as a long sleep or as a substitute for application-level draining.

```yaml
spec:
  terminationGracePeriodSeconds: 45
  containers:
    - name: api
      image: example/api:stable
      lifecycle:
        preStop:
          httpGet:
            path: /drain
            port: 8080
```

The application must implement `/drain` and handle `SIGTERM`; a hook alone does not guarantee that load balancers, clients, and long-lived connections have drained. Test termination during real traffic and coordinate the grace period with endpoint propagation and upstream connection draining.

**References:** [Container lifecycle hooks](https://kubernetes.io/docs/concepts/containers/container-lifecycle-hooks/) and [Pod termination](https://kubernetes.io/docs/concepts/workloads/pods/pod-lifecycle/).

## Q380. How does Helm turn a chart into a Kubernetes release, and what template flow control is commonly used?

**Answer**

Helm combines chart templates and default/override values, renders Kubernetes manifests, optionally sends them through a post-renderer, and submits the resulting objects to the Kubernetes API. Helm records release metadata using its configured storage driver (commonly Kubernetes Secrets with the default driver). Charts typically use `if`/`else` for optional resources, `with` to change context, `range` to iterate, and named templates through `include`; use `required` for essential values and avoid `lookup` when deterministic offline rendering is required.

```mermaid
flowchart LR
    CHART[Chart: metadata, templates, defaults, CRDs] --> VALUES[Merge supplied values]
    VALUES --> RENDER[Render templates and flow control]
    RENDER --> POST[Optional post-renderer]
    POST --> API[Kubernetes API creates or updates resources]
    API --> RELEASE[Helm records release revision]
    HOOK[Lifecycle hooks] -. run at defined release events .-> API
```

Keep chart values explicit and review `helm template` output before installation. Helm hooks have their own lifecycle and cleanup behavior; see the [Helm lifecycle and post-rendering guide](../../../../guides/platform/helm-operations.md).

**References:** [Helm chart templates](https://helm.sh/docs/chart_template_guide/) and [Helm architecture](https://helm.sh/docs/topics/architecture/).

## Q381. How do Helm `pre-install` and `post-install` hooks work?

**Answer**

Hooks are ordinary chart templates marked with `helm.sh/hook` annotations. `pre-install` runs after rendering but before regular release resources are created; `post-install` runs after resources are loaded, and with `--wait` Helm waits for resources to become ready first. Other hooks exist for upgrade, rollback, delete, and tests. Hooks are not managed exactly like ordinary release resources, so define ordering and cleanup with hook weight, delete policy, or Job TTL; make jobs idempotent and safe to retry.

```yaml
metadata:
  annotations:
    helm.sh/hook: pre-install,pre-upgrade
    helm.sh/hook-weight: "-5"
    helm.sh/hook-delete-policy: before-hook-creation,hook-succeeded
```

Do not put critical data migration behavior in an unbounded hook without a tested recovery path. Keep CRDs in the chart's `crds/` directory rather than relying on the removed Helm 2 `crd-install` hook.

**Reference:** [Helm chart hooks](https://helm.sh/docs/topics/charts_hooks/).

## Q382. What does a Helm post-renderer do, and what risks should you manage?

**Answer**

A post-renderer receives Helm's rendered manifests on standard input and returns modified, valid manifests on standard output before Helm submits them. It can apply consistent organization-wide mutations or validation, but it affects install, upgrade, and template output and becomes part of the deployment contract. Version the renderer, make it deterministic, fail with a non-zero status on invalid input, and ensure every operator uses the same renderer to avoid release drift.

```sh
helm upgrade --install app ./chart \
  --post-renderer ./tools/render-manifests
```

Verify Helm-version compatibility and test the final rendered manifests; a post-renderer is not a substitute for chart values, admission policy, or review.

**Reference:** [Helm post-rendering](https://helm.sh/docs/topics/advanced/#post-rendering).
