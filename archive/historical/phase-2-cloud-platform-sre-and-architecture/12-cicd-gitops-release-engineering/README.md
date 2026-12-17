# CI/CD, GitOps, and Release Engineering

**Source:** Interview Preparation Plan.pdf, pages 519-565. Original numbering, answers, code, commands and ordering are retained. The supplied edition and its visual links are documented in the companion section below.

**Study companion:** Use the [CI/CD and GitOps guide](../../read.html?path=guides/06-cicd-gitops.md) to rehearse progressive delivery, guardrails, and rollback choices.

## Visual companion

> These images come from the supplied 775-page PDF. Their physical page numbers are separate from the historical 922-page edition cited in the source note above. See the [complete visual index](../../read.html?path=resources/source-materials/visuals/README.md) and the [editable supplemental flows](../../read.html?path=resources/diagrams/README.md).

### CI/CD and GitOps — supplied PDF page 3

![CI/CD and GitOps, extracted from supplied PDF physical page 3](../../resources/source-materials/visuals/cicd-gitops-p03.jpg)

**Review:** Trace commit-to-artifact-to-deployment promotion; verify provenance, approval, rollback, and reconciliation ownership.


## Original PDF page 519

12/15/26, 6:48 PM                                                Interview Preparation Plan



          Linux kernel, processes, threads and signals.
          File descriptors, resource limits and CPU scheduling.
          Memory management, OOM and cgroups.
          Linux namespaces and container resource isolation.
          Filesystems, inodes, LVM, NFS and disk I/O.
          DNS, TCP, MTU, packet drops and firewall troubleshooting.
          systemd and automated node/Pod monitoring.
     Next: Batch 7 — CI/CD architecture, Jenkins, GitHub Actions, GitOps, Argo CD,
     deployment strategies, release engineering, supply-chain pipelines and production
     rollback scenarios.
     You said:
                                                                                              Batch 7

     ChatGPT said:
     Batch 7 of 10 — CI/CD, Jenkins, GitHub Actions, GitOps, Argo CD and
     Release Engineering
       Questions 331–385
     This batch focuses on designing and operating enterprise CI/CD platforms for thousands of
     developers and production workloads. The questions emphasize pipeline architecture,
     security, deployment strategies, GitOps, release reliability, rollback and troubleshooting.
     A. CI/CD fundamentals and architecture
     331. Explain the complete CI/CD pipeline architecture.
     Scenario: Developers commit code, and the application must be built, tested, scanned and
     deployed to Kubernetes.
     Architecture




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 520

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Stages:
       1. Source checkout.
       2. Dependency resolution.
       3. Static code analysis.
       4. Unit tests.
       5. Build artifact.
       6. Security and dependency scanning.
       7. Container image creation.
       8. Image signing and SBOM generation.
       9. Artifact publication.
     10. Deployment and post-deployment verification.
     Senior-level answer: I would separate build from deployment, make artifacts immutable,
     promote the same image through environments and use automated verification before
     production promotion.
     332. What is the difference between Continuous Integration, Continuous
     Delivery and Continuous Deployment?
     Concept                Meaning
     Continuous Integration Frequently integrate changes and run automated validation
     Continuous Delivery    Keep changes in a deployable state; production release may require approval
     Continuous Deployment Automatically deploy qualifying changes to production
     Example
     Developer commit
             ↓
     Build + Test


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 521

12/15/26, 6:48 PM                                                Interview Preparation Plan



             ↓
     Security scan
             ↓
     Artifact publication
             ↓
     Staging deployment
             ↓
     Production approval (Continuous Delivery)
             ↓
     Production deployment


     Senior-level answer: Continuous Delivery means the software is always ready for release,
     while Continuous Deployment automatically releases every qualifying change. I would
     choose based on risk, regulatory requirements and the organization's release maturity.
     333. How do you design a CI/CD platform for 500 engineering teams?
     Scenario: Hundreds of teams use a common Kubernetes platform, but each needs
     independent pipelines.
     Architecture




     Design principles:
         Reusable pipeline templates.
         Isolated execution environments.

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 522

