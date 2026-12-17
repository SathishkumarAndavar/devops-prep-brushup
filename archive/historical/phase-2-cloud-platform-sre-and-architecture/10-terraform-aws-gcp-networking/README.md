# Terraform, AWS, GCP, and Networking

**Source:** Interview Preparation Plan.pdf, pages 429-478. Original numbering, answers, code, commands and ordering are retained. The supplied edition and its visual links are documented in the companion section below.

**Study companion:** Pair these prompts with the [networking and security guide](../../read.html?path=guides/05-networking-security.md) and its request-path troubleshooting flow.

## Visual companion

> These images come from the supplied 775-page PDF. Their physical page numbers are separate from the historical 922-page edition cited in the source note above. See the [complete visual index](../../read.html?path=resources/source-materials/visuals/README.md), the [editable supplemental flows](../../read.html?path=resources/diagrams/README.md), and the [node selection, cloud storage, and cache guide](../../read.html?path=guides/13-node-selection-storage-cache.md).

### GCP networking — supplied PDF page 82

![GCP networking, extracted from supplied PDF physical page 82](../../resources/source-materials/visuals/gcp-networking-p82.jpg)

**Review:** Identify project and VPC boundaries, routes, private access, and cluster connectivity.

### Multi-region disaster recovery — supplied PDF page 3

![Multi-region disaster recovery, extracted from supplied PDF physical page 3](../../resources/source-materials/visuals/multiregion-disaster-recovery-p03.jpg)

**Review:** Identify write ownership, replication lag, failover authority, split-brain prevention, and tested recovery objectives.


## Original PDF page 429

12/15/26, 6:48 PM                                                Interview Preparation Plan



     Batch 4 covered RBAC, authentication, OPA, Gatekeeper, admission controllers, Secrets
     encryption, Vault, workload identity, Linux capabilities, seccomp, Pod Security Admission,
     image signing, SBOMs and enterprise security architecture.
     You said:
                                                                                              Batch 5

     ChatGPT said:
     Batch 5 of 10 — Terraform, Infrastructure as Code, AWS/GCP Networking
     and Cloud Architecture
       Questions 221–275
     This batch focuses on Terraform internals, state management, reusable modules, large-scale
     infrastructure automation, AWS/GCP networking, hybrid connectivity and production
     troubleshooting.
     These are especially important for Lead and Principal DevOps/SRE interviews because
     interviewers often test whether you can design infrastructure platforms, not just write
     Terraform resources.
     A. Terraform fundamentals and internals
     221. Explain Terraform architecture and its execution lifecycle.
     Scenario: You need to provision an EKS cluster, VPC, subnets, IAM roles and node groups
     using Terraform.
     Architecture




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 430

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Terraform lifecycle:
      1. init : Initialize working directory and download providers/modules.
      2. validate : Validate configuration syntax and internal consistency.
      3. fmt : Format Terraform files.
      4. plan : Calculate proposed changes.
      5. apply : Execute changes.
      6. destroy : Destroy managed infrastructure.
     Commands
     terraform init
     terraform fmt -recursive
     terraform validate
     terraform plan -out=tfplan
     terraform show tfplan
     terraform apply tfplan


     Senior-level answer: Terraform uses providers to communicate with APIs and state to map
     configuration to real infrastructure. Its dependency graph determines the order of
     operations. I would always review a saved plan before applying production changes.
     222. What happens internally when you run terraform apply ?
     Scenario: A pipeline applies Terraform changes to production AWS infrastructure.
     Execution flow




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 431

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Important concepts:
        Configuration parsing.
        Provider initialization.
        State loading.
        Dependency graph construction.
        Refresh and planning.
        Resource CRUD operations.
        State persistence.
     Commands
     terraform plan
     terraform apply
     terraform state list
     terraform show


     Senior-level answer: Terraform is declarative. It compares the desired configuration with the
     current state and remote objects, then determines the operations needed to converge the
     infrastructure.
     223. What is Terraform state? Why is it important?
     Scenario: Your Terraform configuration defines 200 AWS resources. Terraform must know
     which cloud resources correspond to which configuration blocks.
     Answer: Terraform state maintains the mapping between Terraform resource addresses and
     real infrastructure objects, along with resource attributes and metadata.
     Example
     resource "aws_s3_bucket" "logs" {
         bucket = "company-production-logs"
     }



https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 432

12/15/26, 6:48 PM                                                 Interview Preparation Plan



     Terraform may record an address similar to:
     aws_s3_bucket.logs


     Commands
     terraform state list
     terraform state show aws_s3_bucket.logs
     terraform show


     Why state matters:
         Resource-to-object mapping.
         Dependency tracking.
         Attribute caching.
         Change detection.
         Resource lifecycle management.
     Senior-level answer: State is operationally sensitive and must be protected like production
     data. It may contain secrets or sensitive attributes, even when output values are marked
     sensitive.
     224. What is the difference between local and remote Terraform state?
     Scenario: Five engineers need to collaborate on the same production Terraform project.
     Local state                                                 Remote state
     Stored on a local machine                                   Stored in shared backend
     Difficult team collaboration                                Centralized collaboration
     Locking depends on backend support                          Backend may support locking
     Higher risk of accidental loss                              Centralized durability and access control
     AWS example
     terraform {
         backend "s3" {
             bucket                  = "company-terraform-state"
             key                     = "production/network/terraform.tfstate"
             region                  = "ap-south-1"


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 433

12/15/26, 6:48 PM                                                Interview Preparation Plan



             encrypt                 = true
             use_lockfile = true
         }
     }


     Commands
     terraform init
     terraform state pull
     terraform state list


     Senior-level answer: I would use a remote backend with encryption, strict IAM access,
     versioning, audit logs and supported state locking. The exact locking mechanism depends
     on the Terraform version and backend capabilities.
     225. Explain Terraform state locking. What happens if two pipelines run
     simultaneously?
     Scenario: Two CI pipelines try to modify the same VPC simultaneously.
     Architecture




     Commands


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 434

