# AWS: core interview question

## Q307. When should an application use an IAM role instead of an IAM user access key?

**Answer**

Use an IAM role and temporary credentials for workloads and federated human access. Roles reduce long-lived secrets and can be scoped to a workload, session, and resource. Grant only required actions and resources, use a supported identity provider or workload identity mechanism, and audit role assumptions. Avoid embedding access keys in source, images, CI variables, or local configuration.

**Reference:** [AWS IAM best practices](https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html).

## Q359. How do you reduce latency and process bursts safely with AWS Lambda?

**Answer**

Measure initialization and handler time separately. Reduce unnecessary initialization and dependencies; use provisioned concurrency when predictable low startup latency justifies its cost, while reserved concurrency controls capacity and throttling rather than pre-initializing environments. Set memory and timeout from measurements, configure event-source batch/retry behavior, make handlers idempotent, and monitor concurrency, throttles, errors, and duration.

**Reference:** [AWS Lambda concurrency](https://docs.aws.amazon.com/lambda/latest/dg/lambda-concurrency.html) and [provisioned concurrency](https://docs.aws.amazon.com/lambda/latest/dg/provisioned-concurrency.html).

## Q366. What do AWS VPC Flow Logs show, and what can they not tell you?

**Answer**

VPC Flow Logs capture metadata about IP traffic observed for a VPC, subnet, or network interface, including source/destination addresses and ports, protocol, packet/byte counts, time window, and an `ACCEPT`, `REJECT`, or `SKIPDATA` outcome where available. Use them to investigate network policy and routing patterns, but remember they are not packet captures: they do not contain payloads or prove that an application accepted or correctly processed a request. Delivery is not a real-time guarantee, and fields/status vary by flow-log format and service.

**Reference:** [AWS VPC Flow Logs](https://docs.aws.amazon.com/vpc/latest/userguide/flow-logs.html).

## Q367. How do you choose an Amazon S3 storage class?

**Answer**

Choose from access frequency, retrieval latency, availability/resilience, location, and retention economics. S3 Standard is for frequent access; Intelligent-Tiering can move eligible data between access tiers when patterns are uncertain; Standard-IA and One Zone-IA target infrequent access with different resilience; Glacier Instant Retrieval, Flexible Retrieval, and Deep Archive trade retrieval time and cost for colder data. S3 Express One Zone serves latency-sensitive workloads in a single Availability Zone. Check minimum storage duration, retrieval fees, transition rules, and recovery requirements before moving data.

**Reference:** [Amazon S3 storage classes](https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-class-intro.html).

## Q373. What is an EC2 network interface, and how is it different from an interface VPC endpoint?

**Answer**

An Elastic Network Interface (ENI) is a virtual network card attached to an EC2 instance in one Availability Zone; it carries subnet addresses, security groups, and other network attributes. An interface VPC endpoint is a PrivateLink connection to a supported service that creates endpoint network interfaces in selected subnets. It is not a general-purpose route or an instance NIC. By contrast, gateway endpoints for S3 and DynamoDB use route-table entries rather than endpoint ENIs. Check endpoint DNS, security groups, endpoint policy, service policy, and routes.

**Reference:** [Elastic network interfaces](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/using-eni.html) and [VPC endpoints](https://docs.aws.amazon.com/vpc/latest/privatelink/vpc-endpoints.html).

## Q387. When would you use an AWS IAM inline policy instead of a managed policy?

**Answer**

An inline policy has a strict one-to-one relationship with one IAM user, group, or role and is deleted with that identity. Use it when the permissions are intentionally unique to that identity and should not be reused independently. Customer-managed policies are standalone, reusable, centrally versionable policies; AWS-managed policies are maintained by AWS and may change. Prefer managed policies for shared patterns and governance, review permissions for least privilege, and account for policy size and IAM quotas.

**Reference:** [AWS managed and inline policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_managed-vs-inline.html).

## Q388. What does an AWS Organizations Service Control Policy (SCP) do?

**Answer**

An SCP sets the maximum permissions available to IAM users and roles in member accounts and can create organization-wide guardrails, such as denying use of unapproved Regions. It does not grant permissions: an identity or resource-based policy must still allow the action, and applicable organization guardrails must not deny it. SCPs do not affect principals in the management account. Test policy inheritance and effective permissions in a non-production account before broad attachment.

**Reference:** [AWS Service Control Policies](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_scps.html).