12/15/26, 6:48 PM                                                Interview Preparation Plan



         Standard build images.
         Centralized secrets integration.
         Workload identity for cloud access.
         Shared artifact registry.
         Pipeline-level quotas.
         Deployment approvals.
         Centralized audit and metrics.
         Team-specific ownership and permissions.
     Senior-level answer: I would create a platform-as-a-product experience. Teams should be
     able to onboard through standardized templates without requiring platform engineers to
     manually create every pipeline.
     334. What is Jenkins architecture?
     Scenario: You operate a Jenkins platform that runs hundreds of concurrent pipelines.
     Architecture



     Components:
        Controller: UI, scheduling, configuration and orchestration.
        Agents: Execute pipeline steps.
        Executors: Concurrent task slots on agents.
        Plugins: Extend functionality.

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 523

12/15/26, 6:48 PM                                                Interview Preparation Plan



        Credentials: Manage authentication material.
        Pipeline: Defines automation as code.
     Commands
     systemctl status jenkins
     journalctl -u jenkins -f
     curl -I http://localhost:8080


     Senior-level answer: I would keep build execution away from the controller, use ephemeral
     agents where practical, secure credentials, minimize plugin dependencies and monitor
     queue time, executor saturation and controller health.
     335. What is a Jenkins Pipeline? Explain Declarative versus Scripted Pipeline.
     Scenario: You need a reusable Jenkins pipeline for building and deploying microservices.
     Declarative example
     pipeline {
             agent any


             stages {
                    stage('Checkout') {
                            steps {
                                   checkout scm
                            }
                    }


                    stage('Test') {
                            steps {
                                   sh 'pytest -q'
                            }
                    }


                    stage('Build') {
                            steps {
                                   sh 'docker build -t app:${BUILD_NUMBER} .'
                            }
                    }
             }
     }




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 524

12/15/26, 6:48 PM                                                Interview Preparation Plan



     Comparison
     Declarative                                                 Scripted
     Structured syntax                                           Groovy-based scripting
     Easier to standardize                                       More flexible
     Built-in stages and post blocks                             Programmatic control
     Good for shared templates                                   Useful for complex orchestration
     Senior-level answer: I would prefer Declarative Pipeline for most standard workflows
     because it is easier to review, maintain and govern. Scripted Pipeline is useful where complex
     dynamic behavior is genuinely required.
     336. What is a Jenkins Shared Library?
     Scenario: Fifty teams duplicate the same build, scan and deployment stages.
     Architecture




     Example
     @Library('company-ci-library') _


     pipeline {



https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 525

12/15/26, 6:48 PM                                                Interview Preparation Plan



             agent any


             stages {
                    stage('Build') {
                            steps {
                                   buildApplication()
                            }
                    }


                    stage('Deploy') {
                            steps {
                                   deployToKubernetes()
                            }
                    }
             }
     }


     Senior-level answer: Shared libraries standardize pipeline behavior and reduce duplication. I
     would version them, test them independently, document their interfaces and avoid
     uncontrolled changes that break every team simultaneously.
     337. How do you secure Jenkins?
     Scenario: Jenkins has credentials for production AWS accounts and Kubernetes clusters.
     Controls:
        Restrict controller access.
        Use RBAC and SSO.
        Keep secrets in a dedicated credential manager.
        Use short-lived cloud credentials.
        Isolate agents.
        Restrict script approvals.
        Patch Jenkins and plugins.
        Disable unnecessary plugins.
        Protect pipeline definitions.
        Audit production deployments.
     Commands
     systemctl status jenkins
     curl -I http://localhost:8080/login



https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 526

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Senior-level answer: Jenkins is a high-value target because it can deploy production code
     and access infrastructure. I would treat it as a privileged control plane, isolate execution and
     restrict what untrusted pull-request jobs can access.
     338. What is the difference between Jenkins agents and executors?
     Answer:
         Agent: Machine or container where pipeline tasks execute.
         Executor: A concurrency slot that allows an agent to execute a task.
     Example: An agent with four executors can run up to four eligible tasks simultaneously,
     subject to resources and configuration.
     Commands
     curl -s http://jenkins:8080/computer/api/json


     Senior-level answer: Increasing executor count without increasing agent resources can
     cause CPU, memory and disk contention. I would size executors according to workload type
     and use ephemeral agents for isolation.
     339. How do you troubleshoot Jenkins jobs stuck in the queue?
     Scenario: Builds are pending for 20 minutes even though the Jenkins controller is healthy.
     Investigation
         Check agent availability.
         Check labels and node restrictions.
         Check executor capacity.
         Check agent provisioning.
         Check cloud quotas.
         Check agent connection errors.
     Commands
     curl -s http://jenkins:8080/queue/api/json
     curl -s http://jenkins:8080/computer/api/json




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 527

