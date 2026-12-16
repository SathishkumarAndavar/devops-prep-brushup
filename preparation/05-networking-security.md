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

1. The client checks local/browser/OS caches, then queries a configured resolver if it needs an address.
2. The resolver may answer from cache or query authoritative DNS. TTL controls how long cached answers may be reused; it does not guarantee instant global failover.
3. The client opens a transport connection to the selected address. For TCP, connection establishment and routing/firewall policy must succeed.
4. TLS negotiates cryptographic parameters and proves server identity using a certificate chain and client trust store. Mutual TLS adds client identity verification where configured.
5. HTTP request routing then uses host/path and gateway policy. A TLS handshake can succeed while the application route or dependency still fails.

## Cloud network design questions

- Which subnets are public, private, or isolated, and what routes/NAT/egress controls apply?
- How do workloads reach object storage, control-plane APIs, databases, and on-premises systems privately?
- Where does TLS terminate, and where is traffic encrypted again?
- Which layer owns DNS, health checks, retries, and connection draining?
- How are CIDR overlap, route propagation, MTU, asymmetric routing, and security group rules tested?
- What changes during a region or VPN/interconnect failure?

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

Related: [cloud networking question bank](../phase-2-cloud-platform-sre-and-architecture/10-terraform-aws-gcp-networking/README.md), [DNS/TLS source diagrams](../source-materials/visuals/README.md), [Kubernetes operations](04-kubernetes.md).