12/15/26, 6:48 PM                                                Interview Preparation Plan




     terraform plan -lock-timeout=5m
     terraform apply -lock-timeout=5m
     terraform force-unlock <LOCK_ID>


     Important: force-unlock should only be used after confirming that no active Terraform
     operation owns the lock.
     Senior-level answer: State locking prevents concurrent state modifications. I would serialize
     production applies through CI/CD concurrency controls and rely on backend locking as an
     additional protection.
     226. What is the difference between terraform plan and terraform apply ?
     Answer:
     Plan                                                                Apply
     Calculates proposed changes                                         Executes changes
     Does not intentionally modify managed infrastructure                Creates, updates or destroys infrastructure
     Useful for review                                                   Changes real infrastructure
     Can save an execution plan                                          Can apply a saved plan
     Commands
     terraform plan -out=prod.tfplan
     terraform show prod.tfplan
     terraform apply prod.tfplan


     Senior-level answer: I would generate a saved plan in CI, expose it for approval, and apply
     that exact plan to reduce the risk of configuration changes between review and execution.
     227. Explain Terraform dependency graphs. What are implicit and explicit
     dependencies?
     Scenario: An EC2 instance requires a security group to exist before creation.
     Implicit dependency


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 435

12/15/26, 6:48 PM                                                   Interview Preparation Plan




     resource "aws_security_group" "app" {
         name         = "app-sg"
         vpc_id = aws_vpc.main.id
     }


     resource "aws_instance" "app" {
         ami                                        = "ami-12345678"
         instance_type                              = "t3.medium"
         vpc_security_group_ids = [aws_security_group.app.id]
     }


     Terraform detects the reference automatically.
     Explicit dependency
     resource "aws_instance" "app" {
         ami                       = "ami-12345678"
         instance_type = "t3.medium"


         depends_on = [
             aws_iam_role_policy_attachment.app
         ]
     }


     Commands
     terraform graph | dot -Tsvg > graph.svg
     terraform plan


     Senior-level answer: Prefer implicit dependencies through resource references. Use
      depends_on only when a real dependency cannot be expressed through an attribute
     reference.
     228. What is the difference between count and for_each ?
     Scenario: You need to provision multiple S3 buckets for different environments.
     Using count
     variable "environments" {
         default = ["dev", "stage", "prod"]


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 436

12/15/26, 6:48 PM                                                Interview Preparation Plan



     }


     resource "aws_s3_bucket" "logs" {
         count        = length(var.environments)
         bucket = "company-${var.environments[count.index]}-logs"
     }


     Using for_each
     variable "environments" {
         default = toset(["dev", "stage", "prod"])
     }


     resource "aws_s3_bucket" "logs" {
         for_each = var.environments
         bucket           = "company-${each.key}-logs"
     }


     Comparison
     count                                                              for_each
     Uses numeric indexes                                               Uses stable keys
     Best for identical instances                                       Better for named instances
     List reordering can cause address changes                          Keys provide more stable addresses
     Senior-level answer: For named infrastructure such as environments, services and
     accounts, I generally prefer for_each because resource identity is more stable and
     readable.
     229. What are Terraform modules? How would you design reusable modules?
     Scenario: You need to provision EKS clusters across 20 AWS accounts.
     Architecture




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 437

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Example module structure
     terraform/
     ├── main.tf
     ├── variables.tf
     ├── outputs.tf
     ├── providers.tf
     └── modules/
             ├── vpc/
             │      ├── main.tf
             │      ├── variables.tf
             │      └── outputs.tf
             └── eks/
                    ├── main.tf
                    ├── variables.tf
                    └── outputs.tf


     Module usage
     module "vpc" {
         source = "./modules/vpc"


         name                 = "production"
         cidr_block = "10.10.0.0/16"
     }


     Senior-level answer: Modules should expose a clean interface, validate inputs, define useful
     outputs, support versioning and avoid unnecessary abstraction. I would keep environment-
     specific configuration outside reusable modules.


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 438

12/15/26, 6:48 PM                                                Interview Preparation Plan



     230. How do you version Terraform modules?
     Scenario: A shared EKS module is used by 30 teams. A new module release must not
     unexpectedly break existing environments.
     Git source example
     module "eks" {
         source = "git::https://github.com/company/terraform-modules.git//modules/e
     }


     Registry source example
     module "vpc" {
         source         = "terraform-aws-modules/vpc/aws"
         version = "5.21.0"
     }


     Best practices:
         Use semantic versioning.
         Pin versions.
         Maintain changelogs.
         Run module tests.
         Introduce breaking changes in major versions.
         Promote releases gradually.
     Senior-level answer: I would use immutable module release references, automated
     compatibility tests and a controlled upgrade process. Avoid relying on an unpinned main
     branch in production.
     231. What is the difference between a Terraform provider and a module?
     Answer:
        Provider: Integrates Terraform with an API or platform.
        Module: Packages Terraform configuration into reusable infrastructure components.
     Example
     provider "aws" {
         region = "ap-south-1"



https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 439

12/15/26, 6:48 PM                                                Interview Preparation Plan



     }


     module "vpc" {
         source = "./modules/vpc"
     }


     Commands
     terraform providers
     terraform init
     terraform providers lock


     Senior-level answer: Providers implement resource and data-source behavior. Modules
     compose providers and resources into higher-level infrastructure abstractions.
     232. What is the purpose of .terraform.lock.hcl ?
     Scenario: Your local Terraform run works, but another engineer downloads a different
     provider version and gets unexpected behavior.
     Answer: The dependency lock file records selected provider versions and checksums.
     Commands
     terraform init
     terraform providers lock
     git status


     Best practices:
         Commit .terraform.lock.hcl .
         Pin provider version constraints.
         Review provider upgrades.
         Test upgrades in non-production first.
     Senior-level answer: The lock file improves repeatability by ensuring consistent provider
     selection and package integrity checks across developer machines and CI runners.



https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 440