12/15/26, 6:48 PM                                                Interview Preparation Plan



     Senior-level answer: I would distinguish scheduling constraints from resource saturation.
     Common causes include missing labels, offline agents, insufficient executors and failures
     provisioning cloud agents.
     340. How do you implement ephemeral Jenkins agents on Kubernetes?
     Scenario: Every pipeline should execute in an isolated container rather than a long-lived
     shared build machine.
     Architecture




     Example Jenkins agent
     pipeline {
             agent {
                     kubernetes {
                            yaml '''
     apiVersion: v1
     kind: Pod
     spec:
         containers:
             - name: build
                    image: maven:3.9-eclipse-temurin-21
                    command: ["sleep"]
                    args: ["99d"]
     '''



https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 528

12/15/26, 6:48 PM                                                Interview Preparation Plan



                    }
             }


             stages {
                    stage('Build') {
                            steps {
                                   container('build') {
                                           sh 'mvn clean package'
                                   }
                            }
                    }
             }
     }


     Senior-level answer: Ephemeral agents improve isolation and reduce persistent
     contamination. I would control Pod resource requests, node placement, ServiceAccount
     permissions, image provenance and cleanup behavior.
     341. What is GitHub Actions architecture?
     Scenario: A team uses GitHub to build Docker images and deploy to EKS.
     Architecture




     Core concepts:
         Workflow: Automation definition.
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 529

12/15/26, 6:48 PM                                                Interview Preparation Plan



        Event: Trigger.
        Job: Group of steps.
        Runner: Execution environment.
        Step: Individual action or command.
        Action: Reusable automation component.
        Artifact: Stored build output.
     Example
     name: CI


     on:
         push:
             branches: [main]


     jobs:
         test:
             runs-on: ubuntu-latest
             steps:
                    - uses: actions/checkout@v4
                    - name: Run tests
                     run: pytest -q


     Senior-level answer: I would use reusable workflows, controlled permissions, OIDC
     federation, protected environments and isolated runners. Third-party actions should be
     reviewed and pinned to immutable references.
     342. What is the difference between GitHub-hosted and self-hosted runners?
     GitHub-hosted                                                Self-hosted
     Managed by GitHub                                            Managed by organization
     Easier maintenance                                           More infrastructure control
     Fresh runner environment for supported jobs                  Requires cleanup and isolation strategy
     Limited customization                                        Custom network and software configuration
     Usage-based limits and billing                               Infrastructure and operational costs



https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 530

12/15/26, 6:48 PM                                                Interview Preparation Plan



     Senior-level answer: I would use GitHub-hosted runners for standard CI where possible.
     Self-hosted runners are appropriate for private network access, specialized hardware or
     custom dependencies, but must be isolated and regularly rebuilt.
     343. Explain GitHub Actions reusable workflows versus composite actions.
     Scenario: You need a standard deployment workflow shared by 100 repositories.
     Answer:
        Reusable workflow: Shares an entire workflow or job structure.
        Composite action: Packages a group of steps into a reusable action.
     Reusable workflow call
     jobs:
         deploy:
             uses: company/platform/.github/workflows/deploy.yml@v1
             with:
                    environment: staging


     Composite action example
     name: Setup and test
     runs:
         using: composite
         steps:
             - shell: bash
                    run: |
                     python -m pip install -r requirements.txt
                     pytest -q


     Senior-level answer: I would use reusable workflows for standard pipeline governance and
     composite actions for smaller reusable sequences of steps.
     344. How do you authenticate GitHub Actions to AWS without storing access
     keys?
     Scenario: A GitHub workflow needs permission to push an image to ECR and deploy to EKS.
     Architecture

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 531

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Workflow example
     permissions:
         id-token: write
         contents: read


     steps:
         - uses: aws-actions/configure-aws-credentials@v4
             with:
                    role-to-assume: arn:aws:iam::[REDACTED PHONE]:role/GitHubDeployRole
                    aws-region: ap-south-1


     Senior-level answer: OIDC federation avoids long-lived access keys. I would restrict the IAM
     trust policy to the intended GitHub organization, repository, branch or protected
     environment, and give the role only the required permissions.
     345. How do you authenticate GitHub Actions to GCP using Workload Identity
     Federation?
     Scenario: A GitHub workflow must deploy to GKE without storing a service account JSON
     key.
     Architecture



