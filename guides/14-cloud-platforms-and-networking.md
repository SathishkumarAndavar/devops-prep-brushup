# Cloud platforms and networking: AWS, Google Cloud (GCP), and Azure

Use this guide to move from cloud vocabulary to a design answer. Start with the workload and failure boundary, map the capability to each provider, then explain the network path and operational trade-offs. Product names are comparable building blocks, not exact feature equivalents; confirm regional availability, limits, and pricing before implementation.

## Question route

```mermaid
flowchart LR
    NEED[Workload requirements] --> PROVIDER[Choose provider from constraints]
    PROVIDER --> COMPUTE[Compute and Kubernetes]
    COMPUTE --> NETWORK[Network boundaries and paths]
    NETWORK --> DATA[Storage and databases]
    DATA --> IAM[Identity and security]
    IAM --> COST[Cost, observability, and failure tests]
    COST --> MOCK[Explain trade-offs and evidence]
```

For each design, state: **customer need → workload shape → provider services → network path → identity boundary → failure behavior → cost and recovery test**.

## 1. Cloud services at a glance

| Capability | AWS | Google Cloud | Microsoft Azure | Interview distinction |
|---|---|---|---|---|
| Resource hierarchy | Organizations → accounts → organizational units | Organization → folders → projects | Management groups → subscriptions → resource groups | Explain the boundary for billing, policy, IAM, and blast radius; do not treat a project/account as only a naming container. |
| Virtual network | Amazon VPC, regional; subnets are tied to Availability Zones | VPC network is global; subnets are regional | Virtual Network is regional; subnets belong to a VNet | Scope changes address planning, route design, and regional expansion. |
| Virtual machines | EC2 | Compute Engine | Azure Virtual Machines | Compare architecture, CPU/memory, network and disk performance, accelerators, quota, and price for the exact region and workload. |
| Managed Kubernetes | EKS | GKE | AKS | Compare control-plane model, node provisioning, identity integration, upgrades, network plugin, autoscaling, and operational ownership. |
| Object storage | S3 | Cloud Storage (GCS) | Blob Storage | Compare consistency/API needs, lifecycle, versioning, retention, replication, egress, and recovery—not just $/GB. |
| Block storage | EBS | Persistent Disk / Hyperdisk | Managed Disks | Check attachment mode, performance provisioning, zone coupling, snapshot behavior, and workload failover. |
| Shared file storage | EFS / FSx families | Filestore / managed file options | Azure Files / managed file options | Verify protocol, throughput, latency, identity, and cross-zone/region behavior. |
| Relational database | RDS / Aurora | Cloud SQL / AlloyDB / Spanner (different models) | Azure SQL / Azure Database services | Separate compatibility, transaction model, scaling model, HA, backup, and failover guarantees. |
| Identity | IAM roles and policies; IAM Identity Center | Cloud IAM; Workload Identity Federation | Microsoft Entra ID and Azure RBAC | Compare principal, scope, token/session lifetime, federation, policy evaluation, and audit evidence. |
| DNS | Route 53 | Cloud DNS | Azure DNS | DNS returns records and policy-based answers; it does not instantly move existing client connections. |
| Layer 4/7 load balancing | ELB: ALB, NLB, GWLB | Cloud Load Balancing | Azure Load Balancer, Application Gateway, Front Door | Identify scope (regional/global), layer, health model, TLS boundary, client IP behavior, and connection draining. |
| Private service access | VPC endpoints / PrivateLink | Private Service Connect / Private Google Access patterns | Private Link / service endpoints | Distinguish private service access from general internet egress and from VPC/VNet peering. |
| Hybrid connectivity | Site-to-Site VPN / Direct Connect / Transit Gateway | Cloud VPN / Cloud Interconnect / Cloud Router | VPN Gateway / ExpressRoute / Virtual WAN | Cover BGP, route propagation, redundancy, CIDR overlap, encryption, and failover convergence. |
| Infrastructure as code | CloudFormation / CDK; Terraform | Config Connector / Deployment Manager legacy context; Terraform | ARM/Bicep; Terraform | State, drift, dependency ordering, policy checks, secret handling, and provider-specific escape hatches matter more than syntax. |

<a id="provider-choice"></a>
### Provider choice: answer with constraints, not slogans

There is no universally best provider. Start with mandatory services, data location and compliance, existing identity and operations skills, latency, service quotas, support, and total cost for the real architecture. A Microsoft identity and licensing footprint may make Azure integration valuable; an existing AWS estate may reduce migration and operating friction; GKE, BigQuery, or another Google service may fit a workload-specific requirement. Validate the actual service and region instead of repeating a provider stereotype.

A useful comparison is a small proof of architecture: deploy the same representative workload, establish equivalent security and availability targets, measure performance and cost, exercise a regional or dependency failure, then compare operating effort and exit options.

<a id="aws"></a>
## 2. AWS: the interview map

### Organization, compute, and data

- **Account boundary:** use Organizations/OUs and accounts to separate environments, teams, policy, and blast radius; centralize identity and audit without turning every workload into one shared account.
- **Compute:** EC2 for VM control; EKS for managed Kubernetes control plane; ECS for AWS-integrated container orchestration; Lambda for event-driven functions. Choose from runtime and operational requirements.
- **Storage:** S3 for object data, EBS for zonal block devices, EFS for shared file workloads, and purpose-built services for specialized needs. Plan lifecycle, encryption, retention, replication, and restore.
- **Data:** RDS/Aurora for managed relational patterns; DynamoDB for key-value/document access patterns; OpenSearch for search. Select based on access pattern and consistency, not brand familiarity.
- **Identity:** workload roles and temporary credentials; avoid static access keys in images, repositories, or Kubernetes Secrets.