12/15/26, 6:48 PM                                                Interview Preparation Plan



     233. How do you manage multiple environments such as dev, stage and
     production?
     Scenario: A platform has three environments with different cluster sizes, networking and
     security requirements.
     Recommended structure
     terraform/
     ├── modules/
     │       ├── vpc/
     │       └── eks/
     └── environments/
             ├── dev/
             │      ├── main.tf
             │      └── terraform.tfvars
             ├── stage/
             │      ├── main.tf
             │      └── terraform.tfvars
             └── prod/
                    ├── main.tf
                    └── terraform.tfvars


     Approaches:
          Separate root configurations and state per environment.
          Shared versioned modules.
          Environment-specific variables.
          Separate cloud accounts or projects for strong isolation.
          Independent approval policies.
     Senior-level answer: I prefer separate state and clearly isolated production boundaries.
     Workspaces can help with certain use cases, but I would not use workspaces as the only
     isolation mechanism for high-risk environments.
     234. What are Terraform workspaces? When should you use them?
     Scenario: You want to create multiple instances of the same Terraform configuration.
     Commands
     terraform workspace list
     terraform workspace new dev


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 441

12/15/26, 6:48 PM                                                Interview Preparation Plan



     terraform workspace new prod
     terraform workspace select prod
     terraform workspace show


     Answer: Workspaces provide separate state instances associated with one configuration.
     Use cases:
          Similar short-lived environments.
          Independent state instances for the same configuration.
     Avoid relying on them alone when:
          Production requires separate access controls.
          Different environments need different providers or architectural boundaries.
          Strong account or project isolation is required.
     Senior-level answer: Workspaces are state separation, not full infrastructure or security
     isolation. For critical production systems, separate root configurations, backends and cloud
     accounts/projects often provide clearer boundaries.
     235. What are Terraform data sources? How are they different from resources?
     Scenario: You need to create an EC2 instance using an existing VPC.
     Data source
     data "aws_vpc" "existing" {
         id = "vpc-[REDACTED PHONE]"
     }


     resource "aws_instance" "app" {
         ami                       = "ami-12345678"
         instance_type = "t3.medium"
         subnet_id                 = "subnet-12345678"
     }


     Answer:
        Resource: Manages the lifecycle of infrastructure.
        Data source: Reads information about existing infrastructure.
     Commands

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 442

12/15/26, 6:48 PM                                                Interview Preparation Plan




     terraform plan
     terraform console


     Senior-level answer: Data sources are useful for integrating with infrastructure managed
     elsewhere, but I would ensure dependencies and lookup filters are deterministic. Avoid
     ambiguous data lookups that can select the wrong production resource.
     236. What is the difference between terraform refresh , plan and apply ?
     Answer:
             terraform plan              : Calculates changes and normally refreshes remote objects as part of
            planning.
                         : Executes a plan.
             terraform apply
        terraform refresh : Historically refreshed state from remote infrastructure; this
        command is deprecated in modern Terraform workflows.
     Modern alternative
     terraform plan -refresh-only
     terraform apply -refresh-only


     Scenario: An engineer manually changes an EC2 instance type in AWS.
     terraform plan -refresh-only
     terraform plan


     Senior-level answer: I would use refresh-only planning to inspect drift and update state
     deliberately. Then I would decide whether to revert the manual change or update the
     Terraform configuration.
     237. How do you handle Terraform drift?
     Scenario: Someone manually modifies a security group in AWS console. Terraform
     configuration still expects the old rules.
     Architecture



https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 443

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Commands
     terraform plan
     terraform plan -refresh-only
     terraform show


     Senior-level answer: I would identify the owner and reason for drift, then reconcile the
     desired state. I would not automatically apply every drift correction without understanding
     whether the change was an intentional emergency fix.
     238. How do you import existing AWS infrastructure into Terraform?
     Scenario: A production VPC was created manually, and you want Terraform to manage it.
     Traditional import block
     import {
         to = aws_vpc.main
         id = "vpc-[REDACTED PHONE]"
     }


     resource "aws_vpc" "main" {
         cidr_block = "10.0.0.0/16"
     }


     Commands


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 444

12/15/26, 6:48 PM                                                Interview Preparation Plan




     terraform plan
     terraform apply
     terraform state show aws_vpc.main


     You can also use the CLI:
     terraform import aws_vpc.main vpc-[REDACTED PHONE]


     Senior-level answer: Importing is only the start. I would reconstruct the complete desired
     configuration, run plans and reconcile differences before allowing normal automated
     changes.
     239. What is the difference between terraform taint and -replace ?
     Scenario: An EC2 instance is unhealthy and needs replacement.
     Modern approach
     terraform plan -replace=aws_instance.app
     terraform apply -replace=aws_instance.app


     Answer:
             -replaceexplicitly requests replacement for a resource in a planning operation.
         terraform taint was an older workflow for marking resources for replacement and is
         deprecated.
     Senior-level answer: I would use -replace after confirming that replacement will not
     cause data loss or service interruption. For stateful resources, I would plan backup and
     migration procedures first.
     240. What are lifecycle meta-arguments in Terraform?
     Scenario: A production database must not be accidentally destroyed during an
     infrastructure change.
     Example
     resource "aws_db_instance" "main" {
         identifier = "production-db"



https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 445

12/15/26, 6:48 PM                                                Interview Preparation Plan



         lifecycle {
             prevent_destroy = true
         }
     }


     Other useful lifecycle options:
     lifecycle {
         create_before_destroy = true
         ignore_changes                           = [tags]
     }


     Explanation:
             prevent_destroy : Blocks Terraform destroy or replacement that requires destruction.
           create_before_destroy : Creates replacement before destroying the old object where
          supported.
           ignore_changes : Ignores selected attribute changes during planning.

     Senior-level answer: Lifecycle controls must be used carefully. ignore_changes can hide
     drift, while create_before_destroy can temporarily require extra capacity or conflict with
     unique naming constraints.
     241. How do you protect Terraform sensitive variables?
     Scenario: A database password is supplied through Terraform and must not appear in plan
     output or logs.
     Example
     variable "db_password" {
         type               = string
         sensitive = true
     }


     Environment variable
     export TF_VAR_db_password='use-a-secure-secret-injection-method'
     terraform plan




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 446