https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 532

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Workflow concept
     permissions:
         id-token: write
         contents: read


     steps:
         - uses: google-github-actions/auth@v2
             with:
                    workload_identity_provider:
     projects/123456789/locations/global/workloadIdentityPools/github/providers/g
     ithub
                    service_account: [REDACTED EMAIL]


     Senior-level answer: I would prefer Workload Identity Federation over service account key
     files. Attribute conditions must restrict which repository and workflow identities can
     impersonate the service account.
     346. How do you design artifact management in CI/CD?
     Scenario: The same application must be deployed to dev, staging and production.
     Architecture




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 533

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Best practices:
          Build once.
          Use immutable version identifiers.
          Store artifacts centrally.
          Sign images.
          Generate SBOMs.
          Promote the same digest.
          Retain release metadata.
          Support rollback to previous versions.
     Senior-level answer: I would not rebuild the application separately for each environment.
     Build once, verify the artifact and promote that exact artifact across environments to
     preserve provenance and reproducibility.
     347. What is artifact versioning? Compare semantic versioning and build
     numbers.
     Scenario: A production release must be traceable to a specific source commit and build.
     Semantic versioning
     MAJOR.MINOR.PATCH
     2.4.1


         Major: Breaking changes.
         Minor: Backward-compatible functionality.
         Patch: Backward-compatible fixes.
     Build metadata
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 534

12/15/26, 6:48 PM                                                Interview Preparation Plan




     payments:2.4.1-build.1937
     payments:git-a8d91c2
     payments@sha256:<DIGEST>


     Senior-level answer: Semantic versions communicate compatibility and release intent. Build
     numbers and commit identifiers improve traceability. Immutable digests identify the exact
     container content.
     348. How do you implement a secure software supply-chain pipeline?
     Scenario: Your company must ensure that only trusted, scanned and signed images reach
     production.
     Architecture




     Tools:
         SAST: Semgrep, SonarQube.
         Dependency scanning: Dependabot, Trivy.
         Container scanning: Trivy, Grype.
         SBOM: Syft.
         Signing: Cosign.
         Policy: OPA or Kyverno.


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 535

12/15/26, 6:48 PM                                                Interview Preparation Plan



     Senior-level answer: I would establish traceability from source commit to build identity,
     artifact digest and deployment. Build isolation, least privilege and signing identity protection
     are just as important as scanning.
     349. What is the difference between SAST, DAST and SCA?
     Scenario: Security requires code and application vulnerability checks before production.
     Technique           Meaning                                        When
     SAST                Static Application Security Testing            Analyzes source or compiled code
     DAST                Dynamic Application Security Testing           Tests a running application
     SCA                 Software Composition Analysis                  Finds vulnerable third-party dependencies
     Examples
     semgrep scan
     trivy fs .
     trivy image myapp:v1


     Senior-level answer: These controls find different categories of issues. I would combine
     them with infrastructure-as-code scanning, secret detection and runtime security rather
     than rely on one scanner.
     350. How do you implement pipeline approval gates?
     Scenario: Developers can deploy to staging, but production requires an authorized approver.
     Architecture




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 536

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Jenkins example
     stage('Production Approval') {
             steps {
                    input message: 'Approve production deployment?',
                                submitter: 'production-approvers'
             }
     }


     Senior-level answer: Approval gates should be role-based and auditable. I would separate
     the person who changes the release from the person who approves a high-risk production
     deployment where required by governance.

     B. GitOps, Argo CD and Kubernetes deployment automation
     351. What is GitOps? Explain its architecture.
     Scenario: Your Kubernetes applications must be deployed automatically whenever approved
     configuration changes are merged into Git.
     Architecture




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 537

