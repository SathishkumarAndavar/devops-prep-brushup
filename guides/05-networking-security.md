# Networking and security: follow the packet and the identity

## Topic map

- **Network request path**
  - [Request path](#request-path)
  - [DNS, TCP, and TLS sequence](#dns-tcp-and-tls-explanation)
  - [Traceroute and TTL](#traceroute-and-ttl)
  - [DNS records and load-balancer algorithms](#dns-record-types-what-each-one-answers)
  - [Cloud network design questions](#cloud-network-design-questions)
- **Cryptography and transport security**
  - [TLS 1.2 and TLS 1.3 handshakes](#tls-12-vs-tls-13-complete-handshake-walkthrough)
  - [Certificate request and issuance](#certificate-request-and-issuance)
  - [Symmetric vs. asymmetric encryption](#symmetric-vs-asymmetric-encryption-concise-answer)
  - [TLS termination and trust boundaries](#tls-termination-and-trust-boundaries)
- **Identity and security controls**
  - [Password storage](#password-storage-salts-and-slow-password-hashes)
  - [Identity and authorization](#identity-and-authorization)
  - [Security review checklist](#security-review-checklist)
- **Operations and interview practice**
  - [Troubleshooting order](#troubleshooting-order)
  - [Senior networking and security questions](#senior-networking-and-security-interviewer-questions)
  - [Quick self-check](#quick-self-check)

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

## Traceroute and TTL

`traceroute` sends probes with a TTL/hop limit that starts at 1 and increases on each round. Each router decrements it; a router that receives a probe with the value exhausted may return ICMP Time Exceeded, which identifies that hop and its probe round-trip time. Probes continue until the destination responds or the configured limit is reached.

An asterisk means no reply arrived before the timeout, not necessarily a broken hop. Firewalls may filter or rate-limit responses, and ECMP/load balancing can make probes follow different paths. UDP, ICMP, and TCP probe modes can produce different results; use the mode and port closest to the application path, and remember that traceroute does not test the application's full request or return path.

```mermaid
sequenceDiagram
    participant C as Client
    participant R1 as Router 1
    participant R2 as Router 2
    participant D as Destination
    C->>R1: Probe with TTL 1
    R1-->>C: ICMP Time Exceeded
    C->>R1: Probe with TTL 2
    R1->>R2: TTL decremented to 1
    R2-->>C: ICMP Time Exceeded
    C->>R1: Probe with TTL 3
    R1->>R2: TTL decremented
    R2->>D: TTL reaches destination
    D-->>C: Destination response
```

Reference: [RFC 792: ICMP](https://www.rfc-editor.org/rfc/rfc792) and [`traceroute` manual](https://man7.org/linux/man-pages/man8/traceroute.8.html).

## TLS 1.2 vs TLS 1.3: complete handshake walkthrough

The simple mental model is: **asymmetric cryptography authenticates the peer and/or establishes a shared secret; symmetric cryptography protects the high-volume application data**. The certificate does not normally encrypt every HTTP request. Modern TLS uses ephemeral key agreement (usually ECDHE) to derive shared traffic keys, and an AEAD cipher such as AES-GCM or ChaCha20-Poly1305 encrypts and authenticates records.

### TLS 1.3: common full certificate handshake

```mermaid
sequenceDiagram
    autonumber
    participant C as Client
    participant S as Server
    C->>S: ClientHello: versions, cipher suites, SNI, ALPN, key_share
    S->>C: ServerHello: selected version, suite, key_share
    Note over C,S: ECDHE shared secret → HKDF traffic secrets
    S->>C: EncryptedExtensions
    S->>C: Certificate chain
    S->>C: CertificateVerify: signature over handshake transcript
    S->>C: Finished: transcript/key confirmation
    Note over C: Verify trust chain, hostname, validity, usage, and signature
    C->>S: Finished: client verifies handshake transcript
    C->>S: Encrypted HTTP request (application data)
    S->>C: Encrypted HTTP response
```

1. **ClientHello:** offers TLS versions, cipher suites, signature algorithms, SNI hostname, ALPN protocols such as `h2` or `http/1.1`, and usually one or more ephemeral key shares. The ClientHello is visible on the network unless an extension such as ECH is negotiated.
2. **ServerHello:** selects a compatible version and suite and returns its key share. If the offered key share is unsuitable, the server can send a `HelloRetryRequest`, adding another handshake round trip.
3. **Shared keys:** client and server independently compute the same ECDHE shared secret from their private ephemeral key and the peer's public key share. HKDF derives handshake traffic keys; the secret itself is never sent.
4. **Encrypted server parameters and identity:** after `ServerHello`, TLS 1.3 encrypts the remaining handshake messages. The server sends `EncryptedExtensions`, its certificate chain, `CertificateVerify`, and `Finished`. CertificateVerify proves possession of the certificate's private signing key and binds the signature to this handshake transcript.
5. **Client verification:** check certificate chain to a trusted root, hostname against SAN, validity period, key usage, signature, and applicable trust/revocation policy. A valid chain for the wrong hostname is still a failed identity check.
6. **Finished and application traffic:** both sides verify a transcript-based Finished value. They derive separate application traffic keys and protect HTTP records symmetrically with the negotiated AEAD cipher.

TLS 1.3 usually completes the full handshake in one round trip after TCP setup. Its cipher-suite name selects the symmetric AEAD algorithm and hash; key exchange and signature algorithms are negotiated separately. TLS 1.3 removed static RSA key transport and old/insecure cipher constructions from the protocol. A resumed PSK handshake is a separate path; optional 0-RTT early data saves latency but can be replayed, so only replay-safe/idempotent operations should use it.

### TLS 1.2: common ECDHE full handshake

```mermaid
sequenceDiagram
    autonumber
    participant C as Client
    participant S as Server
    C->>S: ClientHello: version, suites, random, extensions
    S->>C: ServerHello: selected version/suite, random
    S->>C: Certificate chain
    S->>C: ServerKeyExchange: signed ephemeral ECDHE parameters
    S->>C: ServerHelloDone
    Note over C: Validate certificate chain and hostname
    C->>S: ClientKeyExchange: client ECDHE public share
    Note over C,S: ECDHE shared secret → TLS 1.2 master secret and record keys
    C->>S: ChangeCipherSpec + encrypted Finished
    S->>C: ChangeCipherSpec + encrypted Finished
    C->>S: Encrypted HTTP request (application data)
    S->>C: Encrypted HTTP response
```

1. The client sends `ClientHello` with supported versions, cipher suites, random value, and extensions.
2. The server replies with `ServerHello`, its certificate, and (for ECDHE) `ServerKeyExchange` containing ephemeral parameters signed with the certificate key, followed by `ServerHelloDone`.
3. The client validates the certificate and hostname, sends its ECDHE public share in `ClientKeyExchange`, and both sides derive the same premaster secret and then the master secret/traffic keys.
4. The client sends `ChangeCipherSpec` and an encrypted `Finished`; the server switches record protection and verifies it, then returns its own `ChangeCipherSpec` and `Finished`.
5. After both Finished checks pass, the peers exchange encrypted application data.

This common TLS 1.2 full handshake uses two round trips after TCP setup. Message order varies with cipher suite and options: client certificates add messages; session resumption uses a shorter path; older RSA key-transport suites have a different key exchange and lack forward secrecy. Do not describe every TLS 1.2 handshake as identical.

### Compare versions without mixing up the crypto roles

| Detail | TLS 1.2 | TLS 1.3 |
|---|---|---|
| Typical full certificate handshake | Usually two round trips after TCP | Usually one round trip after TCP |
| Negotiation | Cipher suite historically combines key exchange, authentication, symmetric cipher, and hash/MAC choices | Cipher suite selects AEAD + hash; key exchange and signature negotiation are separate |
| Key exchange | Secure ECDHE suites provide forward secrecy; older static RSA key transport does not | Ephemeral (EC)DHE for certificate handshakes; also has PSK resumption modes |
| Handshake visibility | More handshake messages are plaintext until cipher activation | Messages after ServerHello are encrypted in the normal handshake |
| Early data | No TLS 1.3-style 0-RTT | Optional 0-RTT resumption data can be replayed; guard side effects |
| Record data | Symmetric authenticated encryption in modern suites | Symmetric AEAD encryption with derived traffic secrets |

### Certificate request and issuance

```mermaid
sequenceDiagram
    participant W as Workload / service owner
    participant CA as Certificate authority
    participant T as TLS terminator
    W->>W: Generate private key locally
    W->>CA: Submit CSR with public key and requested names
    CA->>CA: Validate identity/control and issuance policy
    CA-->>W: Return signed certificate and intermediate chain
    W->>T: Install certificate and matching private key
    T-->>W: Present certificate chain during TLS handshake
```

A certificate signing request (CSR) carries the public key and requested identity information, plus a signature proving possession of the corresponding private key. The CA validates the request under its issuance policy and signs the resulting certificate. Keep the private key local; distribute the certificate and required chain to the TLS terminator, then verify SANs, chain, usage, and expiry. Automate renewal and safely roll the renewed certificate to every terminator.

**References:** [PKCS #10 CSR syntax, RFC 2986](https://www.rfc-editor.org/rfc/rfc2986) and [X.509 certificate profile, RFC 5280](https://www.rfc-editor.org/rfc/rfc5280).

### Symmetric vs asymmetric encryption: concise answer

- **Symmetric encryption:** the communicating parties use the same secret key to encrypt and decrypt. It is efficient for large data volumes; the challenge is establishing and protecting that shared key.
- **Asymmetric cryptography:** uses mathematically linked public and private keys. A certificate binds a public key to an identity; signatures made by the private key can be verified by the public key. Key agreement can establish a shared secret without sending it directly.
- **TLS uses both:** certificate signatures authenticate the server (and optionally a client); ephemeral Diffie–Hellman establishes a shared secret; derived symmetric keys encrypt and authenticate the application records.
- **Interview correction:** with common modern ECDHE TLS, the certificate's RSA/ECDSA key signs the handshake; the certificate public key is not used to encrypt every HTTP payload.

### When a TLS interview question turns into troubleshooting

| Symptom | Check |
|---|---|
| `no shared cipher` / protocol alert | Client/server versions, enabled cipher suites, signature algorithms, TLS policy, and middleboxes |
| `unknown ca` / chain error | Served intermediate chain, client trust store, private CA distribution, and proxy interception |
| Hostname mismatch | SNI sent by client, certificate SAN, load-balancer listener, and virtual-host selection |
| Certificate expired / not yet valid | Certificate lifecycle, clock/NTP, renewal automation, and rollout on every TLS terminator |
| Handshake succeeds but HTTP fails | ALPN/HTTP protocol, gateway routing, authorization, backend readiness, and application/dependency signals |

Inspect a server handshake from a terminal:

```bash
openssl s_client -connect example.com:443 -servername example.com -tls1_3 -showcerts
openssl s_client -connect example.com:443 -servername example.com -tls1_2 -showcerts
```

Add `-state -msg` to inspect protocol state and handshake messages. `-servername` sends SNI; without it, a shared endpoint may return a default certificate. A successful `s_client` handshake proves TLS negotiation and certificate presentation, not that the HTTP route or application is healthy.

Protocol references: [TLS 1.2, RFC 5246](https://www.rfc-editor.org/rfc/rfc5246) and [TLS 1.3, RFC 8446](https://www.rfc-editor.org/rfc/rfc8446).

## DNS record types: what each one answers

DNS records map a name to data. Think about the **owner name**, **record type**, **value**, and **TTL** together. A resolver may keep an answer until its TTL expires, so changing an authoritative record does not instantly update every client.

| Record | Purpose | Example / interview detail |
|---|---|---|
| `A` | Hostname to IPv4 address | `api.example.com → 192.0.2.10` |
| `AAAA` | Hostname to IPv6 address | `api.example.com → 2001:db8::10` |
| `CNAME` | Alias one DNS name to another name | `www → edge.example.net`; a CNAME owner generally cannot also have other record types, and is not normally used at a zone apex |
| `MX` | Mail exchanger and preference for a domain | Lower preference value is tried first; mail targets should resolve to address records |
| `TXT` | Arbitrary text used by verification and email policy | SPF, DKIM, DMARC, and domain ownership checks commonly use TXT records |
| `NS` | Nameservers authoritative for a zone or delegated subdomain | Delegation tells resolvers which servers to ask next |
| `SOA` | Zone authority metadata and serial/timer values | Used in zone administration and secondary refresh behavior |
| `PTR` | Reverse lookup from IP address to name | IPv4 uses `in-addr.arpa`; IPv6 uses `ip6.arpa`; commonly used for diagnostics and mail checks |
| `SRV` | Service discovery with priority, weight, port, and target | `_service._proto.name`; used by protocols that define SRV lookup |
| `CAA` | Which certificate authorities may issue certificates for a domain | Helps constrain certificate issuance; it is not a TLS certificate itself |

Cloud DNS products may offer `ALIAS`, `ANAME`, or alias/flattening features to point a zone apex at a changing service endpoint. These are provider features, not a standard DNS record type. Do not confuse a DNS alias with a CNAME when explaining portability or zone-file behavior.

**Quick interview checks:** `A` is IPv4 and `AAAA` is IPv6; `MX` routes email; `NS` delegates authority; `PTR` is reverse DNS; `CNAME` aliases a name; TTL bounds resolver caching. DNS chooses or advertises an endpoint, while the load balancer handles health-aware traffic distribution after the client resolves and connects.

## Load-balancer algorithms and when to use them

First say which layer is balancing. A Layer 4 balancer sees connection-level data such as IPs and ports. A Layer 7 balancer can route HTTP requests using host, path, headers, cookies, and application health. The configured algorithm only works as intended when health checks, draining, and endpoint capacity are also correct.

| Algorithm | How it chooses | Useful for | Watch out for |
|---|---|---|---|
| **Round robin** | Sends each new eligible connection/request to the next target | Similar targets and short, similar requests | Uneven target size or long-lived connections can create imbalance |
| **Weighted round robin** | Sends traffic in configured proportions | Targets with different capacity, such as 2:1:1 | Weights become stale if actual capacity or load changes |
| **Least connections** | Chooses the target with fewer active connections | Long-lived or variable-duration connections | Connection count may not reflect CPU or request cost |
| **Weighted least connections** | Considers active connections relative to target weight/capacity | Unequal servers with persistent connections | Requires sensible weights and accurate health state |
| **Least outstanding requests / least requests** | Chooses a target with fewer in-flight requests, sometimes weighted | HTTP workloads with requests of different durations | Availability and precise behavior are implementation-specific |
| **IP hash / consistent hash** | Hashes client or request key to a target | Locality or cache affinity when key stability matters | Hot keys and membership changes can skew traffic; do not use as a substitute for shared session storage |
| **Random two choices** | Samples two targets and picks the less loaded one | Large pools where low coordination is useful | Load signal and tie-breaking vary by implementation |
| **Least response time / latency-aware** | Prefers targets with better observed response time, often with active-connection weighting | Heterogeneous targets and latency-sensitive traffic | Can amplify noisy measurements or oscillate without smoothing |

```mermaid
flowchart TD
    REQ[Incoming connection or request] --> LAYER{What can the balancer inspect?}
    LAYER -->|IP, port, connection state| L4[Layer 4: connection algorithm]
    LAYER -->|HTTP host/path/header/cookie| L7[Layer 7: request routing and algorithm]
    L4 --> HEALTH[Remove unhealthy targets, respect draining]
    L7 --> HEALTH
    HEALTH --> ALG{Traffic pattern and target capacity?}
    ALG -->|Similar short work| RR[Round robin]
    ALG -->|Unequal capacity| WRR[Weighted algorithm]
    ALG -->|Long or variable connections| LC[Least connections / outstanding requests]
    ALG -->|Affinity required| HASH[Consistent hash, plan for hot keys]
    RR --> METRIC[Validate latency, errors, active work, and distribution]
    WRR --> METRIC
    LC --> METRIC
    HASH --> METRIC
```

**Practical scenario:** If one target handles WebSockets lasting hours and another handles short requests, round robin by connection can look numerically balanced while active work is not. Compare active connections and resource saturation; consider least connections or a request-aware algorithm, and confirm connection draining during deployments. For ordinary stateless HTTP services, start with a simple algorithm and prove a more complex one improves measured latency or utilization.

When answering, distinguish the OSI-ish hop, where it failed, and what evidence proves that conclusion:

| Symptom | Strong evidence | Next check |
|---|---|---|
| Name cannot be resolved | Resolver-specific error, no answer, NXDOMAIN | Search domain, resolver, split-horizon DNS, stale cache |
| TCP connect times out | SYN retransmits or no SYN-ACK | Route, security rule, load-balancer health, endpoint, listener |
| Connection resets | RST arrives from a named hop or packet capture | Listener state, firewall, proxy, connection limits |
| TLS fails | Protocol/version/chain/hostname error | Trust store, certificate SAN, expiry, TLS policy, proxy interception |
| HTTP 5xx | Gateway/app trace and upstream status | Backends, readiness, timeouts, dependencies, recent changes |

## Password storage: salts and slow password hashes

If an interviewer says **“encrypt passwords with a salt,”** clarify the terminology: a salt is used with a password-hashing/key-derivation function, not with reversible encryption. Login systems normally need to verify a guess, not recover the original password, so store a one-way, deliberately expensive password hash.

```mermaid
flowchart LR
    P[User password] --> KDF[Argon2id or approved password KDF]
    S[Unique random salt per password] --> KDF
    COST[Versioned cost parameters] --> KDF
    KDF --> H[Encoded hash record]
    H --> DB[(Credential database)]
    LOGIN[Login password] --> VERIFY[Verify with stored salt and parameters]
    DB --> VERIFY
    VERIFY -->|match| AUTH[Authenticate]
    VERIFY -->|no match| DENY[Reject]
```

- Generate a cryptographically random, unique salt for each password. Store it with the encoded hash and algorithm/cost parameters; the salt does not need to be secret.
- On login, parse the stored algorithm, salt, and parameters, derive a candidate hash, then use the library's verification function. Do not compare using ad hoc string logic.
- A unique salt prevents identical passwords from producing identical stored hashes and defeats reusable precomputed rainbow tables. It does not make a weak password strong or replace rate limits and MFA.
- Prefer a maintained password-hashing library and an adaptive, memory-hard algorithm such as Argon2id where available. Tune its cost against the service's hardware and authentication latency budget. Use bcrypt, scrypt, or PBKDF2 only with appropriate current parameters and compatibility/compliance needs.
- Do not store passwords with fast general-purpose hashes such as plain SHA-256. Do not call a salt “encryption”; hashes are not decrypted. If the application must recover a secret later, use authenticated encryption with managed keys for that different use case.
- A pepper is an optional additional secret kept outside the credential database, such as in a secrets manager or HSM. It is not a substitute for a unique salt, and its loss/rotation requires an explicit recovery plan.

### Password-salt interview question

1. **Is salt-based password encryption the right way to store login passwords? Explain the salt, hash, and verification flow.**

I would correct the wording: passwords should normally be stored as a one-way, salted password hash, not reversibly encrypted. Generate a unique random salt for each password, then use a maintained adaptive password KDF such as Argon2id with parameters tuned to the service. Store the encoded algorithm, parameters, salt, and derived hash. At login, use the library verifier to recompute from the submitted password and stored parameters. The salt can be public; it prevents shared precomputed tables and makes identical passwords produce different records. It does not prevent offline guessing, so use a costly KDF, rate limits, MFA, monitoring, and a reset/incident plan.

2. **A database leak exposes password hashes. What does the per-user salt protect, and what else must the response include?**

The salt is unique and stored with each password hash, so an attacker cannot reuse one precomputed hash table across all users or immediately identify users with the same password. It is not secret and does not stop offline guessing by itself. Assess exposure, invalidate sessions as needed, force resets based on risk, protect any separate pepper, and review whether the stored KDF parameters remain acceptable.

Reference: [OWASP Password Storage Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html).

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

For a Pod calling cloud APIs, use workload identity instead of a static cloud key in a Secret: GKE Workload Identity Federation for GKE, or EKS Pod Identity/IRSA. See the [cloud storage guide's bucket access flow](../read.html?path=guides/platform/cloud-object-storage.md&anchor=give-workloads-bucket-access-without-static-keys) for the identity-to-IAM-to-bucket sequence.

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

Related: [cloud networking question bank](../read.html?path=archive/historical/phase-2-cloud-platform-sre-and-architecture/10-terraform-aws-gcp-networking/README.md), [DNS/TLS source diagrams](../read.html?path=resources/source-materials/visuals/README.md), [Kubernetes operations](../read.html?path=guides/04-kubernetes.md), [database types and sizing formulas](../read.html?path=guides/08-data-dr.md&anchor=database-types-use-cases-and-first-order-sizing-formulas).

## Senior networking and security interviewer questions

1. **Users in one region receive certificate errors after a CDN change, but origin health checks pass. How do you isolate the failure?**

   Compare affected hostname, edge POP, SNI, certificate chain/SAN/expiry, TLS policy, and rollout version. Test DNS resolution and `openssl s_client` from affected and unaffected networks. Distinguish edge-to-client TLS from edge-to-origin TLS; roll back the certificate/configuration only after identifying the failing trust boundary.

2. **A service is reachable by IP but not by hostname. What layers do you check, in order?**

   Check resolver answer and TTL, client search/caching behavior, route and firewall, listener port, TLS SNI/certificate, then HTTP host/path routing. Compare `dig`, `curl -v`, and a direct-IP request that preserves the Host header. Do not label a DNS answer as proof that the application route is healthy.

3. **How would you expose a private service to partners without opening the whole VPC?**

   Define identity, protocol, data sensitivity, availability, and partner connectivity constraints. Prefer a narrowly scoped private endpoint or authenticated gateway, explicit routes and firewall rules, TLS/mTLS where appropriate, and per-partner authorization/rate limits. Log identity and decision context; test revocation and overlapping address ranges.

4. **A load balancer reports healthy targets, but a subset of requests returns 503. What evidence do you gather?**

   Correlate request ID, target, zone, host/path, algorithm, connection reuse, and timestamps. Inspect target readiness versus application dependency health, draining, connection limits, retries, and zone capacity. Confirm whether 503 comes from edge, gateway, or backend before changing health checks; otherwise a bad probe can eject healthy capacity and worsen the incident.

## Quick self-check

<details>
<summary>DNS resolves and TLS succeeds, but the client gets HTTP 503. Which layer do you investigate next?</summary>

Move inward from the gateway/load balancer: inspect backend health, routing rules, readiness, EndpointSlices, connection draining, and upstream timeout/reset evidence. Correlate a request or trace ID with application and dependency signals. DNS and TLS success prove earlier hops, not that a healthy application endpoint served the request.

</details>