12/15/26, 6:48 PM                                                Interview Preparation Plan



     Important: The sensitive flag redacts normal CLI display; it does not guarantee that the
     value is absent from state or every provider interaction.
     Senior-level answer: I would avoid embedding secrets in configuration and use secure
     runtime injection, sensitive outputs and encrypted remote state. Prefer cloud-native secret
     managers for application credentials.
     242. How do you handle provider version conflicts?
     Scenario: A Terraform module requires AWS provider version 5.x, but the root configuration
     uses version 4.x.
     Example
     terraform {
         required_providers {
             aws = {
                    source      = "hashicorp/aws"
                    version = ">= 5.0, < 6.0"
             }
         }
     }


     Commands
     terraform providers
     terraform init
     terraform init -upgrade


     Senior-level answer: I would inspect all module constraints and select a compatible version
     range. Provider upgrades should be tested because resource schemas and behavior can
     change between major versions.
     243. How do you troubleshoot Error acquiring the state lock ?
     Scenario: Terraform CI fails because another operation holds the state lock.
     Commands
     terraform plan -lock-timeout=10m
     terraform state pull



https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 447

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Troubleshooting:
       1. Identify the lock owner.
       2. Check active pipeline executions.
       3. Verify whether the operation is still running.
       4. Wait or terminate the abandoned operation safely.
       5. Unlock only if the lock is genuinely stale.
     terraform force-unlock <LOCK_ID>


     Senior-level answer: I would never blindly force-unlock production state. An active
     operation could be writing state, and forcing another apply may corrupt or conflict with state
     management.
     244. How do you implement Terraform CI/CD with GitHub Actions?
     Scenario: Every pull request should run Terraform validation and show a plan. Production
     apply requires approval.
     Architecture




     Example GitHub Actions workflow


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 448

12/15/26, 6:48 PM                                                    Interview Preparation Plan




     name: Terraform CI


     on:
         pull_request:
             paths:
                    - "terraform/**"


     permissions:
         contents: read


     jobs:
         validate:
             runs-on: ubuntu-latest
             defaults:
                    run:
                     working-directory: terraform
             steps:
                    - uses: actions/checkout@v4


                    - uses: hashicorp/setup-terraform@v3


                    - run: terraform fmt -check -recursive


                    - run: terraform init -backend=false


                    - run: terraform validate


     Senior-level answer: I would use OIDC federation to obtain short-lived cloud credentials,
     separate plan and apply permissions, protect production environments and serialize applies
     per state. I would also pin third-party GitHub Actions to reviewed immutable references in a
     hardened production pipeline.
     245. How do you test Terraform modules?
     Scenario: Your team maintains a shared VPC module used by 100 applications.
     Testing layers:
     Test                                           Purpose
      fmt                                           Formatting
      validate                                      Configuration correctness

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 449

12/15/26, 6:48 PM                                                     Interview Preparation Plan




     Static analysis                                Security and best practices
     Unit-style tests                               Input/output and expression behavior
     Plan tests                                     Expected infrastructure changes
     Integration tests                              Actual cloud resource behavior
     Commands
     terraform fmt -check
     terraform validate
     tflint
     checkov -d .


     Terraform tests can also be written using .tftest.hcl files in supported Terraform
     versions.
     Senior-level answer: I would combine fast local/static tests with isolated cloud integration
     tests. Module releases should be tested against representative environments before being
     promoted.

     B. Terraform advanced patterns and production scenarios
     246. What is Terragrunt, and why would you use it?
     Scenario: You manage 100 Terraform deployments across multiple AWS accounts and
     environments. There is duplicated backend and provider configuration.
     Answer: Terragrunt is a wrapper around Terraform/OpenTofu that helps manage reusable
     configurations, dependencies, remote state configuration and multi-environment
     deployments.
     Architecture




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 450

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Example structure
     live/
     ├── dev/
     │       ├── vpc/
     │       └── eks/
     ├── stage/
     │       ├── vpc/
     │       └── eks/
     └── prod/
             ├── vpc/
             └── eks/
     modules/
     ├── vpc/
     └── eks/


     Example terragrunt.hcl
     terraform {
         source = "../../../modules/vpc"
     }


     inputs = {
         name                 = "production"
         cidr_block = "10.10.0.0/16"
     }


     Commands
     terragrunt init
     terragrunt plan




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 451

12/15/26, 6:48 PM                                                Interview Preparation Plan



     terragrunt apply
     terragrunt run --all plan


     Senior-level answer: I would use Terragrunt when repeated environment orchestration and
     configuration become difficult to maintain with native Terraform alone. It introduces another
     tool and execution model, so I would avoid adding it without a clear operational benefit.
     247. How do you create a reusable Terraform module for multiple AWS
     accounts?
     Scenario: Your organization has separate development, staging and production AWS
     accounts.
     Architecture




     Provider alias example
     provider "aws" {
         alias        = "dev"
         region = "ap-south-1"


         assume_role {
             role_arn = "arn:aws:iam::[REDACTED PHONE]:role/TerraformRole"
         }
     }



https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 452

12/15/26, 6:48 PM                                                Interview Preparation Plan




     provider "aws" {
         alias        = "prod"
         region = "ap-south-1"


         assume_role {
              role_arn = "arn:aws:iam::[REDACTED PHONE]:role/TerraformRole"
         }
     }


     Senior-level answer: I would separate state by account and environment, use cross-account
     role assumption with least privilege, and maintain one versioned module interface.
     Production would have separate approval and execution permissions.
     248. How do you safely refactor Terraform resource names without recreating
     infrastructure?
     Scenario: You want to rename aws_instance.server to aws_instance.application ,
     but the EC2 instance must remain unchanged.
     Old address
     resource "aws_instance" "server" {
         # configuration
     }


     New address
     resource "aws_instance" "application" {
         # same configuration
     }


     moved {
         from = aws_instance.server
         to         = aws_instance.application
     }


     Commands
     terraform plan
     terraform state list


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 453