12/15/26, 6:48 PM                                                   Interview Preparation Plan




     GitOps principles:
          Git stores the desired state.
          Changes are reviewed through pull requests.
          The controller continuously reconciles actual and desired state.
          Deployment history is auditable.
          Rollback is performed through version-controlled changes.
     Senior-level answer: GitOps makes Git the source of truth for declarative infrastructure and
     applications. The controller reconciles drift automatically, reducing manual deployment
     activity and improving traceability.
     352. What is the difference between Push-based and Pull-based deployment?
     Scenario: You need to decide whether Jenkins should deploy directly to Kubernetes or
     whether Argo CD should deploy from Git.
     Architecture




     Push                                                        Pull
     CI initiates deployment                                     Cluster controller observes Git
     CI requires cluster access                                  Controller operates inside or near cluster

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 538

12/15/26, 6:48 PM                                                   Interview Preparation Plan




     Deployment credentials in CI                                GitOps controller uses cluster identity
     Drift correction requires extra logic                       Continuous reconciliation
     Senior-level answer: I generally prefer pull-based GitOps for Kubernetes because it reduces
     direct cluster credentials in CI and provides continuous drift reconciliation. CI should build
     and publish artifacts; GitOps should manage deployment state.
     353. Explain Argo CD architecture.
     Scenario: You manage 100 microservices across multiple Kubernetes clusters.
     Architecture




     Components:
        API server: UI, CLI and API access.
        Repo server: Retrieves and renders manifests.
        Application controller: Compares desired and actual state and reconciles.
        Redis: Caching and internal application state support.
        Dex or configured identity integrations: Authentication where configured.
     Commands
     argocd version
     argocd app list


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 539

12/15/26, 6:48 PM                                                Interview Preparation Plan



     argocd app get payments
     argocd app diff payments


     Senior-level answer: I would deploy Argo CD with HA components where required, integrate
     SSO/RBAC, isolate repository credentials and configure clear ownership for applications and
     projects.
     354. What is an Argo CD Application?
     Scenario: You want Argo CD to manage an application deployed from a Helm chart in Git.
     Example
     apiVersion: argoproj.io/v1alpha1
     kind: Application
     metadata:
         name: payments
         namespace: argocd
     spec:
         project: production
         source:
             repoURL: https://github.com/company/platform-config.git
             targetRevision: main
             path: applications/payments
         destination:
             server: https://kubernetes.default.svc
             namespace: payments
         syncPolicy:
             automated:
                    prune: true
                    selfHeal: true


     Commands
     argocd app create payments \
         --repo https://github.com/company/platform-config.git \
         --path applications/payments \
         --dest-server https://kubernetes.default.svc \
         --dest-namespace payments


     argocd app get payments




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 540

12/15/26, 6:48 PM                                                Interview Preparation Plan



     Senior-level answer: An Application defines the source repository, revision, manifest path
     and destination cluster/namespace. I would use Argo CD Projects to restrict which
     repositories, destinations and resource kinds each team can manage.
     355. Explain Argo CD sync, refresh, prune and self-heal.
     Scenario: Someone manually changes a Deployment replica count from 5 to 1.
     Answer:
        Refresh: Recalculates application comparison state.
        Sync: Applies desired Git state to the cluster.
        Prune: Deletes resources no longer defined in the desired source when pruning is
        enabled.
        Self-heal: Reconciles certain live-state changes back to Git-defined state.
     Commands
     argocd app get payments
     argocd app diff payments
     argocd app sync payments
     argocd app sync payments --prune


     Senior-level answer: Prune and self-heal are powerful but must be introduced carefully. A
     mistaken Git deletion combined with automatic pruning can remove production resources. I
     would protect critical resources and establish review controls.
     356. What is the difference between Argo CD and Flux CD?
     Scenario: Your platform team is selecting a GitOps controller.
     Argo CD                              Flux CD
     Strong UI and application-centric    Controller-oriented toolkit
     model
     Application and AppProject resources GitRepository, Kustomization, HelmRelease and related
                                          resources
     Centralized application visibility   Composable controllers
     UI and CLI workflows                 Primarily Kubernetes-native reconciliation


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 541

