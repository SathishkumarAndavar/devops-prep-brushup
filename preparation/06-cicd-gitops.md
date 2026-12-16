# CI/CD and GitOps: safe change from commit to production

## Delivery flow

```mermaid
flowchart LR
    DEV[Developer change] --> PR[Pull request]
    PR --> CHECK[Review, tests, policy checks]
    CHECK --> BUILD[Build once]
    BUILD --> SCAN[Dependency and image scan]
    SCAN --> SIGN[SBOM, provenance, signature]
    SIGN --> REG[(Immutable artifact registry)]
    REG --> PROMOTE[Update environment config / release record]
    PROMOTE --> GIT[Reviewed deployment change]
    GIT --> CD[GitOps controller reconciles desired state]
    CD --> STAGE[Progressive rollout]
    STAGE --> VERIFY[Health, SLI, and business checks]
    VERIFY -->|healthy| PROD[Continue promotion]
    VERIFY -->|unhealthy| ROLLBACK[Stop rollout and revert desired state]
```

Separate CI validation and artifact creation from the controller that reconciles deployment state. The same immutable artifact should be promoted across environments; do not rebuild a different image for production.

## Promotion and rollback decisions

```mermaid
flowchart TD
    C[Artifact passes CI] --> V{Digest, provenance, and policy valid?}
    V -- No --> STOP[Reject and preserve evidence]
    V -- Yes --> P[Promote reviewed configuration]
    P --> CANARY[Deploy a small population]
    CANARY --> G{SLI and business guardrails healthy?}
    G -- No --> PAUSE[Pause and revert desired state]
    G -- Yes --> SCALE[Increase rollout progressively]
    SCALE --> G
    PAUSE --> VERIFY[Verify traffic and data recovery]
```

Roll back or roll forward? The answer depends on data compatibility, irreversible external side effects, and whether the new process is healthy. Before release, define:

- The smallest blast radius and maximum canary exposure.
- Guardrails that stop rollout automatically.
- Schema and data migration compatibility.
- Which external jobs or queues may continue from the previous release.
- The rollback owner and the maximum time allowed for decision and recovery.

## Release stages and gates

1. **Change validation:** review, unit/integration tests, formatting, policy and secret checks.
2. **Build:** pinned inputs, reproducible steps where possible, unique immutable artifact digest.
3. **Supply chain:** dependency scan, SBOM, provenance, signing, controlled registry access.
4. **Promotion:** record the artifact digest in environment configuration; require the appropriate review.
5. **Progressive delivery:** canary or small-batch rollout, health checks, SLI guardrails, pause/abort rules.
6. **Recovery:** revert desired state or shift traffic; understand database/schema compatibility and irreversible changes.

## GitOps operating model

- The Git repository declares desired state; the controller continuously compares it with cluster state.
- Drift detection and correction should be visible and auditable. Emergency changes need a documented reconciliation path.
- Cluster credentials should be scoped; the controller should not receive broad credentials without a clear need.
- Secrets require a separate secure delivery mechanism; do not store plaintext credentials in Git.
- Define ownership for application config, platform policy, cluster bootstrap, and production approval.

## Metrics and failure modes

Track deployment frequency, change lead time, change failure rate, time to restore, rollout health, and rollback success. Keep definitions and service scope consistent.

Common failures include mutable tags, untrusted build inputs, long-lived credentials, hidden manual changes, stale GitOps reconciliation, incompatible database migrations, and automated rollouts without a meaningful customer-health signal.

Related: [CI/CD and GitOps questions](../phase-2-cloud-platform-sre-and-architecture/12-cicd-gitops-release-engineering/README.md), [source CI/CD visual](../source-materials/visuals/cicd-gitops-p03.jpg), [production request and incident flow](../diagrams/production-request-path.md).

## Quick self-check

<details>
<summary>A canary passes Pod health checks, but checkout success falls. Do you continue rollout?</summary>

Pause or abort against the customer/business guardrail. Pod health is not proof of journey health. Verify the SLI and rollout population, check recent artifact/config/schema changes, and use the predefined rollback or traffic-shift path. Confirm recovery from the customer journey and account for any irreversible data or external side effects.

</details>