12/15/26, 6:48 PM                                                Interview Preparation Plan



     terraform state show aws_instance.application


     Alternative state command
     terraform state mv \
         aws_instance.server \
         aws_instance.application


     Senior-level answer: Use moved blocks for version-controlled refactoring where possible.
     They make state-address migrations visible and repeatable. Always inspect the plan to
     ensure the operation is a state move rather than resource replacement.
     249. How do you manage Terraform resources that depend on resources
     managed by another team?
     Scenario: Your application team needs an existing VPC and subnets managed by the
     network team.
     Approaches:
         Terraform remote-state outputs.
         Data sources.
         Published infrastructure metadata.
         Explicit module interfaces.
     Example
     data "terraform_remote_state" "network" {
         backend = "s3"


         config = {
             bucket = "company-terraform-state"
             key          = "network/prod/terraform.tfstate"
             region = "ap-south-1"
         }
     }



     locals {
         vpc_id               = data.terraform_remote_state.network.outputs.vpc_id
         subnet_ids = data.terraform_remote_state.network.outputs.private_subnet_ids
     }


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 454

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Senior-level answer: Remote state creates a dependency and may expose more state
     information than intended. I would prefer narrowly published outputs or an infrastructure
     catalog where practical, with explicit ownership and compatibility contracts.
     250. How do you prevent accidental deletion of production infrastructure?
     Scenario: An engineer modifies a Terraform variable and the plan proposes deleting a
     production database and VPC.
     Controls:
          prevent_destroy where appropriate.
         Cloud-level deletion protection.
         Production approval.
         Plan review.
         Separate production state.
         Backup and recovery.
         IAM restrictions on destructive operations.
     Example
     resource "aws_db_instance" "production" {
         identifier                        = "production-db"
         deletion_protection = true


         lifecycle {
             prevent_destroy = true
         }
     }


     Commands
     terraform plan
     terraform show
     aws rds describe-db-instances


     Senior-level answer: Terraform safeguards are one layer. I would also implement cloud-side
     deletion protection and restrict who can approve destructive production operations. A
     protected database still needs tested backups and recovery procedures.

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 455

12/15/26, 6:48 PM                                                Interview Preparation Plan



     251. What is the difference between depends_on and module dependency
     ordering in Terragrunt?
     Scenario: Your EKS module depends on VPC resources created by a separate Terraform
     root.
     Answer:
           depends_on expresses a dependency within Terraform's resource/module graph.
          Terragrunt dependency blocks retrieve outputs from another Terragrunt configuration
          and help establish execution dependencies.
     Example
     dependency "vpc" {
         config_path = "../vpc"
     }


     inputs = {
         vpc_id               = dependency.vpc.outputs.vpc_id
         subnet_ids = dependency.vpc.outputs.private_subnet_ids
     }


     Commands
     terragrunt run --all plan
     terragrunt graph-dependencies


     Senior-level answer: Terraform handles dependencies within one configuration graph.
     Terragrunt coordinates dependencies between separate configurations and state
     boundaries. I would keep those boundaries explicit to avoid accidental coupling.
     252. How do you handle Terraform resource creation failures halfway through
     an apply?
     Scenario: Terraform successfully creates a VPC and subnets but fails while creating the EKS
     cluster.
     Answer: Terraform generally records successfully completed resource operations in state. A
     later apply can reconcile the remaining work.
     Commands
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 456

12/15/26, 6:48 PM                                                Interview Preparation Plan




     terraform state list
     terraform state show aws_vpc.main
     terraform plan


     Recovery process:
       1. Inspect the failed resource and error.
       2. Check which resources were created.
       3. Confirm state reflects successful operations.
       4. Fix the underlying issue.
       5. Generate a fresh plan.
       6. Apply after review.
     Senior-level answer: I would not delete the state file or manually recreate resources. I would
     reconcile actual cloud resources with Terraform state and configuration, then retry safely.

     C. AWS networking and cloud architecture
     253. Explain AWS VPC architecture.
     Scenario: You need to build a highly available production application across three Availability
     Zones.
     Architecture




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 457

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Key components:
         VPC: Isolated logical network.
         Subnet: IP range within an Availability Zone.
         Internet Gateway: Enables internet connectivity for appropriately routed resources.
         NAT Gateway: Enables outbound internet access from private subnets.
         Route Table: Controls routing.
         Security Group: Stateful resource-level firewall.
         Network ACL: Stateless subnet-level filter.
     Commands
     aws ec2 describe-vpcs
     aws ec2 describe-subnets
     aws ec2 describe-route-tables
     aws ec2 describe-security-groups


     Senior-level answer: I would use multiple Availability Zones, public subnets for internet-
     facing load balancers, private subnets for application nodes, and isolated subnets for
     databases where possible. NAT and routing design should account for availability and cost.
     254. Explain the difference between public and private subnets in AWS.
     Scenario: Your EKS worker nodes should not receive public IP addresses.
     Answer:
     Public subnet                                                     Private subnet
     Route to Internet Gateway                                         No direct route to Internet Gateway
     Can host internet-facing load balancers                           Commonly hosts application nodes
     Public IP may be assigned                                         Public IP generally disabled
     Internet connectivity depends on route and security               Outbound access may use NAT or private
     controls                                                          endpoints
     Route table examples
     Public:
     0.0.0.0/0 → Internet Gateway


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 458

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Private:
     0.0.0.0/0 → NAT Gateway


     Commands
     aws ec2 describe-route-tables
     aws ec2 describe-subnets


     Senior-level answer: A subnet is not public simply because its name contains public . Its
     routing configuration determines whether it has a route to an Internet Gateway. Resource
     security groups and network ACLs still control traffic.
     255. What is the difference between Internet Gateway and NAT Gateway?
     Scenario: Private EKS nodes need to download container images from the internet but
     should not accept unsolicited inbound internet connections.
     Architecture




     Answer:
        Internet Gateway provides internet routing for eligible VPC resources.

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 459

