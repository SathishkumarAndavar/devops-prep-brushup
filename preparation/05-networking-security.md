# Networking and security: follow the packet and the identity

## Request path

```mermaid
flowchart LR
    C[Client] --> DNS[DNS resolver]
    DNS --> EDGE[CDN / WAF]
    EDGE --> LB[Load balancer]
    LB --> GW[Ingress / API gateway]
    GW --> SVC[Kubernetes Service]
    SVC --> POD[Ready Pod]
    POD --> DEP[Database or dependency]
    ID[Workload identity] -. credentials and authorization .-> POD
    SEC[Secret manager / KMS] -. short-lived secret material .-> POD
    POL[Network and admission policy] -. limits allowed paths .-> GW
    POL -. limits allowed paths .-> POD
```

## DNS, TCP, and TLS explanation

```mermaid
sequenceDiagram
    autonumber
    participant C as Client
    participant R as DNS resolver
    participant LB as Load balancer
    participant G as Gateway
    participant P as Pod

    C->>R: Resolve service.example
    R-->>C: Address list + TTL
    C->>LB: TCP SYN / SYN-ACK / ACK
    C->>LB: TLS ClientHello
    LB-->>C: Certificate, key exchange, and Finished
    C->>G: HTTP request (host and path)
    G->>P: Re-encrypted or trusted in-cluster request
    P-->>G: Response
    G-->>C: Response
```

1. The client checks local/browser/OS caches, then queries a configured resolver if it needs an address.
2. The resolver may answer from cache or query authoritative DNS. TTL controls how long cached answers may be reused; it does not guarantee instant global failover.
3. The client opens a transport connection to the selected address. TCP success proves only that the network path and listening endpoint permit a connection.
4. TLS negotiates cryptographic parameters and proves server identity using a certificate chain and client trust store. Certificate expiry, hostname mismatch, or an incomplete chain is a certificate result, not a network-route failure.
5. HTTP routing then uses host, path, method, authentication, and gateway policy. A successful handshake can still be followed by 401, 403, 404, 429, 503, or application timeout.

When answering, distinguish the OSI-ish hop, where it failed, and what evidence proves that conclusion:

| Symptom | Strong evidence | Next check |
|---|---|---|
| Name cannot be resolved | Resolver-specific error, no answer, NXDOMAIN | Search domain, resolver, split-horizon DNS, stale cache |
| TCP connect times out | SYN retransmits or no SYN-ACK | Route, security rule, load-balancer health, endpoint, listener |
| Connection resets | RST arrives from a named hop or packet capture | Listener state, firewall, proxy, connection limits |
| TLS fails | Protocol/version/chain/hostname error | Trust store, certificate SAN, expiry, TLS policy, proxy interception |
| HTTP 5xx | Gateway/app trace and upstream status | Backends, readiness, timeouts, dependencies, recent changes |

## Identity and authorization

```mermaid
flowchart LR
    HUMAN[Human / federated identity] --> IDP[Identity provider]
    IDP -->|OIDC or SAML assertion| EDGE[Gateway / broker]
    WORKLOAD[Workload] -->|short-lived credential| IAM[Cloud workload identity]
    EDGE --> RBAC[Role or policy evaluation]
    IAM --> RBAC
    RBAC --> RESOURCE[Resource, namespace, data, or API]
```

Describe identity as a chain of **principal + authentication + authorization + resource scope + audit trail**. A service account name is not enough: explain audience, token lifetime, issuer trust, role binding, namespace scope, network reachability, and revoke/rotate behavior.

For a security interview, cover both **authentication** and **authorization**:

- Authentication establishes who is making the request.
- Authorization decides whether that principal may perform the action on that resource.
- Network policy limits where traffic may start and which destination it may reach.
- Admission policy prevents unsafe configuration before it becomes desired state.
- Runtime controls detect or stop behavior after a workload starts.

## TLS termination and trust boundaries