12/15/26, 6:48 PM                                                Interview Preparation Plan



     Senior-level answer: Both support GitOps reconciliation. I would evaluate multi-cluster
     management, team workflows, Helm/Kustomize support, security boundaries, observability
     and operational complexity.
     357. How do you structure Git repositories for GitOps?
     Scenario: Fifty application teams share an Argo CD platform.
     Option 1: Separate application and environment repositories
     payments-app/
     ├── src/
     └── Dockerfile


     platform-config/
     ├── dev/
     │       └── payments/
     ├── stage/
     │       └── payments/
     └── prod/
             └── payments/


     Option 2: Monorepo
     gitops/
     ├── applications/
     │       ├── payments/
     │       └── orders/
     ├── environments/
     │       ├── dev/
     │       ├── stage/
     │       └── prod/
     └── clusters/
             ├── cluster-a/
             └── cluster-b/


     Senior-level answer: I would select repository boundaries based on ownership, access
     control, promotion workflow and change frequency. Production configuration should have
     protected branches and mandatory reviews.


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 542

12/15/26, 6:48 PM                                                Interview Preparation Plan



     358. Explain the App of Apps pattern in Argo CD.
     Scenario: A new cluster must automatically receive monitoring, ingress, security agents and
     application deployments.
     Architecture




     Example
     apiVersion: argoproj.io/v1alpha1
     kind: Application
     metadata:
         name: cluster-platform
         namespace: argocd
     spec:
         source:
             repoURL: https://github.com/company/gitops.git
             path: clusters/production
             targetRevision: main
         destination:
             server: https://kubernetes.default.svc
             namespace: argocd


     Senior-level answer: App of Apps helps bootstrap a cluster from a root application. I would
     control ownership and avoid uncontrolled recursive dependencies or accidental pruning of
     critical platform applications.
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 543

12/15/26, 6:48 PM                                                Interview Preparation Plan




     359. What is Argo CD ApplicationSet?
     Scenario: You need to deploy the same platform components to 30 Kubernetes clusters.
     Answer: ApplicationSet generates multiple Argo CD Applications using generators such as
     cluster, Git, list and matrix generators.
     Architecture




     Example
     apiVersion: argoproj.io/v1alpha1
     kind: ApplicationSet
     metadata:
         name: monitoring
         namespace: argocd
     spec:
         generators:
             - clusters: {}
         template:
             metadata:
                    name: 'monitoring-{{name}}'
             spec:
                    project: default
                    source:
                     repoURL: https://github.com/company/platform.git



https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 544

12/15/26, 6:48 PM                                                Interview Preparation Plan



                     targetRevision: main
                     path: monitoring
                    destination:
                     server: '{{server}}'
                     namespace: monitoring


     Senior-level answer: ApplicationSet reduces repetitive application definitions and supports
     fleet-wide deployment. I would use cluster labels and generators to control rollout scope and
     separate production from non-production clusters.
     360. How do you handle secrets in GitOps?
     Scenario: GitOps requires deployment configuration, but plaintext passwords must never
     enter Git.
     Approaches:
         External Secrets Operator.
         Secrets Store CSI Driver.
         SOPS-encrypted files with controlled decryption.
         Vault integration.
         Cloud-native workload identity.
     Architecture




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 545

12/15/26, 6:48 PM                                                   Interview Preparation Plan



     Senior-level answer: I prefer external secret managers with workload identity so Git contains
     only references, not credentials. If encrypted secrets are stored in Git, decryption keys must
     remain outside the repository and be accessible only to authorized deployment components.
     361. What is the difference between Helm and Kustomize?
     Scenario: Your platform must support application packaging and environment-specific
     overlays.
     Helm                                                        Kustomize
     Uses charts and templates                                   Uses base and overlay manifests
     Supports parameterized values                               Uses patches and transformations
     Has package/release concepts                                Does not require a release manager
     Useful for reusable application packages                    Useful for declarative environment customization
     Helm example
     helm install payments ./chart \
         -n production \
         -f values-prod.yaml


     Kustomize example
     kubectl apply -k overlays/production


     Senior-level answer: Helm is suitable for packaging configurable applications, while
     Kustomize is useful for overlaying plain Kubernetes manifests. They can also be combined
     within Argo CD.
     362. How do you manage Helm releases through Argo CD?
     Scenario: Your team uses Helm charts, but wants GitOps reconciliation instead of manual
     helm install .

     Example Application
     apiVersion: argoproj.io/v1alpha1
     kind: Application



https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 546

