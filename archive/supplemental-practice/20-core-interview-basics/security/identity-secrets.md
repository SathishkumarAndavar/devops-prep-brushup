# Identity, authorization, and secrets: core interview question

## Q334. What is the difference between authentication and authorization?

**Answer**

Authentication establishes who or what is making a request; authorization decides whether that principal may perform a specific action on a resource. Enforce authorization at the resource boundary, default to deny, grant least privilege, and audit decisions. Secrets are credentials that need controlled issuance, storage, rotation, and revocation; hiding a secret in a client or source file is not access control.

**Reference:** [OWASP Authorization Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html).

## Q376. How does a certificate signing request become a trusted TLS certificate?

**Answer**

The requester generates a private key and creates a CSR containing the public key, requested subject/SANs, and a signature proving possession of the private key. The CSR is sent to a CA, which authenticates the requester and validates domain or organizational control under its policy. If approved, the CA signs and returns a certificate and usually the needed intermediate chain. The private key stays with the requester; install it securely with the certificate, validate the chain and hostname, and automate renewal and revocation where applicable.

```mermaid
sequenceDiagram
    participant O as Owner / workload
    participant CA as Certificate authority
    participant S as TLS service
    O->>O: Generate private key locally
    O->>CA: Submit CSR with public key and requested names
    CA->>CA: Validate identity/control and issuance policy
    CA-->>O: Signed certificate and intermediate chain
    O->>S: Install certificate and matching private key
    S-->>O: Present chain during TLS handshake
```

Never send the private key in the CSR. A certificate proves a CA's binding between an identity and a public key; the client still validates trust, SAN, validity, usage, and chain during TLS.

**References:** [PKCS #10 CSR syntax, RFC 2986](https://www.rfc-editor.org/rfc/rfc2986) and [X.509 certificate profile, RFC 5280](https://www.rfc-editor.org/rfc/rfc5280).
