# Disaster recovery: core interview question

## Q333. What do RPO and RTO mean, and how do you verify them?

**Answer**

RPO is the maximum tolerable data loss measured in time; RTO is the target time to restore service after disruption. Translate both into backup frequency, replication, recovery dependencies, and runbooks. A configured backup does not prove recoverability: regularly restore into an isolated environment, measure actual time and data point, and record gaps against the agreed objectives.

**Reference:** [Google SRE: Disaster planning](https://sre.google/sre-book/disaster-planning/).