<a id="aws-networking"></a>
### VPC packet path

```mermaid
flowchart LR
    USER[Internet client] --> EDGE[Route 53 / CloudFront / WAF]
    EDGE --> ALB[ALB or NLB]
    ALB --> PUB[Public subnet in AZ]
    PUB --> APP[Private app subnets across AZs]
    APP --> DATA[Private data subnet]
    APP --> NAT[NAT Gateway per active AZ]
    NAT --> OUT[Approved internet egress]
    APP --> VPCE[VPC endpoint]
    VPCE --> S3[S3 or supported AWS service]
    ONPREM[On-premises] <-->|VPN / Direct Connect + BGP| TGW[Transit Gateway]
    TGW --> APP
```

A VPC is regional and spans its Availability Zones; each subnet lives in one AZ. A subnet is public only when its route table sends traffic to an Internet Gateway and the workload has the required address/security configuration. A private subnet can use a NAT Gateway for outbound connections without accepting unsolicited internet-initiated connections. For resilient egress, place NAT capacity and routing per active AZ and understand cross-AZ data charges and failure behavior. Security Groups are stateful controls on network interfaces; Network ACLs are stateless subnet-level controls. Use VPC endpoints to reach supported services privately where appropriate.

<a id="aws-questions"></a>
### AWS networking questions and answer cues

1. **Public vs private subnet?** Explain the route table and Internet Gateway path, address assignment, security group, and whether the flow is inbound or outbound. The subnet name alone proves nothing.
2. **Private instances need package downloads. What do you build?** NAT egress or a controlled proxy, route per subnet/AZ, egress policy, DNS, monitoring, and a plan for NAT failure/cost. Keep unsolicited inbound blocked.
3. **Two VPCs need to communicate. Peering or Transit Gateway?** Peering is direct and does not provide transitive routing. A Transit Gateway centralizes many VPC/on-prem attachments and route domains; model route propagation, inspection, quotas, and failure scope.
4. **How do you access S3 privately?** Evaluate an S3 gateway endpoint or other supported private endpoint path, route/policy behavior, bucket policy conditions, and DNS. Confirm the workload cannot fall back to an unintended public route.
5. **How do you connect to a data center?** Compare VPN and Direct Connect, redundancy, BGP route exchange, encryption requirements, overlapping CIDRs, route filtering, and tested failover.
6. **ALB or NLB?** Choose by HTTP-aware routing/TLS features versus high-performance Layer 4 behavior and protocol needs. Include health checks, client IP, target registration, TLS termination, and draining.

### VPC Flow Logs, ENIs, and interface endpoints

VPC Flow Logs can be enabled at VPC, subnet, or network-interface scope to observe IP flow metadata and accepted/rejected outcomes. They help investigate routes and security rules, but are not packet captures: they omit payload and do not establish application-level success. Account for aggregation and delivery delay, `SKIPDATA`, selected fields, and the difference between flow visibility and an application trace.

An EC2 Elastic Network Interface (ENI) is a virtual network card attached to an instance in one Availability Zone, carrying addresses and security-group associations. An interface VPC endpoint uses endpoint ENIs in selected subnets to provide private connectivity to a supported service through AWS PrivateLink. A gateway endpoint, commonly used for S3 or DynamoDB, is instead attached through route tables. Check private DNS, endpoint policy, security groups, service policy, and route selection.

### AWS IAM policies and Organizations guardrails

An inline IAM policy is embedded in one identity and has a one-to-one relationship with that user, group, or role. Customer-managed policies are standalone and reusable; AWS-managed policies are maintained by AWS. Use managed policies for shared permission sets and governance, and inline policies only when the permissions intentionally belong to one identity.

An Organizations Service Control Policy (SCP) sets a maximum-permissions guardrail for principals in member accounts; it does not grant permissions. An action must still be allowed by the applicable identity/resource policies and not denied by organization guardrails. SCPs do not affect principals in the management account. Test inherited policy effects in a member account before attaching a restrictive SCP broadly.

<a id="gcp"></a>
## 3. Google Cloud: the interview map

### Resource hierarchy, compute, and data

- **Project boundary:** projects group APIs, resources, IAM, quotas, and billing attribution. Use folders and organization policies to create governed environment/team boundaries.
- **Compute:** Compute Engine for VMs, GKE for Kubernetes, Cloud Run for managed containers, and Cloud Functions for function-oriented event workloads. Compare responsibility boundaries and scaling behavior.
- **Storage:** Cloud Storage for objects, Persistent Disk/Hyperdisk for block workloads, and Filestore for managed file access. Align bucket location, class, retention, lifecycle, replication, and access policy.
- **Data:** Cloud SQL for managed relational databases; BigQuery for analytics; Spanner for horizontally scalable relational workloads with distributed consistency trade-offs; Firestore/Bigtable for different access patterns.
- **Identity:** service accounts and workload identity federation; for GKE use Workload Identity Federation for GKE instead of long-lived service-account key files.

<a id="gcp-networking"></a>
### VPC packet path

