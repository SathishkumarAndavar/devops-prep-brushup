# Capacity Engineering, Performance, Reliability and Principal Leadership — Q181–Q200

> **Provenance: reconstructed supplemental edition.** This installment continues the Batch 16 topic scope. It is newly authored practice material, not a verbatim reproduction of the historical Batch 16 response.

## Multi-region and leadership at a glance

```mermaid
flowchart LR
    NORMAL[Normal regional load] --> LOSS[Failure or degradation]
    LOSS --> FENCE[Fence unsafe writer / confirm failure]
    FENCE --> CAP[Check surviving capacity, quota, and dependencies]
    CAP --> SHIFT[Shift traffic within agreed RTO/RPO]
    SHIFT --> VERIFY[Verify customer journey and data integrity]
    VERIFY --> LEARN[Record risk, owner, and follow-up]
```

Recall the governing questions: **who decides, what data may be lost, can the survivor carry load, and what evidence permits failback?**

## Q181. How do you plan capacity for an active-active multi-region service?

**Answer**

Start by defining the regional failure model. In active-active, each region may serve normal local traffic and may also be expected to absorb traffic from another region.

For each region, model:
- Normal peak demand and traffic distribution.
- Maximum safe throughput at the required latency and error SLO.
- Capacity available after a peer region fails.
- Data replication lag and consistency constraints.
- Regional quotas, IP space, load-balancer limits, and dependency capacity.
- Failover routing time, connection draining, and cache warm-up.

Do not assume that two regions each sized for 50% of traffic can survive a regional outage. If either region must carry the full workload, it needs the capacity and dependencies to do so. If that is too expensive, define an explicit degraded service level for failover and communicate the customer impact.

## Q182. What is the difference between RTO and RPO, and how do they affect architecture?

**Answer**

- **RTO (Recovery Time Objective):** maximum acceptable time to restore a service after disruption.
- **RPO (Recovery Point Objective):** maximum acceptable data loss measured in time.

A low RTO generally requires pre-provisioned capacity, tested automation, health-based routing, and fast dependency recovery. A low RPO generally requires synchronous or near-real-time replication, durable logs, or other mechanisms that reduce data loss.

These objectives are workload-specific. A static content service, payment ledger, and analytics pipeline have different recovery requirements. Agree on them with product and business stakeholders, then test the actual recovery path. A documented target without an exercised runbook is not a demonstrated capability.

## Q183. How do you handle a sudden traffic surge during regional failover?

**Answer**

Treat failover as a capacity event, not just a DNS or load-balancer change.

1. Confirm the failed region is unhealthy and avoid routing traffic back and forth.
2. Shift traffic in controlled increments when possible.
3. Enforce global and per-tenant admission limits.
4. Prioritize critical user journeys and shed noncritical work.
5. Watch regional CPU, memory, queue depth, connection pools, database load, and dependency quotas.
6. Protect stateful systems from duplicate writes and retry amplification.
7. Communicate degraded functionality and expected recovery.
8. Fail back only after the original region is stable and data consistency is understood.

Exercise the failover under realistic load. A tabletop exercise cannot reveal connection storms, cold caches, quota ceilings, or a database that cannot accept the redirected traffic.

## Q184. How do cloud quotas become a reliability risk?

**Answer**

Quotas can prevent scale-out or recovery even when the application design is sound. Examples include instance-family capacity, vCPU quotas, IP address ranges, load balancer limits, API rate limits, persistent volume limits, and managed database connection ceilings.

Track quota consumption and growth, request increases before a peak, and test provisioning in the target region. Maintain fallback instance types or deployment options only when they have been tested for compatibility and performance. Include quota checks in disaster-recovery readiness reviews.

## Q185. How do you reason about replication lag during failover?

**Answer**

Understand the replication mode and the business meaning of stale or missing data.

- Synchronous replication may reduce data loss but increase write latency and availability coupling.
- Asynchronous replication improves write availability and latency but introduces a nonzero RPO.
- Log-based replication may expose lag in bytes, events, or time; choose a measure that maps to customer impact.

Before promoting a replica, determine the last durable position, expected lost writes, and whether replay or reconciliation is possible. For financial or inventory data, duplicate or missing operations may require idempotency keys and business-level reconciliation. Never treat a healthy replica process as proof that the replica is current.

## Q186. Why is cache warming important after a failover or deployment?

**Answer**

A cold cache can move a large fraction of traffic to databases or downstream services at once. This can create a secondary outage even when the application tier has enough capacity.

