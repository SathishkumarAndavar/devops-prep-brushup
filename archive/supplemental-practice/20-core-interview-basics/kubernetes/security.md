# Kubernetes security: core interview question

## Q319. How do Kubernetes Roles, ClusterRoles, and bindings control access?

**Answer**

Roles grant namespaced permissions and ClusterRoles grant cluster-scoped permissions or reusable rules. RoleBindings and ClusterRoleBindings associate those permissions with users, groups, or service accounts at the corresponding scope. Start with least privilege, avoid wildcard grants, distinguish workload identity from human access, and verify effective permissions with audit logs and access tests.

**Reference:** [Kubernetes RBAC](https://kubernetes.io/docs/reference/access-authn-authz/rbac/).

## Q372. How should you use Linux capabilities in a Kubernetes Pod?

**Answer**

Linux capabilities split traditionally broad root privileges into smaller permissions. Start from the restricted baseline, drop all capabilities, and add only a specific capability the process demonstrably needs; for example, `NET_BIND_SERVICE` can allow binding a low port. Also disable privilege escalation and run as a non-root user where practical. Capabilities are not a replacement for seccomp, AppArmor/SELinux, RBAC, or network policy.

```yaml
securityContext:
  runAsNonRoot: true
  allowPrivilegeEscalation: false
  capabilities:
    drop: ["ALL"]
    add: ["NET_BIND_SERVICE"]
```

Remove even the added capability if the application can listen on an unprivileged port. Apply the security context to the container that needs it and validate it with the cluster's Pod Security policy.

**Reference:** [Kubernetes security context and capabilities](https://kubernetes.io/docs/tasks/configure-pod-container/security-context/).

## Q383. How do Kubernetes KMS encryption and Sealed Secrets protect Secret data differently?

**Answer**

Kubernetes Secret values are base64-encoded in manifests; base64 is not encryption. Configure API-server encryption at rest so data written to etcd is encrypted. With envelope encryption, the API server encrypts the object with a data-encryption key and protects that key through a KMS provider/KEK; only ciphertext is stored in etcd. Prefer the supported KMS v2 integration where available, and plan key access, rotation, backups, and restore testing.

Sealed Secrets addresses a different boundary: `kubeseal` encrypts a Secret manifest with the controller's public certificate so the encrypted `SealedSecret` can be stored in Git; the in-cluster controller decrypts it into a normal Kubernetes Secret. The Secret is plaintext in API-server memory after decryption and still requires RBAC and at-rest encryption. Protect and back up the controller's private keys, and use the narrowest supported sealing scope.

```mermaid
flowchart LR
    PLAIN[Secret manifest] -->|kubeseal public key| SEALED[Encrypted SealedSecret in Git]
    SEALED --> CTRL[Sealed Secrets controller]
    CTRL -->|controller private key decrypts| API[API server receives Kubernetes Secret]
    API -->|KMS envelope encryption| ETCD[(etcd stores ciphertext)]
    KMS[KMS protects data-encryption key] <--> API
    ETCD -->|authorized read: decrypt via API server| API
```

Sealed Secrets protects source-controlled manifests; KMS encryption protects persisted API objects. Neither replaces least-privilege RBAC, transport security, key management, or secret rotation.

**References:** [Encrypting Kubernetes API data at rest](https://kubernetes.io/docs/tasks/administer-cluster/encrypt-data/), [KMS provider](https://kubernetes.io/docs/tasks/administer-cluster/kms-provider/), and [Sealed Secrets](https://github.com/bitnami/sealed-secrets).