```mermaid
flowchart LR
    USER[Client] --> DNS[Cloud DNS / global load balancer]
    DNS --> LB[External Application or Network Load Balancer]
    LB --> GKE[GKE or VM backends in regional subnets]
    GKE --> DB[Private database/service]
    GKE --> NAT[Cloud NAT for outbound internet]
    NAT --> OUT[Internet egress]
    GKE --> PSC[Private Service Connect / private Google API path]
    PSC --> API[Supported Google API or service]
    ONPREM[On-premises] <-->|Cloud VPN or Interconnect + Cloud Router/BGP| VPC[Global VPC]
    VPC --> GKE
```

A Google Cloud VPC network is global; its subnets are regional. Routes and VPC firewall rules are network-level resources, while subnet IP ranges are regional. Cloud NAT provides outbound translation for eligible resources without assigning external IPs; it does not allow unsolicited inbound connections. VPC firewall rules are stateful. Shared VPC lets a host project own network resources that service projects use. Private Service Connect and private access patterns solve different private-connectivity problems; select the one matching producer/consumer ownership and API access.

<a id="gcp-questions"></a>
### Google Cloud networking questions and answer cues

1. **What is unusual about Google Cloud VPC scope?** The VPC network is global while subnets are regional. Explain how this affects shared routing/address planning, and still separate regional failure domains.
2. **How does a private VM reach the internet?** Use Cloud NAT or an approved proxy with routes, egress policy, DNS, and logging. Cloud NAT is outbound translation, not an inbound firewall opening.
3. **How do GKE Pods reach Cloud Storage without keys?** Bind a Kubernetes identity through Workload Identity Federation for GKE, grant narrow IAM permissions, and validate the principal and access in audit logs.
4. **Shared VPC: what belongs in the host project?** Network/subnets and central network policy are managed in the host project; service projects host workloads attached to delegated subnets. Explain IAM ownership and team boundaries.
5. **Cloud VPN or Cloud Interconnect?** Compare encrypted tunnel over the internet versus dedicated connectivity, throughput/latency needs, BGP, redundant attachments, cost, and failover.
6. **Global load balancer: what does “global” not guarantee?** It does not remove backend health, regional capacity, DNS/client caching, session, data consistency, quota, or failover testing requirements.

### Private Service Connect (PSC)

PSC provides service-oriented private connectivity between a consumer VPC and Google-managed or published producer services, without peering the two entire VPCs. Consumers use PSC endpoints for Layer 4 access or PSC backends when load-balancer features are required; producers publish services through service attachments. PSC interfaces support service-to-consumer connection initiation in supported designs. PSC also provides private endpoints for Google APIs.

```mermaid
flowchart LR
    CONSUMER[Consumer workload] --> ENDPOINT[Internal PSC endpoint or backend]
    ENDPOINT --> PRODUCER[Google-managed service or producer service attachment]
    PRODUCER --> SERVICE[Managed service / published application]
    PRODUCER -. producer-initiated flow where supported .-> INTERFACE[PSC interface into consumer VPC]
```

Choose the PSC feature by traffic direction and required load-balancer behavior. Plan endpoint address allocation, DNS, producer acceptance, service IAM/policy, and regional/global-access requirements. PSC is not general VPC peering or transitive routing; private reachability still needs service authorization and a valid return path.

### Google Cloud service fundamentals

| Service | Core interview distinction |
|---|---|
| **Cloud Spanner** | Distributed relational database with transactions and horizontal scale. Compare it with Cloud SQL for conventional relational workloads, Bigtable for wide-column/key access, and BigQuery for analytics. Design keys to avoid hot ranges and choose regional configuration from latency, availability, and residency requirements. |
| **Apigee** | API management layer with API proxies between clients and backend services. Know ProxyEndpoint vs TargetEndpoint, policy-based authentication and traffic controls, API products, environments/revisions, analytics, and fault handling. |
| **Cloud DNS** | Managed authoritative public and VPC-scoped private zones, plus forwarding and peering patterns. DNS visibility is separate from network reachability; verify zone association, forwarding path, record/TTL, resolver, and IAM. |
| **Pub/Sub** | Asynchronous topic/subscription messaging. Consumers acknowledge after successful processing; retries can duplicate delivery, so handlers should be idempotent and dead-letter/backlog behavior should be monitored. |
| **Cloud Run** | Managed container application platform. Distinguish request-serving services from jobs and compare with GKE or Compute Engine based on control, runtime, scaling, and operational needs. |
| **BigQuery** | Analytical warehouse for large-scale queries. Separate analytical workloads from transactional application databases and design ingestion freshness, query cost, and access controls. |

