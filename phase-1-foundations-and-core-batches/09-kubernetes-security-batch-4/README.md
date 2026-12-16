# Kubernetes Security — Batch 4

**Source:** Interview Preparation Plan.pdf, pages 375-428. Original question numbering, answers, examples and ordering are retained. The supplied edition and its visual links are documented in the companion section below.

**Study companion:** Use the [networking and security guide](../../preparation/05-networking-security.md) to turn the source prompts into identity, boundary, and evidence-based answers.

## Visual companion

> These images come from the supplied 775-page PDF. Their physical page numbers are separate from the historical 922-page edition cited in the source note above. See the [complete visual index](../../source-materials/visuals/README.md) and the [editable supplemental flows](../../diagrams/README.md).

### KMS envelope encryption — supplied PDF page 40

![KMS envelope encryption, extracted from supplied PDF physical page 40](../../source-materials/visuals/kms-envelope-encryption-p40.jpg)

**Review:** Distinguish data keys from key-encryption keys; check authorization, rotation, and recovery of encrypted data.

### External Secrets rotation — supplied PDF page 42

![External Secrets rotation, extracted from supplied PDF physical page 42](../../source-materials/visuals/external-secrets-rotation-p42.jpg)

**Review:** Trace external secret retrieval, Kubernetes Secret refresh, workload reload, and safe old-credential overlap.

### Secret-management architecture — supplied PDF page 82

![Secret-management architecture, extracted from supplied PDF physical page 82](../../source-materials/visuals/secret-management-p82.jpg)

**Review:** Follow secret ownership from external store to workload; verify least privilege, refresh, and revocation.


## Original PDF page 375

12/15/26, 6:48 PM                                                Interview Preparation Plan




     You said:
                                                                                              Batch4

     ChatGPT said:
     Batch 4 of 10 — Kubernetes Security, RBAC, OPA, Secrets, Encryption
     and Supply-Chain Security
       Questions 166–220
     This batch focuses on practical security scenarios expected in Senior, Lead, Staff and
     Principal DevOps/SRE interviews. Each answer includes architecture, implementation
     examples, commands, troubleshooting and design trade-offs.
     A. Kubernetes RBAC and identity management
     166. Explain Kubernetes RBAC architecture. How does a user get permission to
     access a Pod?
     Scenario: A developer needs permission to view Pods in the production namespace but
     must not delete or modify them.
     Architecture




     Implementation
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 376

12/15/26, 6:48 PM                                                Interview Preparation Plan




     apiVersion: rbac.authorization.k8s.io/v1
     kind: Role
     metadata:
         name: pod-reader
         namespace: production
     rules:
         - apiGroups: [""]
             resources: ["pods"]
             verbs: ["get", "list", "watch"]
     ---
     apiVersion: rbac.authorization.k8s.io/v1
     kind: RoleBinding
     metadata:
         name: pod-reader-binding
         namespace: production
     subjects:
         - kind: User
             name: [REDACTED EMAIL]
             apiGroup: rbac.authorization.k8s.io
     roleRef:
         kind: Role
         name: pod-reader
         apiGroup: rbac.authorization.k8s.io


     Commands
     kubectl apply -f pod-reader.yaml


     kubectl auth can-i list pods \
         --namespace production \
         --as [REDACTED EMAIL]


     kubectl auth can-i delete pods \
         --namespace production \
         --as [REDACTED EMAIL]


     kubectl get role,rolebinding -n production


     Expected result:
         list pods : yes
         delete pods : no



https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 377

12/15/26, 6:48 PM                                                     Interview Preparation Plan



     Senior-level answer: Authentication establishes who the user is; authorization determines
     what that identity can do. RBAC is evaluated for each API request. I would grant namespace-
     scoped permissions by default and reserve cluster-wide privileges for platform
     administration.
     167. What is the difference between Role, ClusterRole, RoleBinding and
     ClusterRoleBinding?
     Scenario: A developer should access resources in one namespace, while the monitoring
     team needs to discover nodes across the cluster.
     Object                                       Scope / purpose
     Role                                         Permissions within a namespace
     ClusterRole                                  Cluster-wide or reusable permission definition
     RoleBinding                                  Grants permissions within a namespace
     ClusterRoleBinding                           Grants ClusterRole permissions cluster-wide
     Architecture




     Commands
     kubectl get roles -A
     kubectl get rolebindings -A


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 378

12/15/26, 6:48 PM                                                Interview Preparation Plan



     kubectl get clusterroles
     kubectl get clusterrolebindings
     kubectl describe clusterrole view


     Important interview trap: A ClusterRole can be referenced by a RoleBinding. In that case, its
     permissions are granted only within the RoleBinding's namespace for namespaced
     resources.
     Senior-level answer: I use ClusterRoles for reusable permission definitions, but bind them
     with RoleBindings whenever the required scope is namespace-specific.
     168. How do you troubleshoot Forbidden: User cannot list pods ?
     Scenario: A CI/CD deployment pipeline gets a 403 Forbidden response from Kubernetes.
     Commands
     kubectl auth can-i list pods \
         -n production \
         --as=system:serviceaccount:production:deployer


     kubectl get rolebindings -n production
     kubectl get clusterrolebindings
     kubectl describe rolebinding deployer-binding -n production


     Troubleshooting flow




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 379

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Common causes:
         Wrong ServiceAccount.
         RoleBinding references wrong Role.
         Incorrect namespace.
         Missing verb such as list or watch .
         Wrong API group.
         CI/CD uses an unexpected Kubernetes context.
     Senior-level answer: I would inspect the actual identity and exact denied API operation first.
     I would not solve a namespace permission issue by granting cluster-admin .
     169. How do you design RBAC for 50 engineering teams?
     Scenario: Fifty teams share a Kubernetes platform. Each team must manage its own
     workloads but cannot access other teams' Secrets or deployments.
     Architecture




     Design:
         Namespace per team or application trust boundary.
         Group-based user access through the identity provider.
         Namespace-specific RoleBindings.
         Dedicated ServiceAccounts for workloads.
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 380

