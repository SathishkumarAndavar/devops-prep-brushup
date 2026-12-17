# Cloud object storage and workload identity

[← Platform follow-up topic map](../13-node-selection-storage-cache.md)

These practice prompt numbers are retained from the former consolidated guide.

## 5. S3 and GCS object storage: choose classes, location, and recovery

### Location and class are separate choices

| Decision | Options | Choose based on |
|---|---|---|
| Location | Region, dual-region, multi-region; zonal Rapid Bucket in supported use cases | Latency, residency, availability, replication, compute locality, and price |
| Storage class | Standard, Nearline, Coldline, Archive; Rapid for supported zonal buckets | Expected read frequency, retrieval fees, minimum storage duration, and access latency |
| Class management | Fixed class or Autoclass | Predictability versus automatic transitions based on access pattern |

### AWS S3 storage-class quick comparison

| Class | Typical fit | Check before choosing |
|---|---|---|
| Standard | Frequently accessed objects | Storage and request cost at expected scale |
| Intelligent-Tiering | Unknown or changing access patterns | Monitoring/automation costs and eligible-object behavior |
| Standard-IA | Infrequently accessed data needing multi-AZ availability | Retrieval charges and minimum storage duration |
| One Zone-IA | Re-creatable infrequent data where single-AZ storage is acceptable | It is not a second copy or backup |
| Glacier Instant Retrieval | Archive data that still needs millisecond retrieval | Retrieval and minimum-duration charges |
| Glacier Flexible Retrieval | Archive data where minutes-to-hours retrieval is acceptable | Retrieval method, delay, and restore workflow |
| Glacier Deep Archive | Long-retention data with hours-scale retrieval | Restore lead time and minimum-duration charges |
| Express One Zone | Very frequent, latency-sensitive access in one AZ | Single-AZ availability scope and workload locality |

S3 class selection and bucket location are separate decisions. Use lifecycle policies to transition or expire objects only after checking retrieval behavior, minimum-duration rules, versioning, and backup requirements. A colder class is not automatically a backup.

### GCS storage-class quick comparison

| Class | Typical fit | Check before choosing |
|---|---|---|
| Standard | Frequent access or short-lived data | Location, replication, and operational cost |
| Nearline | Data read roughly monthly | Retrieval charges and minimum storage duration |
| Coldline | Data read only a few times per year | Higher retrieval cost and longer minimum duration |
| Archive | Long-retention data rarely accessed | Retrieval charges, minimum duration, and restore expectations |

Use Autoclass when access patterns are uncertain and its management behavior fits the workload. Exact class rules and prices vary over time; review the provider's current documentation and model the full lifecycle.

Location is a placement/residency decision, not just a latency setting. Dual/multi-region buckets replicate across regions and have different pricing and data placement properties. Colocate compute and data when latency and transfer cost matter. Choose bucket location at design time; relocation is a planned data operation, not a routine toggle.

### Protection and access controls

- **Uniform bucket-level access:** use IAM consistently at bucket/project scope; it disables object/bucket ACLs. Plan migration because ACL-only grants stop working, and the setting becomes non-disableable after it has been enabled continuously for 90 days.
- **Public access prevention:** block accidental public exposure where public objects are not required.
- **Soft delete:** recover recently deleted data during the configured retention period; it is not a substitute for an isolated backup or protection from every account compromise.
- **Object versioning:** retain noncurrent versions after overwrite/delete. Add lifecycle rules to remove old versions or storage can grow without bound.
- **Lifecycle management:** transition or delete objects based on age, state, or other supported conditions. Test rules against sample data before broad rollout.
- **Retention policy/holds:** prevent deletion or replacement for a required period. A locked retention policy has compliance implications; apply deliberately.
- **Encryption:** Google-managed encryption is default; use CMEK where key control or policy requires it. Ensure the application and recovery process can access the key.

### Give workloads bucket access without static keys

Use a distinct Kubernetes ServiceAccount for each workload and grant only the bucket permissions it needs. On GKE, Workload Identity Federation for GKE lets that Kubernetes identity access Google Cloud APIs through IAM. On EKS, use EKS Pod Identity or IAM Roles for Service Accounts (IRSA) to associate a Kubernetes ServiceAccount with a narrowly scoped IAM role. Both approaches avoid storing long-lived cloud key files in Kubernetes Secrets.

```mermaid
flowchart LR
    POD[Application Pod] --> KSA[Kubernetes ServiceAccount]
    KSA -->|federated, short-lived identity| IAM[Cloud IAM role / principal]
    IAM -->|least-privilege object permissions| BUCKET[(GCS bucket or S3 bucket)]
    IAM -. audit logs .-> LOG[Cloud audit trail]
```

The Pod identity is separate from the node identity. Avoid granting broad bucket access to the entire node pool, and check that the application cannot fall back to a more powerful node credential. Test both allowed and denied object operations, and verify the principal in cloud audit logs. On GKE, direct resource access is supported for most Google Cloud APIs; service account impersonation can be used where API limitations require it. On EKS, choose Pod Identity or IRSA based on cluster and account requirements.

## Interview questions

6. **How do you choose a GCS bucket configuration?** Start from location/residency, latency, read frequency, retrieval economics, retention/recovery, and IAM policy; then set class/autoclass and lifecycle.

10. **How should a Pod access GCS or S3?** Give it a dedicated Kubernetes ServiceAccount, federate that identity to a least-privilege cloud principal, and avoid long-lived key files or broad node roles. Verify access through cloud audit logs.

## Practice scenarios

<details>
<summary>A GCS bucket's access pattern is unknown and the data must be recoverable. What do you choose?</summary>

Evaluate Autoclass against an explicit class/lifecycle policy; choose the bucket location separately for residency and recovery needs. Add least-privilege IAM, public access prevention, and the required versioning/soft-delete/retention controls. Test restore—the storage class and encryption setting alone are not a recovery plan.

</details>

## Senior interview questions

3. **A workload needs a GCS bucket for regulated records. What choices do you make before creating it?**

   Define access frequency, retrieval latency, retention, residency, RPO, and recovery requirements. Choose location and storage class separately, then configure uniform access/IAM, encryption, public-access prevention, versioning/retention policy, lifecycle, and audit logging. Grant workload identity rather than static keys, test restore/deletion protection, and estimate total storage plus operation/retrieval costs.

## References

- Cloud Storage [locations](https://docs.cloud.google.com/storage/docs/locations), [storage classes](https://docs.cloud.google.com/storage/docs/storage-classes), [uniform bucket-level access](https://docs.cloud.google.com/storage/docs/uniform-bucket-level-access), [object versioning](https://docs.cloud.google.com/storage/docs/object-versioning), [soft delete](https://docs.cloud.google.com/storage/docs/soft-delete), and [lifecycle management](https://docs.cloud.google.com/storage/docs/lifecycle).
- Amazon S3 [storage classes](https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-class-intro.html) and [lifecycle management](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lifecycle-mgmt.html).
- Workload identity: [Workload Identity Federation for GKE](https://docs.cloud.google.com/kubernetes-engine/docs/concepts/workload-identity), [EKS Pod Identity](https://docs.aws.amazon.com/eks/latest/userguide/pod-id-association.html), and [IAM Roles for Service Accounts (IRSA)](https://docs.aws.amazon.com/eks/latest/userguide/iam-roles-for-service-accounts.html).
