# Software supply-chain security: core interview question

## Q335. What does a software provenance attestation help an operator verify?

**Answer**

Provenance records how an artifact was built, including source identity, builder, process, and materials. Verify signed attestations against an explicit trust policy and expected repository, workflow, and artifact digest before promotion. Combine provenance with dependency review, SBOMs, vulnerability management, protected build identities, and reproducible or isolated builds; an SBOM alone does not prove an artifact is safe.

**Reference:** [SLSA provenance](https://slsa.dev/spec/v1.0/provenance).