Focused practice for these services is available in the [Google Cloud topic question bank](../read.html?path=question-library/topics/cloud/gcp/README.md). Official references: [Spanner transactions](https://docs.cloud.google.com/spanner/docs/transactions), [Spanner schema design](https://docs.cloud.google.com/spanner/docs/schema-design), [Apigee API proxies](https://docs.cloud.google.com/apigee/docs/api-platform/fundamentals/understanding-apis-and-api-proxies), [Cloud DNS overview](https://docs.cloud.google.com/dns/docs/overview), [Cloud DNS server policies](https://docs.cloud.google.com/dns/docs/server-policies-overview), [Pub/Sub overview](https://docs.cloud.google.com/pubsub/docs/overview), and [Cloud Run overview](https://docs.cloud.google.com/run/docs/overview/what-is-cloud-run).

### Workload Identity Federation pools and access

A workload identity pool groups external identities; a provider configures trust in an OIDC/SAML issuer or AWS and maps token claims into Google attributes. Use attribute conditions to restrict which external principals may exchange tokens. Then grant IAM access directly to the federated principal or let it impersonate a service account with `roles/iam.workloadIdentityUser`; grant that service account only the permissions needed on the target resource.

```mermaid
flowchart LR
    EXT[External workload / CI identity] -->|OIDC or SAML token| PROVIDER[Provider validates issuer, audience, claims]
    PROVIDER --> POOL[Workload identity pool and attribute mapping]
    POOL -->|direct IAM binding| RESOURCE[Target resource]
    POOL -->|optional impersonation| SA[Service account]
    SA -->|least-privilege IAM role| RESOURCE
```

This is short-lived federation, not anonymous access. Lock down issuer, audience, subject/repository claims, mapping, and conditions; audit the resulting principal and test denied access as well as the intended operation. Avoid service-account key files.

### Organization Policy guardrails

Google Cloud Organization Policy applies constraints through the organization, folder, and project hierarchy, such as allowed locations or restricted sharing domains. IAM answers who can take an action; Organization Policy constrains how resources may be configured. A constraint does not grant IAM access. Review inheritance and overrides, test policies on a lower-level project, and define a controlled exception process.

<a id="provider-comparison"></a>
## 4. AWS vs GCP (Google Cloud) vs Azure: compare the network model

| Design question | AWS | Google Cloud | Azure | What to say in an interview |
|---|---|---|---|---|
| Network scope | VPC is regional; subnets are AZ-scoped | VPC is global; subnets are regional | VNet is regional; subnets are VNet-scoped | State scope first, then show region/AZ failure domains. |
| Route configuration | Route tables associate with subnets; routes select targets | VPC routes apply within the VPC; dynamic routing can be regional or global depending on mode | Route tables (UDRs) associate with subnets; system/BGP routes also participate | Explain longest-prefix/route precedence, propagation, and the actual next hop. |
| Stateful network policy | Security Groups; NACLs are stateless | VPC firewall rules and hierarchical firewall policies | NSGs; Azure Firewall for centralized inspection patterns | Distinguish stateful policy, subnet/NIC attachment, priority, and default rules. |
| Outbound internet | NAT Gateway or proxy; often design per AZ | Cloud NAT or proxy for eligible resources | NAT Gateway or firewall/proxy | Outbound translation is not the same as inbound exposure. Include egress allow-list and cost. |
| Private managed-service access | VPC endpoints / PrivateLink | Private Service Connect and private API access patterns | Private Link / service endpoints | Check DNS, endpoint policy, route, producer ownership, and whether traffic leaves the private boundary. |
| Hybrid private connectivity | Site-to-Site VPN, Direct Connect, Transit Gateway | Cloud VPN, Cloud Interconnect, Cloud Router | VPN Gateway, ExpressRoute, Virtual WAN | Compare BGP, throughput, encryption, redundancy, CIDR overlap, and tested failover. |
| Shared network model | Shared VPC (via account/network constructs) and Transit Gateway | Shared VPC host/service projects | Hub-spoke with Virtual WAN or network hub patterns | Show who owns CIDR, route changes, firewall policy, and incident response. |
| L4/L7 edge services | NLB / ALB / CloudFront | Network/Application Load Balancing / Cloud CDN | Azure Load Balancer / Application Gateway / Front Door | Describe layer and scope instead of assuming names map one-to-one. |

### Azure packet path: public edge, private workload, and hybrid route

```mermaid
flowchart LR
    CLIENT[Internet client] --> DNS[Azure DNS]
    DNS --> FRONT[Front Door / WAF for global edge]
    FRONT --> APPGW[Application Gateway or regional load balancer]
    APPGW --> APP[Private app subnet: VM / AKS]
    NSG[NSG policy at subnet or NIC] -. allows required flows .-> APP
    APP --> PEP[Private Endpoint / Private Link]
    PEP --> PaaS[Private PaaS service]
    APP --> NAT[NAT Gateway or controlled firewall egress]
    NAT --> OUT[Approved outbound destination]
    ONPREM[On-premises] <-->|ExpressRoute or VPN Gateway + BGP| HUB[Hub VNet / Virtual WAN]
    HUB --> SPOKE[Spoke VNet / workload subnet]
    UDR[UDR route table] -. steers traffic .-> SPOKE
```

The exact path depends on whether the service is regional or global, and whether ingress or egress inspection is required. Verify DNS resolution for private endpoints, subnet delegation/endpoint requirements, NSG and route precedence, firewall path symmetry, and BGP propagation. A private endpoint is a private service interface; it does not by itself prove the client has authorization.

**Practical comparison prompt:** “A service is deployed in two regions, uses private workloads, and must access object storage and an on-prem database. Compare AWS, Google Cloud, and Azure.” Structure the response this way:

1. Place each region and failure domain; allocate non-overlapping CIDRs with growth room.
2. Draw ingress, east-west, private API/object access, outbound egress, and on-prem paths separately.
3. Map each path to a provider service and identity policy; do not use public internet paths just because a private one is harder to configure.
4. Define DNS/traffic failover, health checks, data replication, and what happens to existing connections.
5. Estimate cross-zone/region and egress cost, then test region loss, route withdrawal, identity failure, and dependency recovery.

## VPN types: topology, protocol, routing, and high availability

First distinguish **what is connected** from **how the tunnel is built**. Site-to-site and client-to-site describe topology; IPsec/IKE, TLS-based OpenVPN/SSTP, and WireGuard describe protocol choices. Route-based versus policy-based describes how traffic selectors and routes feed the tunnel. These are related choices, not one flat list of mutually exclusive VPN products.

| Type / design choice | Connects | Typical use | Details interviewers expect |
|---|---|---|---|
| Site-to-site (S2S) | Network gateway to network gateway | Branch/on-prem to cloud or cloud-to-cloud | IPsec/IKE, non-overlapping CIDRs, route-based interfaces, redundant tunnels, static routes or BGP |
| Client-to-site / point-to-site (P2S) | Individual laptop/user to a private network gateway | Remote worker or administrator access | Per-user/device identity, MFA, client routes, split/full tunnel, endpoint posture, revocation, DNS and access policy |
| VNet/VPC-to-VNet/VPC | Cloud gateway to cloud gateway | Private connectivity between isolated cloud networks | IPsec/IKE tunnel, route exchange, CIDR overlap, gateway limits, and whether native peering is a better fit |
| Host-to-host | One machine to another | Narrow server-to-server or administrative use | Host identity, local routing/firewall, key rotation, and operational scaling |
| Mesh/overlay VPN | Many endpoints form a managed logical network | Distributed hosts, dev/test, or edge devices | Identity-based membership, key distribution, route advertisement, central coordination, and subnet access controls |
| Dedicated private circuit | Network to network over a provider/private carrier path | Predictable higher-volume hybrid traffic | It is not a VPN by itself; add encryption separately if required. A VPN can provide encrypted backup over a separate path. |

**Protocol and route choices:**

- **IPsec/IKE:** Common for gateway-to-gateway S2S. IKE authenticates peers and negotiates security associations; ESP carries protected traffic. NAT traversal, phase/SA lifetime, traffic selectors, and MTU/MSS can affect connectivity.
- **TLS VPN:** OpenVPN and SSTP use TLS-based client or gateway tunnels; firewall traversal and client compatibility can be useful. TLS transport does not replace user identity, MFA, route policy, or endpoint authorization.
- **WireGuard:** A modern VPN protocol often used for host or mesh overlays. It is a protocol, not a topology; evaluate key/identity lifecycle, route management, and platform integration.
- **Policy-based vs route-based IPsec:** Policy-based tunnels match configured traffic selectors; route-based tunnels attach to a virtual interface/tunnel so normal routing can select the path. Vendor capabilities and cloud products differ.
- **Static vs dynamic routing:** Static routes are simple for small stable prefixes. BGP can exchange routes and support path/failover policy across redundant links; filtering, preferences, convergence, and asymmetric paths still need design.

```mermaid
flowchart LR
    USER[Remote users / devices] -->|P2S: TLS or IPsec client tunnel| VPN[VPN gateway / access edge]
    BRANCH[Branch or data center] -->|S2S: redundant IPsec tunnels| GW[Cloud VPN gateway]
    GW <-->|BGP or static routes| ROUTER[Cloud router / route tables]
    VPN --> ROUTER
    ROUTER --> PRIVATE[Private workload subnets]
    PRIVATE --> POLICY[Firewall, security group, and identity policy]
    POLICY --> APP[Authorized application]
    DIRECT[Dedicated private circuit] -->|Separate underlay, optional VPN encryption| ROUTER
    HEALTH[DPD, tunnel metrics, BGP state, packet loss, MTU] -. validate and fail over .-> GW
```

**Cross-cloud facts:** AWS Site-to-Site VPN connections provide two tunnels; dynamic BGP or static routing depends on the gateway/device configuration. Google Cloud VPN is site-to-site IPsec: HA VPN uses dynamic BGP, while Classic VPN supports static routing; Cloud VPN is not a remote-user client VPN service. Azure VPN Gateway supports site-to-site, point-to-site, and VNet-to-VNet scenarios; ExpressRoute is private connectivity rather than an Internet VPN. Product limits and supported protocols vary by SKU and release, so verify the actual gateway documentation.

### VPN interviewer questions

1. **Which VPN type would you choose for branch offices, individual remote engineers, and two cloud VPCs?**

   Use S2S IPsec for network gateways at branch/on-prem edges, P2S/client VPN for individual devices with per-user identity and MFA, and gateway-to-gateway IPsec or native private peering for cloud networks. Choose based on traffic volume, route model, identity, compliance, overlap, and operations. Do not equate a VPN protocol name with a topology.

2. **The IPsec tunnel is up, but an application across the tunnel hangs on large responses. What do you check?**

   Test small versus large packets in both directions. Inspect path MTU, IPsec encapsulation overhead, fragmentation, TCP MSS clamping, ICMP/PMTUD filtering, asymmetric routing, and firewall state. Capture at both tunnel endpoints and validate the effective route; an “up” IKE/IPsec SA proves negotiation, not usable application traffic.

3. **How do you make a site-to-site VPN highly available across a cloud and a data center?**

   Use independent tunnel endpoints and network paths, redundant customer gateways where possible, and BGP when supported. Advertise only approved prefixes, set deterministic preferences, monitor tunnel and BGP state, and test failover/failback including convergence and existing sessions. Keep CIDRs non-overlapping and prove that firewalls and return routes accept the alternate path.

4. **When is a VPN the wrong answer compared with Direct Connect, Interconnect, or ExpressRoute?**

   Compare throughput, latency/jitter, predictable performance, data volume, setup time, availability, cost, and compliance. A VPN is encrypted IP connectivity and can be a fast primary or backup path; a dedicated circuit provides private underlay connectivity but does not automatically provide application encryption. Test failover between genuinely independent paths.

5. **A remote-access VPN works, but users can reach every subnet. What would you change?**

   Map user/device groups to identity-aware authorization and least-privilege routes. Separate admin and general user pools, require MFA/device posture as appropriate, restrict DNS and network policy, log access decisions, and verify revocation. Split tunneling is a traffic-routing choice, not a substitute for access control or endpoint security.

## 5. Cloud networking troubleshooting sequence

```mermaid
flowchart TD
    IMPACT[Scope users, regions, and recent changes] --> DNS{Correct DNS answer?}
    DNS -->|No| DNSFIX[Resolver, record, TTL, split-horizon]
    DNS -->|Yes| ROUTE{Route and next hop correct?}
    ROUTE -->|No| ROUTEFIX[Subnet route, propagation, NAT, IGW, VPN]
    ROUTE -->|Yes| POLICY{Firewall and identity allow flow?}
    POLICY -->|No| POLICYFIX[SG/NSG/firewall, NACL, IAM, endpoint policy]
    POLICY -->|Yes| HEALTH{LB backend and health check ready?}
    HEALTH -->|No| HEALTHFIX[Listener, target, probe, readiness, draining]
    HEALTH -->|Yes| APP{TLS and application healthy?}
    APP -->|No| APPFIX[Certificate, SNI, protocol, app/dependency]
    APP -->|Yes| VERIFY[Confirm SLI recovery and preserve evidence]
```

At each hop, keep source/destination IP, port/protocol, timestamp, DNS answer, route target, policy decision, connection result, and request/trace ID. Avoid changing route, firewall, and application settings at the same time; a single-variable test makes evidence interpretable.

<a id="cloud-questions"></a>
## 6. High-value cloud interview questions

### “How do you keep cloud costs under control without hurting reliability?”
Start with cost per business transaction and service-level objectives. Attribute spend by team/service/environment; inspect idle resources, rightsizing, storage lifecycle, NAT/data-transfer paths, log retention, and commitments. Make changes with canaries and compare latency, error rate, saturation, and recovery capacity. Avoid removing redundancy or backups to hit a short-term budget target without explicit risk approval.

### “How would you design a private multi-account / multi-project / multi-subscription platform?”
Define an organizational landing zone, identity federation, network address plan, shared connectivity, centralized audit/logging, policy guardrails, service boundaries, and a self-service workload path. Clarify who owns DNS, egress, secrets, incident response, and break-glass access. Test onboarding and isolation with a representative team.

### “What breaks most often in cloud migrations?”
Surface hidden dependencies: IP allow-lists, DNS TTLs, certificates, IAM identity assumptions, stateful sessions, storage semantics, data gravity/egress, quotas, observability gaps, and rollback/data migration. Inventory and test those before moving the production cutover.

### “How do you select an instance type?”
Use measured CPU/memory/network/storage/accelerator demand and architecture compatibility. Benchmark at the latency SLO, compare cost per successful operation, validate quota and zone capacity, and use a compatible fallback set. For Kubernetes, separate node-pool provisioning constraints from Pod selectors; a Pod selector alone does not create capacity.

### “How do you explain AWS, GCP, and Azure in one minute?”
“They provide comparable building blocks—compute, virtual networks, object and block storage, databases, IAM, DNS, and managed Kubernetes—but their resource hierarchy, network scope, policies, and managed-service behavior differ. I would pick against the workload's data, connectivity, identity, operations, regional availability, and cost constraints, then prove the choice with an architecture test rather than a generic provider ranking.”

## Terraform expressions, interpolation, and collection patterns

In Terraform, an **expression** computes a value. **Interpolation** is the `${...}` template sequence used inside a quoted or heredoc string. In ordinary argument positions, use the expression directly (`name = var.name`) rather than wrapping every reference in a string. Use `%{ if ... }` and `%{ for ... }` only for string-template directives; use conditional and `for` expressions for normal typed values.

```hcl
variable "services" {
  type = map(object({
    instance_type = string
    subnet_ids    = list(string)
  }))
}

locals {
  common_tags = {
    environment = var.environment
    owner       = var.owner
  }
}

resource "aws_instance" "service" {
  for_each      = var.services
  instance_type = each.value.instance_type
  subnet_id     = each.value.subnet_ids[0]

  tags = merge(local.common_tags, {
    Name = "${var.environment}-${each.key}"
  })
}
```

| Feature | Use it for | Important detail |
|---|---|---|
| Interpolation `${...}` | Embed a computed value in a string | Example: `"${var.environment}-${each.key}"`; interpolation converts the value to text |
| Direct expressions | Assign typed values, references, objects, lists, booleans, and numbers | `instance_type = var.instance_type`; do not stringify a value just to use it as an argument |
| Conditional expression | Select one value: `condition ? true_value : false_value` | Both result branches should have compatible types |
| `for` expression | Transform/filter a list, set, or map | Example: `{ for k, v in var.services : k => v.instance_type }` |
| `templatefile(path, vars)` | Render a separate user-data/configuration template | Pass a map of explicit template variables; use `jsonencode`/`yamlencode` for structured data instead of hand-built escaping |
| `dynamic` block | Generate repeatable nested blocks supported by a provider resource | It cannot generate Terraform meta-arguments such as `lifecycle`; keep simple cases explicit |
| `$${` and `%%{` | Emit literal `${` or `%{` in a template | Useful when Terraform renders a template that another language will evaluate later |

```mermaid
flowchart LR
    INPUT[tfvars: typed map of service objects] --> VAR[var.services]
    VAR --> LOOP[for_each = var.services]
    LOOP --> KEY[each.key: stable logical identity]
    LOOP --> VALUE[each.value: object attributes]
    KEY --> ADDRESS[resource address service[key]]
    VALUE --> ARG[Typed resource arguments and nested blocks]
    ARG --> PLAN[Plan: compare config, state, and provider]
    STATE[(Remote state with lock, access control, and recovery)] <--> PLAN
    PLAN -->|reviewed actions only| APPLY[Apply through scoped provider identity]
    APPLY --> STATE
    APPLY --> OUTPUT[Named outputs: explicit module contract]
    OUTPUT --> NEXT[Consumer module or approved output store]
```

The map key becomes part of the resource address; treat it as stable identity. An output is a data contract, while the state backend is a sensitive storage boundary.

**`count` vs `for_each`:** use `count` when instances are interchangeable and a numeric index is a stable identity. Use `for_each` with a map or set when each instance has a meaningful stable key. Inserting/removing an item in a list-based `count` can shift indexes and cause unexpected replacement; stable map keys reduce that risk. Review the plan and use a deliberate `moved` block or import/refactor workflow when changing existing addresses.

**`toset` vs `tomap`:** `toset(list)` removes duplicates and discards ordering; use it when the value is a membership collection and each element is its own stable key. `tomap(value)` converts compatible key/value data into a map; keys remain meaningful, while Terraform may unify compatible element types. Use `map(object(...))` for structured keyed configuration, and validate types at the variable boundary rather than relying on accidental conversions.

### Terraform state and output security

- Store shared state in a remote backend with access control, encryption, versioning/recovery, and backend-supported locking. Do not commit state or saved plan files to Git; both can contain sensitive values.
- Keep one authoritative state owner per resource. Split states by lifecycle/ownership boundary, and pass only intentional outputs to consumers.
- `terraform_remote_state` can expose root outputs to configuration, but access to the backend state is security-sensitive: a principal able to read the state may access more than the displayed output values. For strict trust boundaries, publish narrow outputs through a purpose-built store/API with separate permissions.
- Marking a variable or output `sensitive = true` redacts normal CLI/UI display. It does **not** encrypt or remove the value from state, plan files, provider APIs, logs, or downstream copies. Restrict those stores and avoid outputting secrets unless a consumer truly needs them.
- Re-run a plan after state/config changes and review add/change/destroy actions before apply. A remote lock prevents concurrent state writers only when the configured backend locking feature is functioning; it is not an approval gate.

### Terraform interviewer questions: expressions, state, and identity

1. **What does Terraform interpolation do, and when should you use a direct expression instead?**

   `${...}` evaluates an expression inside a quoted/heredoc string and converts the result to text, such as building a resource name. For typed resource arguments, assign the expression directly (`count = var.replica_count`, `tags = local.tags`) so Terraform retains its type. Use `templatefile` for a separate rendered file; use `jsonencode` or `yamlencode` when producing structured output.

2. **You need to generate user data containing a service name and a JSON configuration. How do you keep the template safe and readable?**

   Keep the template in a versioned `.tftpl` file and call `templatefile(path, { service_name = local.name, config = jsonencode(local.config) })`. Pass only required values and separate Terraform template syntax from shell/cloud-init syntax. Escape literal Terraform template markers with `$${`/`%%{`, then inspect the rendered plan/template in a non-production environment without logging secrets.

3. **When would you use `count` versus `for_each`, and what can go wrong when refactoring between them?**

   Use `count` for interchangeable ordinal instances; use `for_each` for named instances with stable keys. A list insertion can shift count indexes and associate an existing address with a different logical object. Refactoring changes resource addresses, so use a reviewed `moved` block or import/state migration and confirm the plan preserves the intended remote objects.

4. **What is the difference between `toset` and `tomap` when passing a dictionary of environments to a module?**

   A map preserves keyed values, such as `prod => { cidr = ... }`, which is useful for `for_each` and stable identity. A set is an unordered collection of unique elements; conversion removes duplicates and loses list order, so it is not a key/value dictionary. Declare an explicit map/object type when callers need named per-environment attributes.

5. **How do you store Terraform state safely and share network outputs between teams?**

   Use a remote backend with encryption, versioned recovery, least-privilege access, and supported locking; never commit state. Define ownership boundaries and publish only required outputs. Review access to `terraform_remote_state` as access to sensitive state, and use a narrower API/parameter store if consumer teams must not read the producer's full state object.

6. **If an output is marked sensitive, is its value absent from the state file?**

   No. `sensitive = true` controls normal display redaction; it does not guarantee state/plan encryption or erase the value. Protect backend access and plan artifacts, avoid logging it, and prefer a dedicated secrets system for credentials.

7. **A map is used to create IAM policies, but the plan replaces resources after a key rename. How do you diagnose it?**

   Compare the old/new resource addresses and map keys, inspect the full plan and provider diff, and determine whether the key represented identity or only a display name. Keep stable keys independent from mutable attributes; use a `moved` block for an address-only refactor, and do not accept a replacement until its blast radius and rollback are understood.

<a id="terraform-cloud-change-safety"></a>
## 7. Terraform and cloud change safety

Provider-specific Terraform resources differ, but a safe workflow is consistent:

1. Keep state remote, encrypted, access-controlled, versioned, and locked against concurrent writes.
2. Separate reusable modules from environment inputs; make ownership and outputs explicit.
3. Review plans in CI and protect destructive changes with policy, approval, and blast-radius controls.
4. Prevent secrets from entering state or logs where possible; treat state as sensitive even when marked sensitive in CLI output.
5. Detect drift and reconcile intentionally; do not let manual console changes become an undocumented second source of truth.
6. Roll out by environment/region and validate connectivity, health, and rollback before broad promotion.

## Senior cloud architect interviewer questions

1. **Design a private multi-account AWS platform for several product teams. How do you separate access and connectivity?**

   Start with organization/account boundaries, environment ownership, compliance, and network trust. Define identity federation and permission boundaries, shared services, VPC/IP allocation, centralized egress, DNS, inspection, and private service connectivity. Explain how routes and policies are reviewed, how a compromised workload is isolated, and how account vending and drift are automated.

2. **A GKE workload cannot schedule because its requested machine family is unavailable. What happens, and how would you improve resilience?**

   Inspect Pod events, quota, zone capacity, selectors, accelerator/storage compatibility, and ComputeClass policy. A strict request can remain Pending; do not assume Autopilot will substitute incompatible hardware. If workload requirements permit, configure an ordered Custom ComputeClass fallback and define what happens when all priorities fail. Monitor pending Pods and validate fallback placement and performance before production.

3. **How do you choose between AWS, GCP, and Azure for a new platform?**

   Compare required managed services, existing skills/contracts, identity and network integration, regional footprint, data residency, reliability objectives, and total operating cost. Build a small workload-shaped proof of concept and compare operational toil and failure behavior, not only VM prices. State the migration and exit costs; avoid a provider score based on generic feature counts.

4. **A hybrid application can reach an on-premises IP, but cloud DNS resolution and return traffic fail. How do you trace it?**

   Map both forward and return paths: resolver forwarding/delegation, private-zone visibility, route advertisements, overlapping CIDRs, firewalls, NAT, and stateful return rules. Probe name resolution and connectivity from both sides, inspect flow logs, and correlate tunnel/route status. A one-way route or DNS answer does not prove the complete application path.

5. **How would you design cloud cost controls without surprising teams or weakening reliability?**

   Combine allocation tags/labels, budgets and anomaly alerts, rightsizing from usage, commitment coverage for stable demand, and lifecycle policies. Show teams unit cost and service-level context. Protect failover headroom and peak capacity; make policy exceptions explicit and review savings against latency, availability, and recovery test results.

## References

- AWS: [VPC route tables](https://docs.aws.amazon.com/vpc/latest/userguide/VPC_Route_Tables.html), [subnet route tables](https://docs.aws.amazon.com/vpc/latest/userguide/subnet-route-tables.html), and [VPC planning](https://docs.aws.amazon.com/vpc/latest/userguide/vpc-getting-started.html).
- AWS: [VPC Flow Logs](https://docs.aws.amazon.com/vpc/latest/userguide/flow-logs.html), [Elastic Network Interfaces](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/using-eni.html), and [VPC endpoints](https://docs.aws.amazon.com/vpc/latest/privatelink/vpc-endpoints.html).
- AWS governance: [managed and inline policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_managed-vs-inline.html) and [Service Control Policies](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_scps.html).
- Google Cloud: [VPC overview](https://docs.cloud.google.com/vpc/docs/vpc), [routes](https://docs.cloud.google.com/vpc/docs/routes), and [network connectivity options](https://docs.cloud.google.com/docs/networking/connect).
- Google Cloud: [Workload Identity Federation](https://cloud.google.com/iam/docs/workload-identity-federation) and [federation with other providers](https://cloud.google.com/iam/docs/workload-identity-federation-with-other-providers).
- Google Cloud: [Private Service Connect](https://cloud.google.com/vpc/docs/private-service-connect) and [Organization Policy](https://cloud.google.com/resource-manager/docs/organization-policy/overview).
- Azure: [route tables](https://learn.microsoft.com/en-us/azure/virtual-network/manage-route-table), [NAT Gateway](https://learn.microsoft.com/en-us/azure/nat-gateway/nat-gateway-resource), and [Google Cloud to Azure service comparison](https://learn.microsoft.com/en-us/azure/architecture/gcp-professional/services).
- Terraform: [expressions](https://developer.hashicorp.com/terraform/language/expressions), [strings and templates](https://developer.hashicorp.com/terraform/language/expressions/strings), [`templatefile`](https://developer.hashicorp.com/terraform/language/functions/templatefile), [dynamic blocks](https://developer.hashicorp.com/terraform/language/expressions/dynamic-blocks), [state security](https://developer.hashicorp.com/terraform/language/state/sensitive-data), and [state locking](https://developer.hashicorp.com/terraform/language/state/locking).
- Terraform diagnostics: [debugging and `TF_LOG`](https://developer.hashicorp.com/terraform/internals/debugging).
- VPN design: [AWS Site-to-Site VPN routing](https://docs.aws.amazon.com/vpn/latest/s2svpn/vpn-static-dynamic.html), [Google Cloud VPN overview](https://docs.cloud.google.com/network-connectivity/docs/vpn/concepts/overview), [Azure VPN Gateway connection types](https://learn.microsoft.com/en-us/azure/vpn-gateway/vpn-gateway-about-vpngateways), and [Azure point-to-site protocols](https://learn.microsoft.com/en-us/azure/vpn-gateway/point-to-site-about).
- TLS protocol detail: [TLS 1.2 RFC 5246](https://www.rfc-editor.org/rfc/rfc5246) and [TLS 1.3 RFC 8446](https://www.rfc-editor.org/rfc/rfc8446).