12/15/26, 6:48 PM                                                   Interview Preparation Plan



        NAT Gateway provides outbound connectivity for private subnet resources without
        directly exposing those resources to unsolicited inbound connections.
     Commands
     aws ec2 describe-internet-gateways
     aws ec2 describe-nat-gateways
     aws ec2 describe-route-tables


     Senior-level answer: I would deploy NAT Gateways per Availability Zone when availability
     and AZ-local routing justify the cost. For AWS services, VPC endpoints may reduce NAT
     dependency and data-transfer charges.
     256. Explain Security Groups versus Network ACLs.
     Scenario: A production application can connect to a database, but the security team wants
     to restrict access further.
     Security Group                                              Network ACL
     Stateful                                                    Stateless
     Attached to network interfaces                              Associated with subnets
     Allow rules only                                            Allow and deny rules
     Return traffic automatically allowed                        Return traffic must be explicitly permitted
     Example Security Group rules
     Application SG:
         Inbound TCP 443 from approved client SG


     Database SG:
         Inbound TCP 5432 from Application SG


     Commands
     aws ec2 describe-security-groups
     aws ec2 describe-network-acls




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 460

12/15/26, 6:48 PM                                                Interview Preparation Plan



     Senior-level answer: I would primarily use security groups for workload-level segmentation.
     Network ACLs provide an additional subnet boundary, but their stateless behavior and rule
     ordering require careful design.
     257. How does AWS VPC peering work? What are its limitations?
     Scenario: Two AWS VPCs in different accounts need private connectivity.
     Architecture




     Steps:
      1. Create peering request.
      2. Accept the request.
      3. Add routes on both sides.
      4. Update security groups and NACLs.
      5. Verify DNS settings if required.
     Commands
     aws ec2 create-vpc-peering-connection \
         --vpc-id <VPC_A> \
         --peer-vpc-id <VPC_B>


     aws ec2 describe-vpc-peering-connections




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 461

12/15/26, 6:48 PM                                                Interview Preparation Plan



     Limitations:
         No transitive routing.
         CIDR ranges must not overlap.
         Large mesh architectures become difficult to manage.
     Senior-level answer: VPC peering is useful for a small number of direct connections. For
     many VPCs and centralized routing, I would evaluate Transit Gateway.
     258. What is AWS Transit Gateway? When would you use it?
     Scenario: Your organization has 50 VPCs across multiple accounts and regions.
     Architecture




     Answer: Transit Gateway is a hub-and-spoke network service that centralizes routing
     between connected VPCs and other supported networks.
     Commands
     aws ec2 describe-transit-gateways
     aws ec2 describe-transit-gateway-attachments
     aws ec2 describe-transit-gateway-route-tables




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 462

12/15/26, 6:48 PM                                                Interview Preparation Plan



     Senior-level answer: I would use Transit Gateway for large multi-account network
     architectures, route segmentation and centralized hybrid connectivity. I would plan route-
     table isolation, attachment ownership, bandwidth and cross-region cost.
     259. Explain AWS VPC endpoints. Compare Gateway and Interface endpoints.
     Scenario: Private EKS nodes must access S3, ECR, CloudWatch and Secrets Manager
     without sending service traffic through a public internet path.
     Answer:
     Gateway endpoint                                               Interface endpoint
     Uses route-table entries                                       Uses endpoint network interfaces
     Supported services include S3 and DynamoDB                     Supports many AWS services
     No hourly endpoint charge in standard                          Generally has hourly and data-processing
     configurations                                                 charges
     Regional routing design                                        Private DNS and security groups are relevant
     Architecture




     Commands
     aws ec2 describe-vpc-endpoints



https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 463

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Senior-level answer: I would use endpoints for supported services to reduce public internet
     and NAT dependency. For EKS, I would also verify the complete service dependency chain,
     such as ECR API, ECR registry and S3 image-layer access.
     260. How do you troubleshoot an EC2 instance that cannot access the internet?
     Scenario: An EC2 instance in a private subnet cannot download packages.
     Troubleshooting flow




     Commands
     ip route
     ip addr
     ip route get 8.8.8.8


     curl -Iv https://example.com
     nslookup example.com


     aws ec2 describe-route-tables
     aws ec2 describe-nat-gateways


     Senior-level answer: I would first determine whether the failure is routing, DNS, security
     filtering or application-level connectivity. For a private subnet, I would verify that its default
     route points to a healthy NAT Gateway and that the NAT's subnet has a route to the Internet
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 464

12/15/26, 6:48 PM                                                Interview Preparation Plan



     Gateway.
     261. What is AWS Direct Connect? How is it different from Site-to-Site VPN?
     Scenario: Your enterprise needs secure connectivity between its data center and AWS.
     Direct Connect                                              Site-to-Site VPN
     Dedicated network connection                                Encrypted IPsec tunnels over the internet
     More predictable network performance                        Internet-path dependent
     Requires circuit/provider setup                             Generally quicker to establish
     Not encrypted by default                                    IPsec encryption
     Architecture




     Commands
     aws directconnect describe-connections
     aws ec2 describe-vpn-connections


     Senior-level answer: Direct Connect is useful for predictable enterprise connectivity and
     high-throughput workloads. VPN provides encrypted connectivity with a faster setup path. A
     hybrid design can use VPN as backup for Direct Connect, with routing and failover tested.

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 465

12/15/26, 6:48 PM                                                Interview Preparation Plan



     262. Explain AWS Route 53 DNS routing policies.
     Scenario: You need to distribute traffic between regions and fail over when the primary
     application becomes unhealthy.
     Policies:
         Simple: Basic DNS response.
         Weighted: Distribute traffic by configured weights.
         Latency: Route users toward lower-latency regions.
         Failover: Primary and secondary routing.
         Geolocation: Route based on user location.
         Geoproximity: Route based on geographic proximity and configured bias.
         Multivalue answer: Return multiple healthy records.
     Architecture




     Commands
     aws route53 list-hosted-zones
     aws route53 list-resource-record-sets \
         --hosted-zone-id <ZONE_ID>




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 466

