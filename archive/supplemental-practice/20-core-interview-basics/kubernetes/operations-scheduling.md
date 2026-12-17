# Kubernetes operations and scheduling: core interview question

## Q317. Why can a Pod remain Pending even when the cluster has free CPU?

**Answer**

The scheduler must satisfy all constraints, not just total CPU: per-node requests, memory, taints/tolerations, affinity, topology, storage, quotas, and extended resources can prevent placement. Inspect Pod events and scheduler messages, then compare requests and constraints with node capacity and allocatable resources. Fix the real constraint rather than removing safeguards blindly.

**Reference:** [Kubernetes resource management](https://kubernetes.io/docs/concepts/configuration/manage-resources-containers/) and [assigning Pods to nodes](https://kubernetes.io/docs/concepts/scheduling-eviction/assign-pod-node/).

## Q346. How does KEDA scale a Kubernetes workload from an event source?

**Answer**

KEDA supplies event-source scalers and external metrics to drive Kubernetes autoscaling. A `ScaledObject` targets a long-running workload such as a Deployment; a `ScaledJob` creates jobs for event work. Triggers can use queue depth or other supported signals, and some configurations can scale replicas to zero. Set minimum/maximum bounds, authentication, polling and cooldown behavior, and understand activation latency and downstream capacity; KEDA does not make a slow or non-idempotent consumer safe.

**Reference:** [KEDA concepts](https://keda.sh/docs/latest/concepts/).

## Q347. What does KubeGreen do, and what should be protected before scheduling workloads to sleep?

**Answer**

KubeGreen is a Kubernetes operator for scheduling eligible workloads down during unused periods and restoring them later, reducing idle compute use. Apply it to opted-in non-production workloads, not indiscriminately to production. Check stateful workloads, persistent data, scheduled jobs, autoscalers or GitOps controllers that may fight the desired replica count, and confirm restoration and readiness before users need the environment.

**Reference:** [KubeGreen project](https://github.com/kube-green/kube-green).

## Q348. What does the Kubernetes descheduler do, and how is it different from the scheduler?

**Answer**

The scheduler places new Pods on nodes. The descheduler evaluates existing placements against configured strategies and may evict selected Pods so the scheduler can place replacements more suitably; it does not directly move a Pod or add cluster capacity. Review the eviction policy, PodDisruptionBudgets, workload availability, resource requests, and strategy thresholds before enabling it, then monitor evictions and rescheduling outcomes.

**Reference:** [Kubernetes SIG Scheduling descheduler](https://github.com/kubernetes-sigs/descheduler).

## Q391. What happens to a PersistentVolume when its PersistentVolumeClaim is deleted?

**Answer**

The PV's `persistentVolumeReclaimPolicy` determines what happens after its claim is released. `Retain` leaves the PV and backing storage for an administrator to recover or clean up; the PV is not automatically ready for a new claim. `Delete` asks the provisioner to delete the PV and, for supported dynamic volumes, the underlying storage asset. `Recycle` is deprecated and should not be used.

The reclaim policy is a PV property; a `StorageClass` sets the policy used for dynamically provisioned PVs. Check the actual PV and StorageClass before deleting a PVC, and never treat `Retain` as a backup—data can still be lost through separate storage or administrative actions.

**Reference:** [Kubernetes PersistentVolumes: reclaiming](https://kubernetes.io/docs/concepts/storage/persistent-volumes/#reclaiming) and [StorageClasses](https://kubernetes.io/docs/concepts/storage/storage-classes/).