```mermaid
flowchart LR
    CLIENT[Client] -->|TLS| EDGE[CDN / load balancer]
    EDGE -->|TLS or trusted private transport| GW[Ingress or gateway]
    GW -->|mTLS or private service policy| SVC[Application service]
    SVC -->|TLS| DATA[(Managed database or API)]
```

State where TLS terminates, whether re-encryption is required, how certificates are issued and renewed, and which identity is validated at each boundary. Do not assume encryption in transit plus private addressing alone proves workload authorization.

## Cloud network design questions

- Which subnets are public, private, or isolated, and what routes/NAT/egress controls apply?
- How do workloads reach object storage, control-plane APIs, databases, and on-premises systems privately?
- Where does TLS terminate, and where is traffic encrypted again?
- Which layer owns DNS, health checks, retries, and connection draining?
- How are CIDR overlap, route propagation, MTU, asymmetric routing, and security group rules tested?
- What changes during a region or VPN/interconnect failure?

## Security review checklist

| Question | What to specify |
|---|---|
| Who can access it? | Principal, identity provider, role/policy, audience, and session duration |
| What is allowed? | Exact resource, action, method, namespace, and data scope |
| Which paths are reachable? | Source/destination, protocol, port, ingress/egress, and private/public boundary |
| How are secrets delivered? | Secret manager, workload identity, delivery timing, rotation, and audit |
| What happens after compromise? | Credential revocation, isolation, key/secret rotation, evidence preservation |
| How is change prevented? | Branch review, policy, admission, signed artifacts, and drift detection |
| How do you prove control? | Configuration, logs, metrics, test evidence, audit trail, and review owner |

## Security control map

| Layer | Controls | Interview detail |
|---|---|---|
| Identity | SSO, RBAC/IAM, workload identity, short-lived credentials | Name principal, scope, token lifetime, and audit trail |
| Network | segmentation, security groups/firewalls, NetworkPolicy, private endpoints | Default-deny where practical; state allowed flows explicitly |
| Workload | least privilege, non-root, capabilities, resource boundaries | Explain admission policy and runtime detection |
| Supply chain | trusted build, dependency scan, SBOM, signing, provenance | Promote immutable artifacts and verify signatures at deploy time |
| Secrets | secret manager, KMS, rotation, access audit | Avoid baking secrets into images, manifests, logs, or CI output |
| Data | encryption in transit/at rest, key access, backup protection | Test key recovery and restore, not only encryption enablement |

## Troubleshooting order

Check the failing hop from nearest to farthest: process/listener → Pod IP → Service/endpoints → DNS → NetworkPolicy/CNI → ingress/load balancer → route/firewall → remote dependency. Compare a working and failing path, capture timestamps, and change one variable at a time.

```mermaid
flowchart TD
    S[Confirm scope and customer impact] --> L{Listener and local process healthy?}
    L -- No --> FIX1[Restart/configuration/dependency repair]
    L -- Yes --> N{Pod or host network reachable?}
    N -- No --> FIX2[Route, firewall, CNI, and security policy]
    N -- Yes --> D{DNS and TLS correct?}
    D -- No --> FIX3[Resolver, certificate, trust, and SNI]
    D -- Yes --> E{Service and endpoints/health correct?}
    E -- No --> FIX4[Readiness, EndpointSlice, health check, and draining]
    E -- Yes --> U{Dependency and application response healthy?}
    U -- No --> FIX5[Timeout, retry, saturation, and dependency isolation]
    U -- Yes --> V[Verify SLI and preserve evidence]
```

Use mitigation first when impact is clear and the action is reversible. Preserve packet/TCP/TLS evidence or trace IDs for the review, but never copy secrets or private payloads into interview notes.

Related: [cloud networking question bank](../phase-2-cloud-platform-sre-and-architecture/10-terraform-aws-gcp-networking/README.md), [DNS/TLS source diagrams](../source-materials/visuals/README.md), [Kubernetes operations](04-kubernetes.md).