12/15/26, 6:48 PM                                                       Interview Preparation Plan



     Senior-level answer: I would choose the routing policy based on the application's
     availability, traffic and compliance requirements. DNS failover is not instantaneous because
     of resolver caching and TTLs.     263. Explain AWS load balancer types: ALB, NLB and Gateway Load Balancer.
     Scenario: You need to choose the correct load balancer for HTTP applications, TCP services
     and network security appliances.
     Type                                                 Primary use
     ALB                                                  Layer 7 HTTP/HTTPS routing
     NLB                                                  Layer 4 TCP/UDP/TLS use cases
     Gateway Load Balancer                                Deploy and scale virtual network appliances
     Architecture




     Senior-level answer: I would choose ALB for host/path-based application routing, NLB for
     high-performance transport-layer use cases or static IP requirements, and GWLB for
     inserting network inspection appliances into traffic paths.
     264. How do you design a highly available AWS network across three Availability
     Zones?
     Scenario: A production application must survive an Availability Zone failure.
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 467

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Architecture




     Design considerations:
          Public and private subnets per AZ.
          Multi-AZ load balancer.
          Multiple application replicas.
          NAT strategy per AZ.
          Multi-AZ database.
          Independent health checks.
          Failure testing.
     Senior-level answer: I would ensure that losing one AZ does not remove application
     capacity or outbound connectivity for surviving AZs. I would test failover rather than assume
     that deploying across three AZs automatically makes the system highly available.
     265. What is AWS PrivateLink? How is it different from VPC peering?
     Scenario: A SaaS provider exposes a private API to customers without giving them full
     network connectivity to its VPC.
     Architecture



https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 468

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Answer:
         PrivateLink provides private service connectivity through endpoint services.
         VPC peering provides network-level connectivity between VPCs.
     Senior-level answer: I would use PrivateLink for controlled service exposure across account
     boundaries when consumers should access only a specific service, rather than obtain broad
     network connectivity to the provider VPC.

     D. GCP networking and AWS/GCP comparisons
     266. Explain GCP VPC architecture.
     Scenario: You need to design a GKE production cluster with private nodes, internal services
     and internet-facing applications.
     Architecture




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 469

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Key components:
         VPC network.
         Regional subnets.
         Firewall rules.
         Routes.
         Cloud Router.
         Cloud NAT.
         Private Google Access.
         VPC peering and Private Service Connect.
         Cloud Load Balancing.
     Commands
     gcloud compute networks list
     gcloud compute networks subnets list
     gcloud compute firewall-rules list
     gcloud compute routes list


     Senior-level answer: GCP VPCs are global resources, while subnets are regional. I would
     design subnet ranges, secondary ranges for GKE Pods and Services, firewall policies, NAT
     and private service connectivity before deploying the cluster.
     267. What is the difference between AWS VPC and GCP VPC?
     Feature                          AWS                                   GCP
     VPC scope                        Regional                              Global
     Subnets                          Regional                              Regional
     Network                          VPCs and subnets                      VPCs, subnets and firewall rules
     segmentation
     Internet gateway                 Internet Gateway                      External IP and routing model
     NAT                              NAT Gateway                           Cloud NAT

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 470

12/15/26, 6:48 PM                                                   Interview Preparation Plan




     Private service                  VPC endpoints / PrivateLink              Private Google Access / Private Service
     access                                                                    Connect
     Hybrid routing                   Transit Gateway, VPN, Direct             Cloud Router, VPN, Cloud Interconnect
                                      Connect
     Senior-level answer: Both provide isolated virtual networks, but their scope and routing
     models differ. I would not directly translate an AWS VPC design into GCP without accounting
     for GCP's global VPC architecture and regional subnet design.
     268. What is Cloud NAT in GCP? How does it work?
     Scenario: GKE private nodes need outbound internet connectivity to download external
     dependencies, but must not have public IP addresses.
     Architecture




     Answer: Cloud NAT provides outbound NAT connectivity for eligible resources without
     external IP addresses. It is configured with Cloud Router.
     Commands
     gcloud compute routers list


     gcloud compute routers nats list \




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 471

12/15/26, 6:48 PM                                                Interview Preparation Plan



         --router=<ROUTER_NAME> \
         --region=<REGION>


     Senior-level answer: I would size NAT IP allocation and port capacity for expected
     connection volume, monitor NAT errors and consider private access paths for Google APIs.
     Cloud NAT does not provide unsolicited inbound connectivity to private nodes.
     269. Explain Private Google Access.
     Scenario: Your GKE nodes have no external IP addresses but must access Google APIs such
     as Cloud Storage.
     Answer: Private Google Access enables eligible resources without external IP addresses to
     reach supported Google APIs and services through private access paths.
     Architecture




     Commands
     gcloud compute networks subnets describe <SUBNET> \
         --region=<REGION> \
         --format="yaml(privateIpGoogleAccess)"


     Enable it:

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 472

12/15/26, 6:48 PM                                                Interview Preparation Plan




     gcloud compute networks subnets update <SUBNET> \
         --region=<REGION> \
         --enable-private-ip-google-access


     Senior-level answer: I would enable Private Google Access for private workloads that need
     supported Google APIs, configure DNS and firewall policies correctly, and use Cloud NAT
     separately for general internet access.
     270. What is VPC Network Peering in GCP? What are its limitations?
     Scenario: Two GCP VPCs in different projects need private communication.
     Architecture




     Commands
     gcloud compute networks peerings list \
         --network=<NETWORK>


     gcloud compute networks peerings create peer-a-b \
         --network=<NETWORK_A> \
         --peer-project=<PROJECT_B> \
         --peer-network=<NETWORK_B>


     Important limitations:
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 473