12/15/26, 6:48 PM                                                Interview Preparation Plan



        Separate deployment and Secret access permissions.
        Auditing for privileged operations.
        Controlled cluster-admin access.
     Commands
     kubectl get namespaces
     kubectl get rolebindings -A
     kubectl get clusterrolebindings
     kubectl auth can-i --list -n team-a


     Senior-level answer: I would manage access declaratively through GitOps or infrastructure
     as code, integrate with enterprise identity, and periodically review permissions. Namespace
     separation alone is not a complete security boundary; admission, networking and workload
     controls are also required.
     170. What is a Kubernetes ServiceAccount? How is it different from a human
     user?
     Scenario: A payment Pod needs to access the Kubernetes API, but developers should not
     share its credentials.
     Answer:
         A human user is generally authenticated through an external identity mechanism.
         A ServiceAccount is a Kubernetes identity intended for workloads.
         ServiceAccount tokens can be projected into Pods and used for API authentication.
     Architecture




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 381

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Implementation
     apiVersion: v1
     kind: ServiceAccount
     metadata:
         name: payments-api
         namespace: production
     automountServiceAccountToken: false


     Use automountServiceAccountToken: false if the workload does not need Kubernetes
     API access.
     Commands
     kubectl get serviceaccounts -n production
     kubectl describe serviceaccount payments-api -n production
     kubectl get pod <POD> -o yaml


     Senior-level answer: Every workload should have an appropriate identity. I would avoid
     sharing the default ServiceAccount and use short-lived projected tokens rather than
     distributing long-lived credentials.
     171. How does a Pod authenticate to the Kubernetes API using a ServiceAccount
     token?
     Scenario: An application running inside Kubernetes needs to read a ConfigMap.
     Architecture




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 382

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Commands
     kubectl exec <POD> -- \
         ls /var/run/secrets/kubernetes.io/serviceaccount/


     kubectl auth can-i get configmaps \
         --as=system:serviceaccount:production:payments-api \
         -n production


     Answer: The application presents its token over HTTPS. The API server validates the
     identity, then applies authorization rules.
     Senior-level answer: Authentication does not imply authorization. A valid ServiceAccount
     token does not grant access unless the identity has the required RBAC permissions.
     172. What is the difference between authentication, authorization and
     admission control?
     Scenario: A developer has permission to create Pods, but a policy rejects a privileged Pod.
     Architecture




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 383

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Answer:
          Authentication: Who are you?
          Authorization: Are you allowed to perform this action?
          Admission: Is this object allowed, and should it be mutated before persistence?
     Examples:
          Authentication: OIDC or ServiceAccount token.
          Authorization: RBAC.
          Admission: Pod Security Admission, ValidatingAdmissionPolicy, OPA Gatekeeper or
          Kyverno.
     Senior-level answer: RBAC determines whether an identity can create a Pod. Admission
     policies can additionally restrict what kind of Pod that identity may create.
     173. A developer has permission to create Pods but must not create privileged
     containers. How do you enforce it?
     Scenario: You allow developer self-service but prohibit host access, privileged containers
     and privilege escalation.
     Solution: Use Pod Security Admission or an admission policy engine.
     Namespace configuration
     kubectl label namespace production \
         pod-security.kubernetes.io/enforce=restricted \
         pod-security.kubernetes.io/audit=restricted \
         pod-security.kubernetes.io/warn=restricted


     Test
     apiVersion: v1
     kind: Pod
     metadata:
         name: privileged-test
         namespace: production
     spec:


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 384

12/15/26, 6:48 PM                                                Interview Preparation Plan



         containers:
             - name: test
                    image: nginx
                    securityContext:
                     privileged: true



     kubectl apply -f privileged-test.yaml


     Expected: Admission rejects the Pod under the Restricted Pod Security Standard.
     Senior-level answer: I would implement preventive controls at admission rather than relying
     only on developers to follow security documentation.
     174. What is the principle of least privilege in Kubernetes?
     Scenario: A microservice only needs to read one ConfigMap but has cluster-admin
     permission.
     Bad design
     rules:
         - apiGroups: ["*"]
             resources: ["*"]
             verbs: ["*"]


     Better design
     rules:
         - apiGroups: [""]
             resources: ["configmaps"]
             resourceNames: ["app-config"]
             verbs: ["get"]

     Commands
     kubectl auth can-i --list \
         --as=system:serviceaccount:production:app \
         -n production




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 385

