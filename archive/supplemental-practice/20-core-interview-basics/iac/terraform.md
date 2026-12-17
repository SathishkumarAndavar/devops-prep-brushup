# Terraform: core interview question

## Q314. What are the main Terraform workflow steps, and what does the plan protect you from?

**Answer**

Initialize providers and modules, validate configuration, create and review a plan, then apply the approved change using the intended state and workspace. A plan previews proposed operations but cannot guarantee that external systems will not change before apply. Protect remote state, use locking and version control, review destructive replacements, and never treat `-target` as a routine deployment strategy.

**Reference:** [Terraform CLI workflow](https://developer.hashicorp.com/terraform/cli/run).

## Q361. When should you use Terraform `count` versus `for_each`?

**Answer**

Use `count` for a number of near-identical instances addressed by numeric index. Use `for_each` when instances have stable keys from a map or set, so adding or removing one item does not shift the identity of unrelated instances. Changing resource identity can still require state moves or replacements; inspect the plan and use `moved` blocks for intentional refactors.

**Reference:** [Terraform `count`](https://developer.hashicorp.com/terraform/language/meta-arguments/count) and [`for_each`](https://developer.hashicorp.com/terraform/language/meta-arguments/for_each).

## Q362. What does Terraform state track, and how is it different from the provider lock file?

**Answer**

State maps Terraform resource addresses to real infrastructure objects and stores attributes needed to plan changes; it may contain sensitive values. Keep it in a protected remote backend with access control, encryption, versioning, and locking where supported. `.terraform.lock.hcl` records selected provider versions and checksums for reproducible initialization; it is committed to version control and is not a substitute for state protection or locking.

**Reference:** [Terraform state](https://developer.hashicorp.com/terraform/language/state) and [dependency lock file](https://developer.hashicorp.com/terraform/language/files/dependency-lock).

## Q364. When should you use Terraform `depends_on`?

**Answer**

Terraform infers dependencies when one resource references another resource's attributes. Use explicit `depends_on` only when there is a real ordering dependency Terraform cannot infer, such as a service requiring a separate policy attachment to exist first. Broad dependencies can make plans more conservative and delay replacement decisions, so prefer direct references and inspect the graph and plan.

```hcl
resource "example_service" "app" {
  name = "app"

  depends_on = [example_policy_attachment.app]
}
```

The example is illustrative: use the provider's actual resource types and model data dependencies with references whenever possible.

**Reference:** [Terraform `depends_on`](https://developer.hashicorp.com/terraform/language/meta-arguments/depends_on).

## Q365. Which Terraform built-in functions are useful in everyday configuration?

**Answer**

Common functions include `merge` for maps, `concat` for lists, `coalesce` for the first non-empty value, `try` for handling known expression errors, `cidrsubnet` for subnet calculations, and `jsonencode` for valid JSON generation. Prefer direct references and clear expressions when possible; use `terraform console` to test expressions and avoid hiding invalid inputs with overly broad `try` fallbacks.

```hcl
locals {
  tags        = merge(var.common_tags, { Environment = var.environment })
  app_subnet  = cidrsubnet(var.vpc_cidr, 8, 2)
  policy_json = jsonencode({ effect = "Allow", actions = ["read"] })
}
```

**Reference:** [Terraform built-in functions](https://developer.hashicorp.com/terraform/language/functions) and [`terraform console`](https://developer.hashicorp.com/terraform/cli/commands/console).

## Q390. How do you enable verbose Terraform logs for troubleshooting?

**Answer**

Set `TF_LOG` to a level such as `TRACE`, `DEBUG`, `INFO`, `WARN`, or `ERROR`; `TRACE` is the most verbose. Set `TF_LOG_PATH` to append logs to a file, but `TF_LOG` must also be enabled. For example:

```sh
TF_LOG=DEBUG TF_LOG_PATH=terraform-debug.log terraform plan
```

Use the least verbose level that can reproduce the issue, restrict access to the log, and remove or securely archive it afterward: provider logs can expose resource attributes, request details, or sensitive values. `TF_LOG_CORE` and `TF_LOG_PROVIDER` can narrow logging to Terraform core or provider plugins.

**Reference:** [Terraform debugging and logging](https://developer.hashicorp.com/terraform/internals/debugging).
