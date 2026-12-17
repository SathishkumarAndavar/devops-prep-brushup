# GitOps and release engineering: core interview question

## Q312. What makes a deployment workflow GitOps rather than simply using Git in CI?

**Answer**

In GitOps, a version-controlled desired state is reconciled by an agent that observes actual state and applies authorized changes. The controller reports drift and convergence rather than relying only on a one-time imperative pipeline. Protect the source and reconciliation credentials, review changes, and define health checks and rollback; Git history alone does not guarantee safe deployment.

**Reference:** [OpenGitOps principles](https://opengitops.dev/).

## Q379. What should a minimal GitHub Actions CI workflow include?

**Answer**

Trigger only the events and branches that need validation, grant the workflow the minimum `GITHUB_TOKEN` permissions, pin actions to reviewed versions, and keep build/test steps reproducible. Here is a small Python syntax-check example:

```yaml
name: CI

on:
  pull_request:
  push:
    branches: [main]

permissions:
  contents: read

jobs:
  validate:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.12"
      - name: Check Python syntax
        run: python -m compileall -q tools/scripts
```

Add the project's real tests and policy checks before deployment. Do not expose deployment secrets to untrusted pull-request code; use environment protection and short-lived cloud federation for release jobs.

**Reference:** [GitHub Actions workflow syntax](https://docs.github.com/actions/writing-workflows/workflow-syntax-for-github-actions) and [secure use reference](https://docs.github.com/actions/security-for-github-actions/security-guides/security-hardening-for-github-actions).