Strategies include:
- Controlled pre-warming of known hot keys.
- Gradual traffic shifting.
- Request coalescing to prevent a cache stampede.
- TTL jitter to avoid synchronized expiry.
- Stale-while-revalidate for data where safe.
- Rate limits and concurrency limits on cache-miss paths.

Measure cache hit ratio, miss rate, origin request rate, and latency during recovery. Cache warming must respect data freshness, authorization, and tenant isolation.

## Q187. What is capacity-aware routing?

**Answer**

Capacity-aware routing directs traffic based on the remaining safe capacity of each backend or region, not merely whether it is healthy.

Signals may include active requests, queue depth, latency, CPU saturation, connection-pool pressure, or a service-provided load metric. Routing must use stable signals and avoid oscillation. Add hysteresis, minimum dwell time, and conservative thresholds so small metric fluctuations do not cause traffic to bounce between regions.

Health and capacity are different: a backend can be alive but overloaded. Conversely, a backend may have spare capacity but be unsuitable for a particular tenant or data locality requirement.

## Q188. How do you define a dependency budget?

**Answer**

A dependency budget expresses how much latency, failure rate, concurrency, or capacity a caller can safely consume from a dependency while meeting its own SLO.

Define:
- An end-to-end request deadline.
- A timeout allocation for each critical dependency.
- A maximum number of concurrent calls.
- A retry budget and idempotency policy.
- Fallback behavior and criticality classification.
- Observability for dependency latency, errors, and saturation.

Do not allocate every downstream timeout to the full end-to-end deadline. Include time for application processing, serialization, and response delivery. Dependency budgets make cascading failure less likely and create a shared contract between service owners.

## Q189. How do you run a chaos experiment for capacity and reliability?

**Answer**

Start with a hypothesis and a bounded blast radius. For example: “If one worker node is unavailable during peak traffic, the service will remain within its latency SLO and recover within the agreed time.”

Define steady-state metrics, target failure, abort conditions, affected environment, communication plan, and rollback. Inject one fault at a time where possible. Observe scheduling, load redistribution, autoscaling, retries, queue behavior, and dependency saturation. Restore the system and verify that it returns to steady state.

A chaos experiment is successful when it produces trustworthy evidence, even if it reveals a weakness. Do not run uncontrolled experiments against production or customer workloads without explicit authorization and safeguards.

## Q190. What should a reliability review contain?

**Answer**

A useful review combines customer outcomes with technical evidence.

- SLO attainment and error-budget consumption.
- Incident trends, severity, recurrence, and time to detect/mitigate.
- Capacity headroom and saturation risks.
- Change failure rate and rollback performance.
- Dependency health and operational ownership.
- Disaster-recovery and chaos-test results.
- Security and compliance risks.
- Cost per unit of successful workload.
- Prioritized actions with owners, due dates, and measurable outcomes.

Avoid turning the review into a dashboard recital. Explain what changed, what risk is increasing, which decisions are needed, and how success will be measured.

## Q191. How do you prioritize reliability work against feature delivery?

**Answer**

Use customer impact, risk, and evidence rather than treating reliability as a competing personal preference.

Classify work by severity: active SLO breach, recurring high-impact failure, known single point of failure, approaching capacity limit, or lower-risk hygiene. Use error budgets and incident evidence to negotiate delivery pace. Where possible, design reliability improvements into feature work through safe rollout, observability, idempotency, and dependency controls.

A Principal engineer makes the trade-off explicit: what risk is accepted, who owns it, what signal would trigger a change, and when the decision will be revisited.

## Q192. How do you lead a cross-team incident when ownership is unclear?

**Answer**

Establish a single incident commander, a shared timeline, and clear workstreams. Separate coordination from technical investigation. Assign owners to customer impact, service diagnosis, infrastructure, communications, and mitigation. Ask teams to report observations and hypotheses with evidence.

Avoid blame and avoid parallel changes that obscure causality. If ownership is unclear, the incident commander should route tasks to the team with the closest operational knowledge while leadership resolves long-term ownership afterward. Close with corrective actions that include ownership, deadlines, and verification.

## Q193. How do you measure whether an SRE initiative is successful?

**Answer**

Define the desired customer and operational outcome before implementing the initiative.

For example, a self-service deployment platform may be evaluated using deployment lead time, change failure rate, rollback time, adoption, developer effort, and service SLOs. Automation volume alone is not success if it increases failure rate or shifts toil to another team.

Establish a baseline, define measurement windows, segment by workload or team, and account for changes in traffic and product mix. Publish both positive and negative results.

## Q194. How do you prevent a platform team from becoming a bottleneck?

**Answer**

