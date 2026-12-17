# Azure: core interview question

## Q309. How do Azure resource hierarchy and RBAC scopes help limit blast radius?

**Answer**

Management groups, subscriptions, resource groups, and resources organize policy and access inheritance. Azure RBAC assignments bind a principal to a role at a scope; use the narrowest scope that supports the task, separate human and workload identities, and review inherited access. Resource organization is not a substitute for network segmentation, data protection, or monitoring.

**Reference:** [Azure RBAC scope](https://learn.microsoft.com/azure/role-based-access-control/scope-overview).