12/15/26, 6:48 PM                                                Interview Preparation Plan



     metadata:
         name: payments
         namespace: argocd
     spec:
         source:
             repoURL: https://charts.example.com
             chart: payments
             targetRevision: 2.4.0
             helm:
                    valueFiles:
                     - values-prod.yaml
         destination:
             server: https://kubernetes.default.svc
             namespace: payments


     Commands
     argocd app get payments
     argocd app diff payments
     argocd app sync payments


     Senior-level answer: Argo CD typically renders Helm charts to Kubernetes manifests and
     reconciles those manifests. I would pin chart versions, review rendered output and keep
     environment-specific values in version control.
     363. What is Argo CD sync wave?
     Scenario: A database migration Job must complete before the application Deployment
     starts.
     Answer: Sync waves order resources during an Argo CD sync.
     Example
     apiVersion: v1
     kind: ConfigMap
     metadata:
         name: app-config
         annotations:
             argocd.argoproj.io/sync-wave: "-1"




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 547

12/15/26, 6:48 PM                                                Interview Preparation Plan




     apiVersion: batch/v1
     kind: Job
     metadata:
         name: db-migration
         annotations:
             argocd.argoproj.io/sync-wave: "0"



     apiVersion: apps/v1
     kind: Deployment
     metadata:
         name: payments
         annotations:
             argocd.argoproj.io/sync-wave: "1"


     Senior-level answer: Sync waves control resource ordering, but they do not guarantee that
     an application-level dependency is ready unless appropriate health checks and hooks are
     configured.
     364. How do you troubleshoot an Argo CD application stuck in OutOfSync?
     Scenario: Git contains the correct Deployment manifest, but Argo CD reports OutOfSync.
     Commands
     argocd app get payments
     argocd app diff payments
     argocd app manifests payments
     kubectl get deployment payments -n production -o yaml


     Common causes:
        Manual cluster changes.
        Default values injected by Kubernetes.
        Mutating admission webhooks.
        Different Helm values.
        Resource tracking problems.
        Ignore-differences configuration.
        Incorrect target revision.


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 548

12/15/26, 6:48 PM                                                Interview Preparation Plan



     Senior-level answer: I would inspect the exact diff rather than immediately force a sync. If
     the difference is expected, I would configure appropriate normalization or ignore rules
     narrowly, rather than hide meaningful drift.
     365. What is the difference between Argo CD OutOfSync and Degraded?
     Answer:
        OutOfSync: Live resource state differs from desired state.
        Degraded: One or more resources are unhealthy according to health assessment.
     Examples:
        Deployment replica count differs from Git: OutOfSync.
        Deployment has unavailable replicas: Degraded.
        A resource may be OutOfSync and Degraded at the same time.
     Commands
     argocd app get payments
     kubectl rollout status deployment/payments -n production
     kubectl get pods -n production


     Senior-level answer: Sync status describes configuration convergence; health status
     describes operational health. A successfully synchronized application is not necessarily
     healthy.
     366. How do you implement multi-cluster GitOps with Argo CD?
     Scenario: Your organization runs EKS and GKE clusters across multiple environments.
     Architecture




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 549

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Design considerations:
         Register clusters securely.
         Use separate project permissions.
         Label clusters by environment and region.
         Use ApplicationSets.
         Separate production promotion.
         Restrict repository sources.
         Monitor reconciliation latency.
         Protect management-plane availability.
     Senior-level answer: I would decide between one centralized Argo CD installation and
     multiple regional or cluster-local installations based on scale, blast radius, connectivity and
     security. A centralized control plane simplifies visibility but can become a dependency for
     many clusters.
     367. What happens if the Argo CD controller becomes unavailable?
     Scenario: The Argo CD application controller is down during a production incident.
     Answer: Existing workloads generally continue running in Kubernetes. However, Argo CD
     cannot perform its normal reconciliation until the controller is restored.
     Investigation
     kubectl get pods -n argocd
     kubectl logs -n argocd <APPLICATION_CONTROLLER_POD>
     kubectl describe pod <APPLICATION_CONTROLLER_POD>


     Senior-level answer: GitOps is not the runtime dependency for an already deployed
     application. I would design Argo CD for HA, maintain cluster-level observability independent
     of it and restore reconciliation without disrupting healthy workloads.