12/15/26, 6:48 PM                                                Interview Preparation Plan



     Senior-level answer: Scope access by identity, namespace, API group, resource, verb and,
     where supported, resource name. Reassess permissions when application responsibilities
     change.
     175. How do you audit Kubernetes RBAC permissions across the cluster?
     Scenario: Security wants to identify all users and ServiceAccounts with excessive privileges.
     Commands
     kubectl get clusterrolebindings -o wide
     kubectl get rolebindings -A
     kubectl get clusterroles
     kubectl get serviceaccounts -A


     kubectl get clusterrolebindings -o yaml


     Find bindings to cluster-admin :
     kubectl get clusterrolebindings -o json |
     jq -r '
     .items[]
     | select(.roleRef.name == "cluster-admin")
     | [.metadata.name, (.subjects // [] | tostring)]
     | @tsv
     '


     Design:
         Inventory all privileged identities.
         Identify unused permissions.
         Separate human and workload identities.
         Review wildcard permissions.
         Audit access logs.
         Establish periodic access reviews.
     Senior-level answer: I would automate RBAC inventory and policy checks in CI, then
     compare declared access with actual audit-log usage before removing permissions.



https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 386

12/15/26, 6:48 PM                                                Interview Preparation Plan



     B. OPA, Gatekeeper and admission policies
     176. What is OPA, and why would you use it in Kubernetes?
     Scenario: Your organization wants to prevent containers from running as root across 100
     clusters.
     Architecture




     Answer: Open Policy Agent (OPA) is a general-purpose policy engine. It evaluates structured
     input against policies written in Rego.
     Example policy concept:
     package kubernetes.security


     deny contains msg if {
         input.review.object.spec.containers[_].securityContext.privileged == true
         msg := "Privileged containers are not allowed"
     }


     Senior-level answer: OPA separates policy decisions from application logic. In Kubernetes,
     Gatekeeper integrates policy evaluation into admission. I would use it for guardrails such as
     image registries, labels, security context and resource requirements.

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 387

12/15/26, 6:48 PM                                                     Interview Preparation Plan



     177. What is the difference between OPA and OPA Gatekeeper?
     Scenario: You want to enforce policies directly when Kubernetes resources are created.
     Answer:
     OPA                                                         OPA Gatekeeper
     General policy engine                                       Kubernetes policy framework built on OPA
     Evaluates input against Rego policies                       Integrates with Kubernetes admission
     Can be used in many systems                                 Provides ConstraintTemplates and Constraints
     Policy engine                                               Kubernetes policy management and enforcement
     Architecture




     Commands
     kubectl get pods -n gatekeeper-system
     kubectl get constrainttemplates
     kubectl get constraints


     Senior-level answer: OPA is the underlying policy engine; Gatekeeper provides Kubernetes-
     specific policy lifecycle, admission integration and audit capabilities.

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 388

12/15/26, 6:48 PM                                                Interview Preparation Plan



     178. How do you prevent images from untrusted registries using OPA
     Gatekeeper?
     Scenario: Developers should only deploy images from your approved private registry.
     Policy concept
     package k8sallowedregistry


     violation[{"msg": msg}] {
         container := input.review.object.spec.containers[_]
         not startswith(container.image, "registry.example.com/")
         msg := sprintf("Image %v is not from an approved registry", [container.imag
     }


     Architecture




     Senior-level answer: Apply the policy to all relevant container types, including init containers
     and ephemeral containers where appropriate. Also enforce image digest pinning and
     signature verification.
     179. How do you enforce mandatory labels on every Kubernetes Deployment?
     Scenario: Every production workload must have team , environment and cost-center
     labels.

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 389

12/15/26, 6:48 PM                                                Interview Preparation Plan



     Example Rego concept
     package deploymentlabels


     required := {"team", "environment", "cost-center"}


     violation[{"msg": msg}] {
         input.review.object.kind == "Deployment"
         labels := object.get(
             input.review.object.metadata,
             "labels",
             {}
         )
         missing := required - object.keys(labels)
         count(missing) > 0
         msg := sprintf("Missing required labels: %v", [missing])
     }


     Commands
     kubectl get deployments -A --show-labels
     kubectl get constraints
     kubectl describe constraint <CONSTRAINT>


     Senior-level answer: I would combine admission enforcement with audit reports to identify
     existing non-compliant workloads. For new workloads, rejection should give developers a
     clear remediation message.
     180. A policy blocks a legitimate deployment. How do you troubleshoot
     Gatekeeper?
     Scenario: A production deployment fails admission with a policy violation.
     Commands
     kubectl get constraints
     kubectl describe constraint <CONSTRAINT>
     kubectl get constrainttemplates


     kubectl logs -n gatekeeper-system \
         -l control-plane=controller-manager



https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 390

12/15/26, 6:48 PM                                                Interview Preparation Plan



     Troubleshooting:
       1. Identify the violated constraint.
       2. Inspect the ConstraintTemplate.
       3. Check the resource fields evaluated.
       4. Verify namespace exclusions and selectors.
       5. Reproduce the policy input.
       6. Correct the manifest or policy.
       7. Re-test before promoting the policy.
     Senior-level answer: I would not disable the entire admission webhook to bypass one
     blocked deployment. Use a controlled exception mechanism with ownership, expiry and
     audit history.
     181. What is the difference between validating and mutating admission
     webhooks?
     Scenario: Your platform must automatically add security labels and reject privileged
     containers.
     Architecture




     Answer:
        Mutating webhook changes an object, for example by injecting defaults.
        Validating webhook checks an object and allows or rejects it.
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 391

12/15/26, 6:48 PM                                                          Interview Preparation Plan




     Examples:
         Mutating: Inject sidecars or labels.
         Validating: Reject privileged containers or unapproved images.
     Senior-level answer: Mutating webhooks should be deterministic and safe to invoke
     according to the webhook's reinvocation behavior. Validating controls should make clear why
     an object was rejected.
     182. What happens if an admission webhook becomes unavailable?
     Scenario: Gatekeeper is down during a production deployment.
     Answer: Behavior depends on the webhook's failurePolicy .
         Fail : API requests requiring the webhook fail closed.
         Ignore : API requests continue if the webhook cannot be reached.

     Commands
     kubectl get validatingwebhookconfigurations
     kubectl get mutatingwebhookconfigurations
     kubectl describe validatingwebhookconfiguration <NAME>
     kubectl get pods -n gatekeeper-system


     Senior-level answer: Security-critical policies often favor fail-closed behavior, but webhook
     availability must be designed carefully. I would run multiple replicas, spread them across
     zones, configure appropriate timeouts and test failure behavior.
     183. What is the difference between OPA Gatekeeper and Kyverno?
     Scenario: Your platform team is selecting a Kubernetes policy engine.
     Feature                                                     Gatekeeper            Kyverno
     Policy language                                             Rego                  Kubernetes-style YAML policies
     Admission validation                                        Yes                   Yes
     Mutation                                                    Supported             Supported
     Generation                                                  Supported             Supported
     Kubernetes-native authoring                                 Less direct           More direct

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 392

12/15/26, 6:48 PM                                                Interview Preparation Plan



     Senior-level answer: Gatekeeper is attractive when teams already understand Rego or need
     OPA policy consistency across multiple systems. Kyverno can be easier for Kubernetes
     administrators who prefer declarative YAML policies. I would evaluate policy complexity,
     performance, ecosystem and operational ownership.
     184. How would you implement policy-as-code in a CI/CD pipeline?
     Scenario: Developers must detect insecure Kubernetes manifests before deployment.
     Architecture




     Example checks
     # Kubernetes schema validation
     kubeconform -strict manifests/


     # Policy checks
     conftest test manifests/ -p policy/


     # Kubernetes security scanning
     trivy config manifests/


     Senior-level answer: Policy-as-code should be enforced at multiple layers: developer
     feedback, CI validation and Kubernetes admission. CI improves developer experience, while
     admission protects against deployments that bypass CI.
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 393

12/15/26, 6:48 PM                                                Interview Preparation Plan




     C. Kubernetes Secrets and encryption
     185. Are Kubernetes Secrets encrypted by default?
     Scenario: An auditor asks whether Base64-encoded Secrets are safe in etcd.
     Answer: Kubernetes Secret values are Base64-encoded in the API representation. Base64 is
     encoding, not encryption. Encryption at rest must be configured or provided by the managed
     Kubernetes platform.
     Architecture




     Commands
     kubectl get secret db-secret -o yaml
     kubectl describe secret db-secret


     Senior-level answer: I would never treat Base64 as a security control. I would enable
     encryption at rest, restrict Secret API permissions, audit access and consider an external
     secrets manager.



https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 394

12/15/26, 6:48 PM                                                Interview Preparation Plan



     186. Explain Kubernetes envelope encryption using AWS KMS or GCP Cloud
     KMS.
     Scenario: You operate EKS or GKE and need to protect sensitive Kubernetes resources at
     rest.
     Architecture




     Answer: Envelope encryption uses a data encryption key (DEK) to encrypt the Secret data
     and a key encryption key (KEK) in KMS to protect the DEK.
     AWS checks
     aws kms describe-key --key-id <KMS_KEY_ID>
     aws kms get-key-rotation-status --key-id <KMS_KEY_ID>


     GCP checks
     gcloud kms keys describe <KEY> \
         --keyring=<KEYRING> \
         --location=<LOCATION>


     gcloud kms keys versions list \
         --key=<KEY> \




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 395

12/15/26, 6:48 PM                                                Interview Preparation Plan



         --keyring=<KEYRING> \
         --location=<LOCATION>


     Senior-level answer: I would plan KMS permissions, key rotation, audit logging, availability
     and recovery. Key rotation must not make existing encrypted data inaccessible.
     187. How do you configure Kubernetes encryption at rest for Secrets?
     Scenario: You operate a self-managed Kubernetes control plane and need encrypted Secret
     storage.
     Conceptual configuration
     apiVersion: apiserver.config.k8s.io/v1
     kind: EncryptionConfiguration
     resources:
         - resources:
                    - secrets
             providers:
                    - aescbc:
                        keys:
                            - name: key1
                                secret: <BASE64_ENCODED_32_BYTE_KEY>
                    - identity: {}


     Important: This is a configuration example for an API server encryption provider. The API
     server must be started with the corresponding encryption configuration file. Protect the key
     file and plan key rotation.
     Verification concept
     kubectl get secret test-secret -o yaml


     The output alone cannot prove storage encryption. Verify the actual stored etcd value using
     a controlled administrative procedure.
     Senior-level answer: I would enable encryption, verify existing data is re-encrypted where
     necessary, protect encryption keys separately from etcd backups, and test restoration.



https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 396

12/15/26, 6:48 PM                                                Interview Preparation Plan



     188. How do you rotate Kubernetes Secrets without downtime?
     Scenario: A database password must be changed without disrupting hundreds of application
     Pods.
     Architecture




     Commands
     kubectl create secret generic db-secret \
         --from-literal=username=appuser \
         --from-literal=password='<NEW_PASSWORD>' \
         -n production \
         --dry-run=client -o yaml | kubectl apply -f -


     kubectl rollout restart deployment/payments -n production
     kubectl rollout status deployment/payments -n production


     Senior-level answer: For zero downtime, the database must temporarily accept both old and
     new credentials or support a controlled credential overlap. Update consumers, verify new
     connections and only then revoke the old credential.
     189. What is HashiCorp Vault, and how do you integrate it with Kubernetes?
     Scenario: Your applications need dynamic database credentials rather than static passwords
     stored in Kubernetes.
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 397

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Architecture




     Answer: Vault is a secrets management system that can issue, store, rotate and revoke
     credentials. Kubernetes workloads can authenticate to Vault using their ServiceAccount
     identity.
     Commands
     vault status
     vault auth list
     vault policy list
     vault secrets list
     vault read auth/kubernetes/config


     Senior-level answer: I would prefer short-lived dynamic credentials where supported. The
     design must include Vault availability, token renewal, lease expiry, authorization boundaries
     and application behavior when credential renewal fails.
     190. What is External Secrets Operator (ESO)?
     Scenario: Your organization stores production credentials in AWS Secrets Manager but
     applications consume Kubernetes Secrets.
     Architecture

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 398

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Example
     apiVersion: external-secrets.io/v1
     kind: ExternalSecret
     metadata:
         name: payments-db
         namespace: production
     spec:
         refreshInterval: 1h
         secretStoreRef:
             name: aws-secrets
             kind: SecretStore
         target:
             name: payments-db
         data:
             - secretKey: password
                    remoteRef:
                     key: production/payments
                     property: password


     Commands
     kubectl get externalsecrets -A
     kubectl describe externalsecret payments-db -n production
     kubectl get secret payments-db -n production




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 399

12/15/26, 6:48 PM                                                Interview Preparation Plan



     Senior-level answer: ESO synchronizes external values into Kubernetes Secrets. It does not
     eliminate the need for RBAC, encryption at rest, rotation handling or protection against
     unauthorized Pod creation.
     191. What is the difference between Secrets Store CSI Driver and External
     Secrets Operator?
     Scenario: Your team wants to avoid storing credentials as native Kubernetes Secrets.
     Comparison
     Feature                       Secrets Store CSI Driver                      External Secrets Operator
     Primary purpose               Mount external secrets into Pods              Sync external secrets into
                                                                                 Kubernetes Secrets
     Delivery                      Files through CSI volume                      Kubernetes Secret resources
     Rotation                      Provider and configuration dependent          Refresh synchronization
     Environment                   Usually requires application/file handling or Can be consumed through
     variables                     sync feature                                  secretKeyRef

     External store                Supported provider plugins                    Supported secret-store providers
     Architecture




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 400

12/15/26, 6:48 PM                                                Interview Preparation Plan



     Senior-level answer: If the workload can read files and we want to avoid creating native
     Kubernetes Secret objects, CSI mounting may be appropriate. If existing applications expect
     Kubernetes Secret resources, ESO may be simpler.
     192. How do you prevent Secrets from being exposed in Git repositories?
     Scenario: A developer commits a production database password to GitHub.
     Solution:
         Never commit plaintext credentials.
         Use a secret manager.
         Scan repositories.
         Use pre-commit hooks.
         Rotate exposed credentials immediately.
         Audit access and use history.
         Use encrypted secret workflows only when necessary.
     Commands
     # Detect secrets in a repository
     gitleaks detect --source . --verbose


     # Scan current working tree
     trufflehog filesystem .


     Incident response:
     1. Revoke or rotate the exposed credential.
     2. Identify affected systems and access logs.
     3. Remove the secret from active files.
     4. Review repository history and clones.
     5. Notify security and application owners.
     6. Add prevention checks to CI.


     Senior-level answer: Removing a secret from the latest commit does not make it safe.
     Assume it has been compromised and rotate it first.




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 401

12/15/26, 6:48 PM                                                Interview Preparation Plan



     193. A Secret was updated, but the application still uses the old password.
     Why?
     Scenario: You updated a Kubernetes Secret, but the application continues failing
     authentication.
     Answer:
         Environment variables are populated when a container starts.
         They do not automatically change inside a running process.
         Secret volume updates are eventually propagated, but applications must reread the files.
         Some mount patterns or applications do not reload automatically.
     Commands
     kubectl get secret db-secret -n production
     kubectl describe pod <POD>
     kubectl rollout restart deployment/payments -n production


     Senior-level answer: I would verify whether the application consumes environment variables
     or mounted files, and whether it supports dynamic reload. Then I would perform a controlled
     rollout or reload.
     194. How do you restrict access to Kubernetes Secrets using RBAC?
     Scenario: An application team can deploy workloads but should not list every Secret in the
     namespace.
     Example Role
     apiVersion: rbac.authorization.k8s.io/v1
     kind: Role
     metadata:
         name: specific-secret-reader
         namespace: production
     rules:
         - apiGroups: [""]
             resources: ["secrets"]
             resourceNames: ["payments-db"]
             verbs: ["get"]


     Commands
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 402

12/15/26, 6:48 PM                                                Interview Preparation Plan




     kubectl auth can-i get secrets \
         --resource-name=payments-db \
         -n production \
         --as=system:serviceaccount:production:app


     kubectl auth can-i list secrets \
         -n production \
         --as=system:serviceaccount:production:app


     Senior-level answer: I would also restrict who can create Pods, Jobs and Deployments.
     Permission to create arbitrary workloads can become an indirect route to consuming
     Secrets.
     195. Explain secret zero. How do you bootstrap credentials securely?
     Scenario: An application needs credentials to authenticate to Vault, but how does it obtain
     the initial Vault credential?
     Architecture




     Answer: Secret zero is the initial credential or trust mechanism needed to retrieve other
     secrets.
     Approaches:
         Kubernetes ServiceAccount authentication.
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 403

12/15/26, 6:48 PM                                                    Interview Preparation Plan



          AWS IAM Roles for Service Accounts or EKS Pod Identity.
          GCP Workload Identity Federation for GKE.
          Short-lived workload identity tokens.
          Hardware-backed or platform-managed identity where appropriate.
     Senior-level answer: I would avoid bootstrapping applications with static Vault tokens stored
     in Kubernetes Secrets. Workload identity reduces long-lived credential distribution and
     simplifies rotation.
     D. Pod security, Linux capabilities and runtime protection
     196. What are Linux capabilities in Kubernetes? Explain NET_ADMIN , NET_RAW
     and NET_BIND_SERVICE .
     Scenario: A network monitoring container needs packet inspection, but your security team
     prohibits privileged containers.
     Answer: Linux capabilities divide traditional root privileges into smaller permissions.
     Capability                             Purpose
      NET_ADMIN                             Configure network interfaces, routes and firewall settings
      NET_RAW                               Use raw and packet sockets
      NET_BIND_SERVICE                      Bind to privileged ports below 1024
      SYS_ADMIN                             Broad collection of administrative operations; highly sensitive
      SYS_PTRACE                            Trace and inspect other processes
     Example
     apiVersion: v1
     kind: Pod
     metadata:
         name: network-agent
     spec:
         containers:
             - name: agent
                    image: example/network-agent:v1
                    securityContext:
                     allowPrivilegeEscalation: false
                     capabilities:



https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 404

12/15/26, 6:48 PM                                                Interview Preparation Plan



                        drop:
                            - ALL
                        add:
                            - NET_RAW


     Commands
     kubectl exec network-agent -- id
     kubectl exec network-agent -- capsh --print
     kubectl get pod network-agent -o yaml


     Senior-level answer: I would identify the exact kernel operation the application needs and
     grant only that capability. Adding SYS_ADMIN or enabling privileged mode to fix an isolated
     permission problem is poor security practice.
     197. What is the difference between runAsUser , runAsGroup , fsGroup and
      runAsNonRoot ?

     Scenario: Your container runs as root and security requires non-root execution, but the
     application needs to write to a mounted volume.
     Example
     apiVersion: v1
     kind: Pod
     metadata:
         name: secure-app
     spec:
         securityContext:
             runAsNonRoot: true
             runAsUser: 10001
             runAsGroup: 10001
             fsGroup: 20001
         containers:
             - name: app
                    image: example/app:v1
                    securityContext:
                     allowPrivilegeEscalation: false
                     readOnlyRootFilesystem: true
                     capabilities:
                        drop:
                            - ALL



https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 405

12/15/26, 6:48 PM                                                Interview Preparation Plan



                    volumeMounts:
                     - name: data
                        mountPath: /data
         volumes:
             - name: data
                    emptyDir: {}


     Explanation:
                   : Process user ID.
             runAsUser
        runAsGroup : Primary process group.
        fsGroup : Supplemental group used for supported volume ownership and access
        behavior.
        runAsNonRoot : Requires the container process to run as a non-root user.

     Commands
     kubectl exec secure-app -- id
     kubectl exec secure-app -- sh -c 'touch /data/test'
     kubectl describe pod secure-app


     Senior-level answer: I would validate volume permissions, image user configuration and CSI
     driver behavior. fsGroup does not guarantee that every volume type or driver will change
     ownership in the same way.
     198. What is allowPrivilegeEscalation: false , and why is it important?
     Scenario: A container runs as a non-root user, but the security scanner reports privilege
     escalation is possible.
     Example
     securityContext:
         runAsNonRoot: true
         runAsUser: 10001
         allowPrivilegeEscalation: false
         capabilities:
             drop:
                    - ALL




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 406

12/15/26, 6:48 PM                                                Interview Preparation Plan



     Answer: It prevents the process from gaining additional privileges through mechanisms such
     as setuid binaries, subject to Linux security semantics.
     Commands
     kubectl get pod <POD> -o yaml
     kubectl describe pod <POD>


     Senior-level answer: Non-root execution and disabling privilege escalation are
     complementary controls. I would also drop unnecessary capabilities, enforce seccomp and
     use read-only filesystems where possible.
     199. What is seccomp, and how do you use it to secure containers?
     Scenario: A container only needs a limited set of Linux system calls, and security wants to
     reduce kernel attack surface.
     Answer: Seccomp filters restrict which system calls a process can execute.
     Example
     apiVersion: v1
     kind: Pod
     metadata:
         name: seccomp-app
     spec:
         securityContext:
             seccompProfile:
                    type: RuntimeDefault
         containers:
             - name: app
                    image: nginx


     Commands
     kubectl get pod seccomp-app -o yaml
     kubectl describe pod seccomp-app


     Senior-level answer: I would start with the runtime's default seccomp profile, observe
     application behavior and only create custom profiles when justified. Overly restrictive profiles
     can break applications in difficult-to-diagnose ways.
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 407

12/15/26, 6:48 PM                                                Interview Preparation Plan




     200. What is AppArmor, and how is it different from seccomp?
     Scenario: Your application must not write to sensitive host paths or execute unexpected
     operations.
     Answer:
         Seccomp restricts system calls.
         AppArmor applies mandatory access controls to programs, including file and capability
         access.
         SELinux provides another mandatory access-control framework based on labels and
         policy.
     Architecture




     Commands
     aa-status
     cat /proc/<PID>/attr/current
     dmesg -T | grep -i apparmor


     Senior-level answer: These controls operate at different layers and can complement each
     other. I would use the mechanisms supported by the node operating system and container
     runtime rather than assume every cluster supports identical profiles.

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 408

12/15/26, 6:48 PM                                                 Interview Preparation Plan



     201. What is Pod Security Admission? Explain Privileged, Baseline and
     Restricted policies.
     Scenario: Your company wants to enforce different security requirements for development
     and production namespaces.
     Answer:
     Profile                            Meaning
     Privileged                         Unrestricted policy
     Baseline                           Prevents known privilege escalations
     Restricted                         Stronger hardening requirements
     Architecture




     Commands
     kubectl label namespace production \
         pod-security.kubernetes.io/enforce=restricted \
         --overwrite


     kubectl label namespace development \
         pod-security.kubernetes.io/enforce=baseline \
         --overwrite



https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 409

12/15/26, 6:48 PM                                                Interview Preparation Plan




     kubectl get namespaces --show-labels


     Senior-level answer: I would roll out audit and warning modes before enforcement, identify
     incompatible workloads, then enforce gradually with controlled exceptions.
     202. A security scanner reports that a container runs as root. How do you fix it
     without breaking the application?
     Scenario: A legacy application writes files to /var/log/app and fails after you set
      runAsNonRoot .

     Investigation
     docker inspect <IMAGE>
     kubectl logs <POD>
     kubectl describe pod <POD>
     kubectl exec <POD> -- id
     kubectl exec <POD> -- ls -ld /var/log/app


     Dockerfile
     FROM python:3.12-slim


     WORKDIR /app


     RUN groupadd -g 10001 appgroup && \
             useradd -u 10001 -g appgroup appuser && \
             mkdir -p /var/log/app && \
             chown -R appuser:appgroup /app /var/log/app


     COPY . .


     USER 10001:10001


     CMD ["python", "app.py"]


     Solution:
      1. Identify files requiring write access.
      2. Assign ownership during image build or through supported volume permissions.
      3. Run with a non-root UID.
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 410

12/15/26, 6:48 PM                                                Interview Preparation Plan



       4. Test startup, logs and file writes.
       5. Apply restricted capabilities.
     Senior-level answer: I would fix the application's filesystem assumptions rather than simply
     disabling the non-root security policy.
     203. How do you prevent a container from accessing the host filesystem?
     Scenario: A security audit finds a Pod mounting /var/run/docker.sock and host
     directories.
     Risky configuration
     volumes:
         - name: host
             hostPath:
                    path: /


     Investigation
     kubectl get pods -A -o yaml | grep -A10 hostPath
     kubectl get pods -A -o yaml | grep -n docker.sock
     kubectl describe pod <POD>


     Controls:
          Avoid unnecessary hostPath .
          Restrict privileged workloads.
          Use Pod Security Admission.
          Restrict host namespaces.
          Use admission policies.
          Isolate workloads requiring host access.
     Senior-level answer: Host filesystem access can undermine container isolation. Node-level
     agents may need carefully scoped host mounts, but ordinary application workloads should
     not receive them.
     204. What is a Kubernetes security context? Explain Pod-level and container-
     level security contexts.
     Scenario: You need different security settings for a whole Pod and one container.

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 411

12/15/26, 6:48 PM                                                   Interview Preparation Plan



     Example
     apiVersion: v1
     kind: Pod
     metadata:
         name: security-context-demo
     spec:
         securityContext:
             runAsNonRoot: true
             runAsUser: 10001
             seccompProfile:
                    type: RuntimeDefault
         containers:
             - name: app
                    image: nginx
                    securityContext:
                     allowPrivilegeEscalation: false
                     readOnlyRootFilesystem: true
                     capabilities:
                        drop:
                            - ALL

## Original PDF page 412

12/15/26, 6:48 PM                                                Interview Preparation Plan



     Example
     spec:
         hostPID: false
         hostIPC: false
         hostNetwork: false


     Commands
     kubectl get pod <POD> -o yaml
     kubectl describe pod <POD>


     Senior-level answer: These options increase visibility or access to host resources and
     should not be enabled casually. Use dedicated node agents with narrowly scoped
     permissions when host inspection is genuinely necessary.

     E. Container supply-chain security
     206. How do you secure a container image from source code to production?
     Scenario: A developer pushes a vulnerable application image to a production registry.
     Architecture




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 413

12/15/26, 6:48 PM                                                Interview Preparation Plan



     Commands
     # Scan image
     trivy image myapp:v1


     # Generate SBOM
     syft myapp:v1 -o spdx-json > sbom.json


     # Inspect image metadata
     docker image inspect myapp:v1


     Senior-level answer: I would protect the entire supply chain: source review, dependency
     provenance, build isolation, vulnerability scanning, SBOM, artifact signing, registry access
     and runtime admission verification.
     207. What is an SBOM? Why is it important?
     Scenario: A critical vulnerability is announced in a common open-source library. You must
     identify all affected production services.
     Answer: A Software Bill of Materials lists the software components and dependencies
     included in an artifact.
     Architecture




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 414

12/15/26, 6:48 PM                                                Interview Preparation Plan



     Commands
     syft myapp:v1 -o cyclonedx-json > sbom.json
     trivy sbom sbom.json


     Senior-level answer: SBOMs improve vulnerability response, dependency transparency and
     compliance. They must be tied to the exact immutable artifact digest, not merely to an
     application name or mutable tag.
     208. What is image signing, and how does Cosign work?
     Scenario: An attacker pushes an untrusted image to a registry using a compromised CI
     credential.
     Answer: Image signing provides a cryptographic mechanism to verify artifact provenance
     and integrity.
     Example workflow
     # Generate signing keys
     cosign generate-key-pair


     # Sign an image
     cosign sign --key cosign.key \
         registry.example.com/payments:v1


     # Verify an image
     cosign verify --key cosign.pub \
         registry.example.com/payments:v1


     Architecture




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 415

12/15/26, 6:48 PM                                                   Interview Preparation Plan




     Senior-level answer: Sign immutable image digests, protect signing identities and verify
     signatures at deployment time. A signature alone does not prove that an artifact is secure; it
     proves a particular identity signed a particular artifact.
     209. What is the difference between image scanning and runtime security?
     Scenario: A container passes vulnerability scanning but behaves suspiciously after
     deployment.
     Answer:
     Image scanning                                              Runtime security
     Inspects image and dependencies                             Observes actual execution
     Finds known vulnerabilities                                 Detects suspicious runtime behavior
     Performed before deployment                                 Operates during workload execution
     Example: Trivy                                              Examples: Falco, runtime security agents
     Architecture




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 416

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Senior-level answer: A clean image scan does not prove safe runtime behavior. I would
     combine image scanning, admission verification, least privilege, runtime monitoring and
     incident response.
     210. What is Falco? How would you use it in Kubernetes?
     Scenario: A production Pod unexpectedly starts a shell and attempts to read sensitive host
     files.
     Architecture




     Example investigation
     kubectl get pods -A | grep -i falco
     kubectl logs -n falco <FALCO_POD>
     kubectl get events -A --sort-by=.lastTimestamp


     Answer: Falco is a runtime security tool that detects suspicious system behavior using rules
     and event sources.
     Senior-level answer: I would use runtime detection to identify behaviors such as
     unexpected shells, sensitive file access or unusual process execution. Alerts should be tuned
     to reduce false positives and connected to a defined incident response process.

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 417

12/15/26, 6:48 PM                                                Interview Preparation Plan



     211. A developer deploys an image using the latest tag. Why is this risky?
     Scenario: A deployment unexpectedly changes after a registry image is overwritten.
     Answer: latest is mutable. The same tag may point to different image content at different
     times.
     Safer approach
     containers:
         - name: app
             image: registry.example.com/app@sha256:<DIGEST>


     Commands
     docker image inspect registry.example.com/app:v1
     docker buildx imagetools inspect registry.example.com/app:v1


     Senior-level answer: Use immutable tags and preferably digest-pinned deployments. This
     improves reproducibility, auditability and rollback reliability.
     212. How do you prevent vulnerable images from being deployed into
     production?
     Scenario: A critical CVE exists in an image, and developers must not deploy affected
     versions.
     Architecture




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 418

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Commands
     trivy image --severity HIGH,CRITICAL myapp:v1


     Controls:
         Scan at build time.
         Scan registry artifacts continuously.
         Enforce admission policy.
         Use exception approvals with expiry.
         Rebuild images when base dependencies are patched.
     Senior-level answer: I would define risk-based blocking thresholds. A critical vulnerability
     may require immediate blocking, while lower-severity findings can be managed through
     documented remediation deadlines.
     213. How do you secure GitHub Actions or Jenkins credentials used for
     Kubernetes deployments?
     Scenario: A CI pipeline uses a long-lived Kubernetes admin token stored as a secret.
     Architecture




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 419

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Solution:
         Prefer workload identity or OIDC federation.
         Avoid long-lived kubeconfig credentials.
         Use dedicated deployment identities.
         Restrict target namespaces.
         Mask sensitive output.
         Rotate any exposed credentials.
         Audit pipeline permissions.
     Senior-level answer: CI/CD is a privileged control plane. I would treat pipeline identity and
     runner isolation as production security boundaries, not just build-system configuration.
     214. How do you prevent a compromised container image from being deployed?
     Scenario: An attacker compromises an image build process and pushes malicious content.
     Controls:
      1. Trusted build runners.
      2. Protected source branches.
      3. Dependency and image scanning.
      4. Build provenance and SBOM.
      5. Image signing.
      6. Registry access controls.
      7. Admission verification.
      8. Runtime detection.
     Architecture




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 420

12/15/26, 6:48 PM                                                  Interview Preparation Plan




     Senior-level answer: I would verify not only the signature but also the identity of the builder,
     source repository, commit and build process. A malicious artifact can still be signed if the
     signing pipeline itself is compromised.

     F. Enterprise Kubernetes security architecture and incident scenarios
     215. How do you design zero-trust security for Kubernetes?
     Scenario: Your company has 100 microservices across multiple teams. No service should
     automatically trust another service simply because it runs inside the cluster.
     Architecture




     Implementation layers:
     Layer                             Security control
     Identity                          OIDC and workload identity
     Authentication                    Service identity and token validation


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 421

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Authorization                     RBAC and service authorization policies
     Network                           Default-deny NetworkPolicies
     Transport                         mTLS
     Workload                          Non-root, seccomp and restricted capabilities
     Secrets                           Vault, AWS Secrets Manager or GCP Secret Manager
     Admission                         OPA Gatekeeper or Kyverno
     Monitoring                        Audit logs and runtime detection
     Senior/Principal-level answer: Zero trust means continuously verifying identity and
     authorization rather than trusting network location. I would enforce identity-based access,
     least privilege, encryption, workload isolation and continuous monitoring.
     216. A developer accidentally exposes a production Secret in application logs.
     How do you respond?
     Scenario: A database password appears in application logs and is forwarded to OpenSearch.
     Incident response architecture




     Immediate actions:
       1. Identify the exposed credential and affected systems.

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 422

12/15/26, 6:48 PM                                                Interview Preparation Plan



      2. Rotate or revoke it immediately.
      3. Determine whether the credential was used.
      4. Restrict access to affected log indices and exports.
      5. Apply appropriate retention and deletion procedures.
      6. Fix application logging.
      7. Add automated secret detection.
     Commands
     kubectl logs <POD> -n production


     # Search logs in a controlled environment
     grep -RniE 'password|token|secret|api_key' ./logs/


     # Scan repository
     gitleaks detect --source .


     Senior-level answer: Rotating the credential is the priority. Removing the log entry without
     revoking the credential is not sufficient. I would preserve incident evidence and follow the
     organization's data retention and security procedures.
     217. A Kubernetes cluster is compromised. How would you investigate and
     contain it?
     Scenario: An attacker obtains access to a Pod and attempts to access the Kubernetes API
     and other workloads.
     Architecture




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 423

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Commands
     kubectl get pods -A -o wide
     kubectl get events -A --sort-by=.lastTimestamp
     kubectl describe pod <POD>
     kubectl logs <POD>
     kubectl get serviceaccounts -A
     kubectl get rolebindings,clusterrolebindings -A


     Node investigation:
     ps aux --sort=-%cpu | head
     ss -tulnp
     sudo tcpdump -ni any
     journalctl -u kubelet -n 200


     Investigation areas:
          API audit logs.
          Unexpected ServiceAccount activity.
          Privileged Pods.
          HostPath mounts.
          Unusual outbound connections.
          Image provenance.
          Secret access.
          Node and control-plane events.
     Senior-level answer: I would coordinate with security incident response, preserve evidence,
     contain the compromised identity and workload, rotate affected credentials, and rebuild
     using trusted images and configurations. I would avoid destroying evidence before forensic
     collection unless immediate containment requires it.
     218. How do you implement security guardrails for EKS and GKE across multiple
     clusters?
     Scenario: Your company runs 30 Kubernetes clusters across AWS and GCP. Security policies
     must be consistent.
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 424

12/15/26, 6:48 PM                                                Interview Preparation Plan



     Architecture




     Standard guardrails:
         Approved container registries.
         Image digest and signature verification.
         Non-root containers.
         Restricted capabilities.
         Default-deny network policies.
         Encryption at rest.
         Workload identity.
         Namespace quotas.
         Audit logging.
         Admission policy enforcement.
         Central vulnerability monitoring.
     AWS checks
     aws eks list-clusters
     aws eks describe-cluster --name <CLUSTER>
     aws eks describe-nodegroup \
         --cluster-name <CLUSTER> \
         --nodegroup-name <NODEGROUP>


     GCP checks
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 425

12/15/26, 6:48 PM                                                Interview Preparation Plan




     gcloud container clusters list


     gcloud container clusters describe <CLUSTER> \
         --location=<LOCATION>


     Senior-level answer: I would define a common security baseline and implement cloud-
     specific controls through reusable modules and policy templates. Exceptions should have
     explicit owners, justification and expiry dates. Central governance should not remove
     application teams' ability to deploy safely.
     219. Design a secure multi-tenant Kubernetes platform using RBAC, OPA and
     NetworkPolicy.
     Scenario: Fifty engineering teams share a Kubernetes platform. Tenant A must not access
     Tenant B's applications, Secrets or network traffic.
     Architecture




     Design:
      1. Namespace isolation by tenant.
      2. Dedicated ServiceAccounts.
      3. Namespace-scoped RBAC.
      4. Admission policies restricting images and Pod security.
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 426

12/15/26, 6:48 PM                                                Interview Preparation Plan



      5. Default-deny network policies.
      6. ResourceQuota and LimitRange.
      7. Controlled Secret access.
      8. Dedicated node pools for sensitive workloads.
      9. Central audit and security monitoring.
     10. Separate clusters for tenants requiring stronger isolation.
     Example quota
     apiVersion: v1
     kind: ResourceQuota
     metadata:
         name: team-quota
         namespace: tenant-a
     spec:
         hard:
             requests.cpu: "20"
             requests.memory: 40Gi
             limits.cpu: "40"
             limits.memory: 80Gi
             pods: "100"


     Commands
     kubectl get resourcequota -A
     kubectl get networkpolicy -A
     kubectl get rolebindings -A
     kubectl get constraints
     kubectl get namespaces


     Principal-level answer: I would implement layered tenant isolation. RBAC controls API
     access, OPA controls which resources can be created, NetworkPolicy controls network
     communication, and quotas control resource consumption.
     For highly sensitive tenants, a shared cluster may not provide the required isolation
     boundary. I would use dedicated clusters or accounts where the risk justifies the additional
     operational cost.



https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 427

12/15/26, 6:48 PM                                                Interview Preparation Plan



     220. Design an end-to-end Kubernetes secrets management architecture for
     AWS and GCP.
     Scenario: Your organization runs applications on EKS and GKE. Passwords, API tokens,
     database credentials and TLS certificates must be securely delivered, rotated and audited.
     Architecture




     AWS design:
        EKS Pod Identity or IRSA for workload authentication.
        AWS Secrets Manager for application credentials.
        AWS KMS for encryption.
        External Secrets Operator or Secrets Store CSI Driver for delivery.
        CloudTrail for auditing.
        IAM policies scoped to individual secrets.
     GCP design:
        GKE Workload Identity Federation.
        Secret Manager for application credentials.
        Cloud KMS where customer-managed encryption keys are required.
        External Secrets Operator or CSI integration.
        Cloud Audit Logs.
        IAM permissions scoped to individual secrets.

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 428

12/15/26, 6:48 PM                                                Interview Preparation Plan



     AWS commands
     aws secretsmanager describe-secret \
         --secret-id production/payments


     aws kms describe-key \
         --key-id <KMS_KEY_ID>


     aws cloudtrail lookup-events \
         --lookup-attributes \
         AttributeKey=EventName,AttributeValue=GetSecretValue


     GCP commands
     gcloud secrets describe payments-db \
         --project=<PROJECT_ID>


     gcloud secrets versions list payments-db \
         --project=<PROJECT_ID>


     gcloud kms keys describe <KEY> \
         --keyring=<KEYRING> \
         --location=<LOCATION>


     Senior/Principal-level answer:
     I would avoid storing long-lived cloud credentials inside Kubernetes Secrets. Each workload
     should authenticate through its native cloud workload identity.
     Secrets should remain in the external manager as the authoritative source. Delivery should
     use a controlled synchronization or CSI mounting mechanism depending on application
     requirements. Rotation must account for application reload behavior and database credential
     overlap.
     I would also implement secret-access auditing, least-privilege IAM, encryption, automated
     rotation, incident revocation and recovery testing.

       Batch 4 complete — Questions 166–220
     Progress: 220 / 500+ questions.

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