12/15/26, 6:48 PM                                                Interview Preparation Plan




         No transitive routing.
         IP ranges must not conflict.
         Peering does not automatically provide connectivity to every third-party network
         connected to a peer.
     Senior-level answer: Peering is suitable for direct VPC connectivity. For centralized multi-
     network routing and hybrid connectivity, I would evaluate Network Connectivity Center or
     another hub-and-spoke architecture.
     271. What is Private Service Connect in GCP?
     Scenario: A service provider wants to expose an internal service to multiple consumer
     projects without exposing its entire VPC.
     Architecture




     Answer: Private Service Connect provides private connectivity to services published by
     service producers, including supported Google services and producer applications.
     Commands
     gcloud compute forwarding-rules list
     gcloud compute service-attachments list \
         --region=<REGION>




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 474

12/15/26, 6:48 PM                                                Interview Preparation Plan



     Senior-level answer: I would use Private Service Connect when service-level private
     connectivity and controlled service exposure are preferable to full VPC peering. It is
     especially useful in multi-project and service-provider architectures.
     272. Explain Cloud Router and Cloud VPN in GCP.
     Scenario: Your on-premises data center needs dynamic routing to a GCP VPC.
     Architecture




     Answer:
        Cloud VPN provides encrypted IPsec connectivity.
        Cloud Router exchanges routes dynamically using BGP.
        Cloud Interconnect provides dedicated or partner connectivity to Google Cloud.
     Commands
     gcloud compute routers list
     gcloud compute vpn-tunnels list
     gcloud compute routers get-status <ROUTER> \
         --region=<REGION>


     Senior-level answer: I would use HA VPN with redundant tunnels and Cloud Router for
     dynamic route exchange. For high-throughput, predictable enterprise connectivity, I would
     evaluate Cloud Interconnect with a resilient topology.
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 475

12/15/26, 6:48 PM                                                  Interview Preparation Plan




     273. What is the difference between Cloud Load Balancing and AWS ALB/NLB?
     Scenario: You are migrating an application from AWS to GCP and need equivalent load-
     balancing behavior.
     Comparison
     AWS                                 GCP equivalent concept
     ALB                                 Application Load Balancer
     NLB                                 Network Load Balancer
     Route 53                            Cloud DNS
     AWS Global                          Cloud Load Balancing / other global traffic services, depending on
     Accelerator                         requirement
     PrivateLink                         Private Service Connect
     Answer: GCP provides global and regional load-balancing options, including application-
     layer and network-layer services.
     Senior-level answer: I would map requirements, not product names: HTTP routing, TCP/UDP
     forwarding, TLS termination, global anycast, internal versus external exposure, health checks
     and failover behavior.
     274. How do you design a secure GKE private cluster?
     Scenario: A production GKE cluster must run without public node IPs and with restricted
     control-plane access.
     Architecture




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 476

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Design controls:
         Private nodes without external IP addresses.
         Restricted control-plane endpoint access.
         Workload Identity Federation for GKE.
         Network policies where supported and enabled.
         Shielded nodes where appropriate.
         Secret Manager integration.
         Cloud Logging and Monitoring.
         Authorized network access and IAM controls.
         Separate workload and platform identities.
     Commands
     gcloud container clusters describe <CLUSTER> \
         --location=<REGION> \
         --format="yaml(privateClusterConfig,masterAuthorizedNetworksConfig)"



     gcloud container clusters get-credentials <CLUSTER> \
         --region=<REGION>


     Senior-level answer: I would secure both the control plane and the data plane. A private
     cluster is not automatically secure: IAM, workload identity, network policies, admission
     controls and audit logging are still necessary.
     275. Design a multi-cloud network architecture connecting AWS and GCP
     securely.
     Scenario: Your company runs production workloads in EKS in AWS and GKE in GCP. Services
     must communicate privately with controlled routing and high availability.
     Architecture


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 477

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Design considerations:
       1. Allocate non-overlapping CIDR ranges.
       2. Establish redundant connectivity.
       3. Use dynamic routing where appropriate.
       4. Restrict routes to required networks.
       5. Enforce security groups and firewall rules.
       6. Use private DNS resolution where needed.
       7. Apply mTLS or application-layer encryption.
       8. Monitor latency, packet loss and tunnel health.
       9. Design for route convergence and failure recovery.
     10. Test regional and connectivity failures.
     Troubleshooting commands
     AWS:
     aws ec2 describe-transit-gateway-route-tables
     aws ec2 describe-vpn-connections
     aws ec2 describe-route-tables


     GCP:
     gcloud compute routers get-status <ROUTER> \
         --region=<REGION>




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 478

12/15/26, 6:48 PM                                                Interview Preparation Plan



     gcloud compute vpn-tunnels list
     gcloud compute routes list


     Principal-level answer: I would first decide whether the workloads genuinely require cross-
     cloud synchronous communication. If possible, I would reduce cross-cloud dependencies
     because they increase latency, failure modes and operational complexity.
     For necessary communication, I would use redundant private connectivity, explicit route
     segmentation, workload identity and service-level encryption. I would avoid broad network
     trust between cloud environments.

       Batch 5 complete — Questions 221–275
     Progress: 275 / 500+ questions.
     Batch 5 covered:
         Terraform internals, state, locking and drift.
         Modules, workspaces, imports and lifecycle.
         Terraform CI/CD, testing and Terragrunt.
         AWS VPC, NAT, Transit Gateway, PrivateLink and Direct Connect.
         GCP VPC, Cloud NAT, Private Service Connect and Cloud Router.
         EKS/GKE private networking and multi-cloud architecture.
     Next: Batch 6 — Linux internals, OS troubleshooting, performance engineering,
     CPU/memory management, systemd, processes, filesystems, networking tools and
     production incident scenarios.
     You said:
                                                                                              Batch 6

     ChatGPT said:
     Batch 6 of 10 — Linux Internals, OS Troubleshooting, Performance
     Engineering and Production SRE
       Questions 276–330
     This batch focuses on the Linux fundamentals expected from a Lead/Principal DevOps or
     SRE engineer. The emphasis is on diagnosing production failures, understanding kernel
     behavior, investigating CPU and memory issues, managing processes, filesystems,
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

