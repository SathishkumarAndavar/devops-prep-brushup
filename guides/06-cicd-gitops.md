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

### Black-box and white-box tests

White-box tests use implementation knowledge to exercise code paths, branches, and error handling; unit and component tests are common examples. Black-box tests validate observable behavior through public inputs and outputs, such as API contracts, acceptance checks, and end-to-end journeys. Use both at the right boundary: fast focused tests for feedback, then integration and user-journey checks for contract and dependency behavior. Coverage is evidence about execution, not a correctness guarantee.

The core question set includes a minimal [GitHub Actions workflow example](../read.html?path=question-library/topics/cicd/gitops-release/README.md).

## GitOps operating model

- The Git repository declares desired state; the controller continuously compares it with cluster state.
- Drift detection and correction should be visible and auditable. Emergency changes need a documented reconciliation path.
- Cluster credentials should be scoped; the controller should not receive broad credentials without a clear need.
- Secrets require a separate secure delivery mechanism; do not store plaintext credentials in Git.
- Define ownership for application config, platform policy, cluster bootstrap, and production approval.

## Metrics and failure modes

Track deployment frequency, change lead time, change failure rate, time to restore, rollout health, and rollback success. Keep definitions and service scope consistent.

Common failures include mutable tags, untrusted build inputs, long-lived credentials, hidden manual changes, stale GitOps reconciliation, incompatible database migrations, and automated rollouts without a meaningful customer-health signal.

Related: [CI/CD and GitOps questions](../read.html?path=archive/historical/phase-2-cloud-platform-sre-and-architecture/12-cicd-gitops-release-engineering/README.md), [source CI/CD visual](../resources/source-materials/visuals/cicd-gitops-p03.jpg), [production request and incident flow](../read.html?path=resources/diagrams/production-request-path.md).

## Senior delivery-platform interviewer questions

1. **A deployment passes CI but fails only after production traffic reaches it. How do you redesign the release path?**

   Build one immutable artifact, test it through staged environments, and promote by digest. Add production-like contract/integration checks, progressive traffic, health gates tied to user SLIs, and automatic pause/rollback thresholds. Preserve fast rollback and schema compatibility; investigate why pre-production signals did not represent production dependencies or load.

2. **How do you secure a CI pipeline that deploys into several cloud accounts?**

   Use short-lived workload federation rather than long-lived cloud keys, separate build and deploy identities, least-privilege environment roles, protected branches/approvals, signed artifacts, and auditable provenance. Restrict who can modify pipeline definitions and test token scope, artifact substitution, and break-glass access.

3. **When would you choose GitOps, and how do you handle emergency changes?**

   Use GitOps when declarative desired state, review history, and continuous reconciliation improve control. Keep secrets out of plain Git, define ownership boundaries, and alert on drift. An emergency path should be authenticated, time-bounded, recorded, and reconciled back into Git promptly; avoid two controllers fighting over the same fields.

4. **A database schema change must ship with a new application version. How do you make rollback safe?**

   Use expand-and-contract: add backward-compatible schema, deploy code that works with old and new shapes, migrate/backfill in bounded batches, switch reads/writes, then remove obsolete fields in a later release. Monitor lock duration, replication lag, and error rates; application rollback must remain compatible with the schema already applied.

## Quick self-check

<details>
<summary>A canary passes Pod health checks, but checkout success falls. Do you continue rollout?</summary>

Pause or abort against the customer/business guardrail. Pod health is not proof of journey health. Verify the SLI and rollout population, check recent artifact/config/schema changes, and use the predefined rollback or traffic-shift path. Confirm recovery from the customer journey and account for any irreversible data or external side effects.

</details>