Build paved roads with documented contracts, safe defaults, self-service workflows, and clear escalation paths. Automate common requests and expose reusable modules, templates, and APIs. Use policy-as-code and automated validation to enforce non-negotiable controls without requiring manual review for every routine change.

Measure platform adoption, time to first deployment, ticket volume, exception rate, and developer satisfaction. Keep a feedback loop with application teams. A platform should reduce cognitive load and operational friction, not centralize every decision.

## Q195. How do you decide whether to build or buy an internal platform capability?

**Answer**

Compare strategic differentiation, total cost of ownership, integration effort, operational burden, security/compliance, extensibility, and vendor lock-in. Include the cost of maintaining the capability over several years, not only initial implementation.

Build when the capability is core to the organization's differentiation or existing solutions cannot meet important requirements. Buy when a mature product provides the needed capability with lower lifecycle cost and acceptable risk. Consider a hybrid approach with an internal abstraction around a managed product.

## Q196. How do you communicate a reliability risk to senior leadership?

**Answer**

Translate technical evidence into business exposure and a decision request.

A concise structure:
1. Customer or business outcome at risk.
2. Evidence and confidence level.
3. Likely failure scenario and impact.
4. Options, cost, and residual risk.
5. Recommendation and decision deadline.
6. Owner and verification plan.

Avoid unexplained acronyms and false precision. State assumptions and uncertainty. Leadership should understand what happens if no action is taken and what investment changes the risk.

## Q197. How do you mentor engineers toward stronger operational ownership?

**Answer**

Give engineers progressive responsibility: service dashboards, runbooks, deployment safety, on-call shadowing, incident participation, and post-incident actions. Coach them to reason from symptoms to hypotheses, use evidence, communicate clearly, and make reversible mitigations.

Do not measure growth only by the number of incidents handled. Look for better diagnosis, fewer repeat failures, stronger automation, clearer ownership, and improved design decisions. Create a blameless environment while maintaining accountability for follow-through.

## Q198. What would you do in your first 90 days as a Principal SRE?

**Answer**

**Days 1–30:** Learn the business-critical services, architecture, ownership model, SLOs, incident history, deployment process, capacity assumptions, and current reliability risks. Build relationships with engineering, product, security, and operations.

**Days 31–60:** Validate the highest-risk assumptions with data. Review critical paths, dependency failure modes, capacity and disaster recovery. Identify repeated toil and systemic incident patterns. Agree on a small number of measurable priorities.

**Days 61–90:** Deliver one or two high-leverage improvements, establish an operating review and ownership model, and publish a prioritized roadmap with milestones, dependencies, and success measures.

Do not arrive with a generic platform rewrite proposal before understanding the organization's constraints and existing strengths.

## Q199. How do you decide when to stop optimizing performance?

**Answer**

Stop when further optimization has low customer value relative to its engineering, operational, and financial cost, provided the system meets its SLO and has adequate resilience headroom.

Use profiling and production evidence to identify the critical path. Quantify the expected latency or throughput improvement and the risk of the change. Consider maintainability, correctness, security, and operational complexity. Preserve a baseline and rollback path.

Optimization is not a goal by itself. The goal is a system that meets customer needs reliably at a sustainable cost.

## Q200. What distinguishes a Principal SRE from a strong senior SRE?

**Answer**

A strong senior SRE can solve difficult technical problems and operate complex systems. A Principal SRE repeatedly improves the system and organization beyond the boundaries of one team.

That includes:
- Setting technical direction across services or domains.
- Identifying systemic risks before they become incidents.
- Aligning reliability investments with business outcomes.
- Establishing reusable standards and paved roads.
- Influencing teams without relying on direct authority.
- Developing other engineers and future technical leaders.
- Making explicit trade-offs across reliability, delivery speed, security, and cost.
- Measuring whether changes improve customer outcomes over time.

The distinction is sustained organizational leverage, not title, meeting count, or the size of an individual design document.

---

## Batch 16 reconstructed coverage

This file completes the reconstructed Q161–Q200 sequence in this repository. It does **not** certify that the historical Batch 16 source has been recovered verbatim. See [SOURCE_INVENTORY.md](../../read.html?path=SOURCE_INVENTORY.md).

## Quick self-check

<details>
<summary>The primary region is unavailable and the replica is behind. Do you fail over immediately?</summary>

Use the service's agreed RTO/RPO and the measured replication lag to quantify customer impact; confirm the old writer can be fenced and the target has capacity and quota. Follow the documented decision owner and consistency policy, then verify reads, writes, and reconciliation after promotion. If the replica is outside the acceptable loss window, explain the recovery choice rather than implying zero data loss.

</details>
