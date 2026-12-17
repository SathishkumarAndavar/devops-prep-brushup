# Helm architecture and release operations

[← Interview preparation curriculum](../README.md)

Helm packages Kubernetes manifests as charts, renders templates with values, and manages versioned releases. The workflow below focuses on the boundaries interviewers often probe: template determinism, lifecycle hooks, post-renderers, and ownership of live resources.

## Architecture and release flow

```mermaid
flowchart LR
    CHART[Chart metadata, templates, defaults, CRDs] --> VALUES[Merge chart and user values]
    VALUES --> RENDER[Render Kubernetes manifests]
    RENDER --> POST[Optional post-renderer]
    POST --> API[Kubernetes API]
    API --> OBJECTS[Create or update resources]
    API --> RELEASE[Record release revision]
    HOOK[Pre/post lifecycle hook] -. ordered release action .-> API
    RELEASE --> UPGRADE[Upgrade, rollback, or uninstall]
```

Helm's client renders chart templates and submits Kubernetes objects through the API. Release history uses the configured storage driver; Kubernetes Secrets are the common default. Helm does not require the old Helm 2 Tiller architecture. A release revision records Helm's view of chart/configuration state, not proof that every application dependency or external side effect is healthy.

## Template flow control and reproducibility

| Template feature | Typical use | Caution |
|---|---|---|
| `if` / `else` | Include optional resources or select a supported configuration | Keep conditions readable and cover both branches in rendered tests |
| `with` | Change context for a nested value block | `.` changes inside the block; use `$` for root context |
| `range` | Generate repeated resources or list entries | Use stable names/keys and validate duplicate or missing values |
| Named templates / `include` | Reuse labels, selectors, and snippets | Prefer versioned, namespaced helper names; use `include` when output needs indentation |
| `required` | Fail rendering when an essential value is absent | Validate type and allowed values as well as presence |
| `lookup` | Read an existing cluster object during rendering | Makes output cluster-dependent and harder to render offline/reproduce |

Render and inspect before applying:

```sh
helm lint ./chart
helm template app ./chart --values values-prod.yaml
helm upgrade --install app ./chart --values values-prod.yaml --dry-run
```

Keep values files reviewed, avoid putting raw secrets in chart values or release history, and make Helm, GitOps, or another controller the single owner of each field. For a strict GitOps flow, prefer a controller-managed chart release and avoid competing imperative updates.

## Hooks: lifecycle jobs, ordering, and cleanup

Helm hooks are chart templates marked with annotations such as `helm.sh/hook: pre-install` or `post-upgrade`. A `pre-install` hook runs after rendering and before regular resources are created; a `post-install` hook runs after the resources are loaded. When `--wait` is enabled, Helm waits for resources to become ready before running the post-install hook.

```yaml
apiVersion: batch/v1
kind: Job
metadata:
  name: app-migration
  annotations:
    helm.sh/hook: pre-install,pre-upgrade
    helm.sh/hook-weight: "-5"
    helm.sh/hook-delete-policy: before-hook-creation,hook-succeeded
spec:
  template:
    spec:
      restartPolicy: Never
      containers:
        - name: migrate
          image: example/app:reviewed
          command: ["./app", "migrate"]
```

Design hook jobs to be bounded, idempotent, observable, and safe to retry. Hook resources are not cleaned up exactly like ordinary release resources; define a delete policy or Job TTL, and understand what remains after a failed upgrade or uninstall. Make schema changes backward-compatible and have a recovery plan rather than assuming a Helm rollback reverses data changes. Keep CRDs in the chart's `crds/` directory, not the removed Helm 2 `crd-install` hook.

Useful lifecycle events include `pre-install`, `post-install`, `pre-upgrade`, `post-upgrade`, `pre-rollback`, `post-rollback`, `pre-delete`, `post-delete`, and `test`. Hook weights order hooks of the same event; they do not make a multi-step migration transactional.

## Post-renderers

A post-renderer is an executable that reads rendered YAML from standard input and writes valid, transformed manifests to standard output. Helm supports post-renderers for `install`, `upgrade`, and `template`.

```sh
helm upgrade --install app ./chart \
  --post-renderer ./tools/render-manifests
```

Use one when a platform needs consistent transformations or manifest validation that the chart does not expose as values. Version and test the renderer alongside the chart, make it deterministic, return a failure status for invalid input, and ensure every operator uses the same binary/version. Otherwise, two users can produce different manifests from the same chart and values. Inspect the final output and verify the feature against the deployed Helm version.

## Interview checks

- Who owns each resource when Helm and GitOps are both present?
- What happens to hook resources after success, timeout, rollback, and uninstall?
- Can a post-renderer change resource identity or cause a drift loop?
- Does the chart render the same output with the same inputs, and how do you test it?
- Are CRDs and data migrations managed independently from normal release rollback?

## References

- Helm: [architecture](https://helm.sh/docs/topics/architecture/), [chart templates](https://helm.sh/docs/chart_template_guide/), [chart hooks](https://helm.sh/docs/topics/charts_hooks/), and [post-rendering](https://helm.sh/docs/topics/advanced/#post-rendering).
- Kubernetes: [CustomResourceDefinitions](https://kubernetes.io/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions/).
