# Google Cloud: core interview and service questions

## Q308. How do organizations, folders, projects, and service accounts fit together in Google Cloud?

**Answer**

Organizations, folders, and projects form a resource hierarchy for policy and access inheritance; projects also scope many APIs, quotas, resources, and billing attribution. A service account is a workload identity, not a human user. Grant roles at the narrowest practical scope, prefer short-lived federation or attached workload identity over downloaded keys, and test effective access at the resource boundary.

**Reference:** [Google Cloud resource hierarchy](https://cloud.google.com/resource-manager/docs/cloud-platform-resource-hierarchy) and [service account best practices](https://cloud.google.com/iam/docs/best-practices-service-accounts).

## Q401. When would you choose Cloud Spanner instead of Cloud SQL, Bigtable, or BigQuery?

**Answer**

Choose Spanner when an application needs a relational model, transactions, and horizontal scale with strong consistency across a distributed deployment. Cloud SQL is a managed relational database for workloads that fit its scaling and availability model; Bigtable is a wide-column store for key-based, high-throughput access patterns; BigQuery is an analytics warehouse, not a transactional OLTP replacement. Validate schema, latency, transaction, availability, and cost requirements with a representative workload.

**Reference:** [Spanner overview](https://cloud.google.com/spanner/docs/overview) and [Spanner transactions](https://cloud.google.com/spanner/docs/transactions).

## Q402. What does a Spanner regional or multi-region instance configuration change?

**Answer**

The instance configuration determines replica placement, read/write quorum behavior, availability characteristics, and where data is stored. More geographic distribution can improve resilience and read locality but may increase write latency and cost because writes coordinate across replicas. Select a configuration against explicit RPO/RTO, residency, latency, and availability requirements; test regional failure and recovery rather than assuming “multi-region” removes application-level failure modes.

**Reference:** [Spanner instance configurations](https://cloud.google.com/spanner/docs/instance-configurations).

## Q403. How can a Spanner primary key create a write hotspot?

**Answer**

Spanner distributes data by key ranges. A monotonically increasing leading key, such as a timestamp, can direct new writes to the same range and overload its serving split. Design keys to distribute write traffic, while preserving the access patterns and locality the application needs; inspect query plans and workload metrics before changing schema.

**Reference:** [Spanner schema design](https://cloud.google.com/spanner/docs/schema-design).

## Q404. How do Spanner read-write transactions work, and what should clients do after an abort?

**Answer**

A read-write transaction groups reads and writes atomically and commits them together; it can be aborted under contention and may need a retry. Keep transactions short, make retryable application logic safe to execute more than once, and use read-only transactions for consistent reads that do not need to modify data. Do not retry indefinitely or outside a bounded deadline.

**Reference:** [Spanner transactions](https://cloud.google.com/spanner/docs/transactions).

## Q405. What is the difference between public and private Cloud DNS managed zones?

**Answer**

A public zone publishes authoritative records for internet resolution. A private zone is visible only to authorized VPC networks, enabling internal names and split-horizon designs. Plan ownership, IAM, record lifecycle, TTL, and the networks allowed to resolve each zone. A private DNS answer does not itself provide a route or authorize access to the returned address.

**Reference:** [Cloud DNS overview](https://cloud.google.com/dns/docs/overview) and [DNS zones](https://cloud.google.com/dns/docs/zones).

## Q406. How do you make Cloud DNS resolve names across Google Cloud and an on-premises network?

**Answer**

Choose the direction of resolution explicitly. Private, forwarding, or peering zones serve different lookup and network-ownership needs; inbound server policies let on-premises resolvers query Cloud DNS, while outbound forwarding sends selected or VPC DNS queries to other resolvers. Verify the VPC association, forwarding target reachability, routes, firewall rules, and return path; test from both sides.

**Reference:** [Cloud DNS forwarding](https://cloud.google.com/dns/docs/server-policies-overview) and [Cloud DNS zones](https://cloud.google.com/dns/docs/zones).

## Q407. How would you troubleshoot a Cloud DNS lookup returning `NXDOMAIN` or `SERVFAIL`?

**Answer**

First query the expected resolver and record the exact name, record type, response code, and TTL. For `NXDOMAIN`, check the queried name, zone suffix, record set, and whether the client is using the intended public or private view. For `SERVFAIL`, inspect delegation/DNSSEC, forwarding targets, server policies, network reachability, and resolver logs. Compare from a VM in the VPC and from on-premises, then account for cached answers.

**Reference:** [Cloud DNS troubleshooting](https://cloud.google.com/dns/docs/troubleshooting).

## Q408. What problem does an Apigee API proxy solve?

**Answer**

An API proxy provides a managed facade between API clients and backend services. The ProxyEndpoint defines how clients enter and interact with the API; the TargetEndpoint defines how the proxy calls the backend. Policies can enforce authentication, traffic controls, transformations, and fault handling without requiring every backend to implement the same cross-cutting behavior. The proxy does not replace backend authorization or secure coding.

**Reference:** [Apigee API proxies](https://cloud.google.com/apigee/docs/api-platform/fundamentals/understanding-apis-and-api-proxies).

## Q409. How do Apigee authentication, quota, and SpikeArrest policies differ?

**Answer**

Authentication policies establish or verify the caller identity or credential. Quota policies enforce a consumption allowance over a configured interval, often for a product or application. SpikeArrest smooths bursts and protects backends from sudden traffic spikes; it is not a long-term usage entitlement. Combine these with threat validation, authorization, backend timeouts, and monitoring, and test policy order and failure behavior.

**Reference:** [Apigee policy reference](https://cloud.google.com/apigee/docs/api-platform/reference/policies/reference-overview-policy).

## Q410. How would you release an Apigee proxy safely to production?

**Answer**

Version the proxy bundle and policy changes, test request/response behavior and negative authorization cases, then deploy a reviewed revision to a non-production environment. Validate backend connectivity, analytics, latency, and error handling before promoting to production with a rollback-ready revision. Use API products and application credentials deliberately, and keep environment-specific endpoints and secrets out of source-controlled proxy bundles.

**Reference:** [Deploying Apigee proxies](https://cloud.google.com/apigee/docs/api-platform/deploy/deploy-api-proxies).

## Q411. Explain the core Google Cloud Pub/Sub delivery model and how a consumer handles retries.

**Answer**

Publishers send messages to a topic; subscriptions provide delivery to consumers. A consumer acknowledges a message after successful processing. Unacknowledged or expired deliveries can be retried, so handlers should be idempotent and tolerate duplicate delivery. Configure retry and dead-letter behavior, monitor backlog age, and make ordering or exactly-once features explicit requirements rather than assuming them by default.

**Reference:** [Pub/Sub overview](https://cloud.google.com/pubsub/docs/overview) and [subscription overview](https://cloud.google.com/pubsub/docs/subscription-overview).

## Q412. When would you choose Cloud Run instead of GKE or Compute Engine?

**Answer**

Cloud Run is a managed platform for containerized services and other supported workload forms, with autoscaling and less cluster administration. Use GKE when Kubernetes APIs, custom scheduling, sidecars, or cluster-level control are required; use Compute Engine when VM-level control or software constraints require it. Compare startup behavior, concurrency, scaling limits, networking, state, workload duration, and operational ownership.

**Reference:** [What is Cloud Run?](https://cloud.google.com/run/docs/overview/what-is-cloud-run).

## Q413. When should analytical data go to BigQuery rather than a transactional database?

**Answer**

BigQuery is designed for analytical queries over large datasets, while a transactional database serves application reads and writes with transaction and row-level access patterns. Keep operational transactions in a suitable OLTP store, then use an appropriate ingestion or change-data pipeline for analytics. Consider freshness, schema evolution, query cost, access controls, and whether a cross-system consistency guarantee is required.

**Reference:** [BigQuery overview](https://cloud.google.com/bigquery/docs/introduction).

## Q414. How do you grant a Google Cloud workload access without distributing a service-account key file?

**Answer**

Use an attached service account or a supported workload identity federation flow so the workload obtains short-lived credentials. Grant only the roles it needs at the narrowest practical scope, separate runtime identities by workload, and audit token and permission use. If a key has already been exposed, revoke and rotate it, inspect use, and remove it from every artifact and log.

**Reference:** [Service account best practices](https://cloud.google.com/iam/docs/best-practices-service-accounts) and [Workload Identity Federation](https://cloud.google.com/iam/docs/workload-identity-federation).

## Q368. Which Google Cloud Storage classes should you know?

**Answer**

Cloud Storage Standard is for frequently accessed data; Nearline, Coldline, and Archive are progressively colder classes with different minimum storage durations and retrieval economics. Autoclass can manage class transitions for eligible objects when access patterns are uncertain. Class and bucket location are separate decisions: choose region, dual-region, or multi-region placement for residency, availability, latency, and cost, then choose a class for access behavior. Lifecycle rules, retention, versioning, and restore tests still matter.

**Reference:** [Cloud Storage classes](https://cloud.google.com/storage/docs/storage-classes) and [Autoclass](https://cloud.google.com/storage/docs/autoclass).

## Q374. What are Google Cloud Workload Identity Federation pools and providers?

**Answer**

A workload identity pool groups external identities; a provider configures how an external issuer (such as an OIDC CI provider, SAML identity provider, or AWS) is trusted. Attribute mappings translate token claims into Google attributes, and attribute conditions restrict which identities may federate. Grant access either directly to the federated principal or let it impersonate a service account with `roles/iam.workloadIdentityUser`; grant the service account only the resource roles it needs.

For example, after configuring an OIDC provider to map a repository claim to `attribute.repository`, a repository-scoped principal can be bound to a deploy service account:

```sh
gcloud iam service-accounts add-iam-policy-binding \
  deployer@PROJECT_ID.iam.gserviceaccount.com \
  --role=roles/iam.workloadIdentityUser \
  --member="principalSet://iam.googleapis.com/projects/PROJECT_NUMBER/locations/global/workloadIdentityPools/POOL_ID/attribute.repository/ORG/REPO"
```

Use the actual project number, pool, mapped claim, and trusted repository. The service account also needs the narrowly scoped IAM role on the target resource. Federation avoids downloadable long-lived service-account keys; it does not remove the need to validate issuer, audience, claim mapping, conditions, and resource authorization.

**Reference:** [Workload Identity Federation](https://cloud.google.com/iam/docs/workload-identity-federation) and [service account impersonation](https://cloud.google.com/iam/docs/workload-identity-federation-with-other-providers).

## Q385. What is Google Cloud Private Service Connect (PSC)?

**Answer**

Private Service Connect provides private, service-oriented connectivity between a consumer VPC and a Google-managed or published producer service. A consumer can use an internal IP endpoint (or a PSC backend when load-balancer features are needed) without routing through the public internet or peering the entire VPCs. Producers publish services with a service attachment; PSC interfaces support the reverse connection direction for supported use cases. PSC also supports private endpoints for Google APIs.

Choose the PSC feature by direction and need: endpoint for Layer 4 access, backend for load-balancer features, published service/service attachment for producer access, and interface when a producer needs to initiate connections into a consumer VPC. Plan endpoint IPs, DNS, IAM/service policy, producer acceptance, and regional/global-access requirements. PSC is not general transitive VPC routing.

**Reference:** [Private Service Connect overview](https://cloud.google.com/vpc/docs/private-service-connect).

## Q389. What does Google Cloud Organization Policy control, and how is it different from IAM?

**Answer**

Organization Policy applies constraints to how resources may be configured across an organization, folder, or project—for example, restricting resource locations or limiting allowed sharing domains. IAM answers who can perform which actions on which resources; Organization Policy constrains what configurations or behaviors are allowed. A policy constraint is not an IAM permission grant. Review inheritance and overrides through the resource hierarchy, test a constraint on a lower-level project, and define an exception process.

**Reference:** [Organization Policy overview](https://cloud.google.com/resource-manager/docs/organization-policy/overview).
