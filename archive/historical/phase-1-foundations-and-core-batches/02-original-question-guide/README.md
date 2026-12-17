# Original Question Guide

**Source:** Interview Preparation Plan.pdf, pages 30-100. Original question numbering, answers, examples and ordering are retained. The supplied edition and its visual links are documented in the companion section below.

**Study companion:** Use the [answer frameworks](../../read.html?path=guides/02-answer-frameworks.md) to practice concise, evidence-based responses. For workload controllers, init containers, probes, and OOMKilled, use the detailed [Kubernetes workload lifecycle guide](../../read.html?path=guides/04-kubernetes.md&anchor=workload-controllers-init-containers-sidecars-probes-and-oomkilled).

## Visual companion

> These images come from the supplied 775-page PDF. Their physical page numbers are separate from the historical 922-page edition cited in the source note above. See the [complete visual index](../../read.html?path=resources/source-materials/visuals/README.md) and the [editable supplemental flows](../../read.html?path=resources/diagrams/README.md).

No directly matched diagram is embedded for this topic in the supplied PDF. Use the visual index to browse adjacent topics; do not treat a general architecture picture as topic-specific evidence.

### Supplemental quick glance: structure an interview answer

```mermaid
flowchart LR
    Q[Clarify the question] --> A[State assumptions]
    A --> D[Explain design or diagnosis]
    D --> F[Trace one failure]
    F --> T[Name trade-off and evidence]
```

Use this as a speaking aid, not as a replacement for the historical source text. For a fuller answer framework, see [answer frameworks](../../read.html?path=guides/02-answer-frameworks.md).


## Original PDF page 30

12/15/26, 6:48 PM                                                Interview Preparation Plan



          How you troubleshoot it.
          What trade-offs you considered.
     I've organised the questions into 15 sections, with scenario-based questions throughout.
     Complete topic index
     Section            Topics                                                                Questions
     1                  System design and distributed systems                                        15
     2                  Kubernetes architecture and internals                                        25
     3                  Pods, containers, Linux capabilities and security                            15
     4                  Kubernetes secrets and encryption                                            12
     5                  Kubernetes networking and kube-proxy                                         18
     6                  TLS, certificates and protocols                                              15
     7                  Ingress, Gateway API, WebSockets and load balancing                          12
     8                  Linux and network troubleshooting                                            18
     9                  AWS and GCP architecture/networking                                          [REDACTED PHONE]                 RBAC, OPA and security                                                       [REDACTED PHONE]                 Terraform and IaC                                                            [REDACTED PHONE]                 Python and automation                                                        [REDACTED PHONE]                 Database high availability                                                   [REDACTED PHONE]                 AI, ML and LLM infrastructure                                                [REDACTED PHONE]                 SRE, leadership and production scenarios                                     15
                        Total                                                                       219


     Section 1 – System Design and Distributed Systems
       Principal-level priority




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 31

12/15/26, 6:48 PM                                                Interview Preparation Plan



     1. What is a distributed system?
     A distributed system consists of multiple independent computers communicating over a
     network to provide a unified service.
     Examples:
          Kubernetes clusters.
          Microservices.
          Kafka.
          Cassandra.
          Distributed databases.
     Challenges include network failures, partial failures, consistency, latency, concurrency and
     fault tolerance.
     2. Explain CAP theorem.
     CAP stands for:
         Consistency: All clients see consistent data.
         Availability: Every request receives a response.
         Partition tolerance: System continues operating despite network partitions.
     During a network partition, a distributed system must trade off consistency and availability.
     Example: A banking transaction system may reject certain operations during a partition to
     protect consistency, while a social media feed may continue serving potentially stale data.
     3. What is eventual consistency?
     Data replicas may temporarily contain different values but converge to the same value after
     updates propagate.
     Example: A distributed shopping application may update product inventory across several
     regions asynchronously.
     4. What is strong consistency?
     A read reflects the latest successfully completed write according to the system's
     consistency guarantees.
     Useful for:
         Financial transactions.

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 32

12/15/26, 6:48 PM                                                Interview Preparation Plan



            Inventory reservation.
            Coupon redemption.
     5. What is horizontal vs vertical scaling?
         Vertical: Increase CPU/RAM of an existing machine.
         Horizontal: Add more machines or replicas.
     Horizontal scaling is generally preferred for distributed cloud-native workloads.
     6. What is sharding?
     Splitting a dataset across multiple database nodes.
     Example:
     User ID 1-1000                      → DB-1
     User ID 1001-2000                   → DB-2
     User ID 2001-3000                   → DB-3


     The partition/shard key must distribute data evenly and avoid hotspots.
     7. What is replication?
     Maintaining multiple copies of data across nodes for availability, durability and read
     scalability.
     Types:
         Synchronous replication.
         Asynchronous replication.
         Semi-synchronous replication.
     8. What is a load balancer?
     A load balancer distributes incoming traffic across multiple backend servers.
     Types:
          Layer 4: TCP/UDP connection-level balancing.
          Layer 7: HTTP/HTTPS application-level routing.
     9. What is a circuit breaker?
     A resilience pattern that prevents repeated requests to an unhealthy downstream service.
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 33

12/15/26, 6:48 PM                                                Interview Preparation Plan




     States:
         Closed: Requests flow normally.
         Open: Requests are rejected or fail fast.
         Half-open: A limited number of test requests are allowed.
     10. What is a bulkhead pattern?
     Isolates resources between components so one failing component does not exhaust
     resources needed by others.
     Example: Separate thread pools and connection pools for different downstream services.
     11. What is exponential backoff?
     Increasing retry intervals after failures.
     Example:
     Retry 1: 1 second
     Retry 2: 2 seconds
     Retry 3: 4 seconds
     Retry 4: 8 seconds


     Add jitter to avoid synchronised retry storms.
     12. What is idempotency?
     An operation is idempotent when repeating the same request does not produce additional
     unintended effects.
     Example: A payment API accepts an idempotency key so retrying the same transaction does
     not charge a customer twice.
     13. What is rate limiting?
     Restricts how many requests a client can make in a specified time period.
     Common algorithms:
         Token bucket.
         Leaky bucket.
         Fixed window.
         Sliding window.
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 34

12/15/26, 6:48 PM                                                Interview Preparation Plan




     14. How do you design a system for 10x traffic?
     Answer:
       1. CDN and caching.
       2. Horizontal application scaling.
       3. Load balancing.
       4. Queue-based asynchronous processing.
       5. Database read replicas and partitioning.
       6. Connection pooling.
       7. Rate limiting.
       8. Autoscaling.
       9. Backpressure.
     10. Capacity testing and observability.
     15. How do you prevent cascading failures?
     Use:
          Timeouts.
          Circuit breakers.
          Bounded retries.
          Bulkheads.
          Rate limiting.
          Load shedding.
          Graceful degradation.
          Dependency isolation.
     Principal-level follow-up: How do you identify the first bottleneck during a 10x traffic
     increase? Explain using saturation metrics, queue depth, connection pools, latency
     percentiles and distributed traces.

     Section 2 – Kubernetes Architecture and Internals
       Extremely high priority




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 35

12/15/26, 6:48 PM                                                Interview Preparation Plan



     Kubernetes architecture




     16. What is Kubernetes?
     Kubernetes is an open-source container orchestration platform that automates container
     deployment, scaling, networking and lifecycle management.
     17. Explain Kubernetes architecture.
     Kubernetes consists of two major parts.
     Control plane:
          API Server.
          etcd.
          Scheduler.
          Controller Manager.
          Cloud Controller Manager.
     Worker node:
          Kubelet.
          Container runtime.
          Kube-proxy or equivalent networking implementation.
          Pods.
     18. What is kube-apiserver?
     The API Server is the central communication point for Kubernetes.
     Responsibilities:
         Authentication.
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 36

12/15/26, 6:48 PM                                                Interview Preparation Plan



            Authorization.
            Admission control.
            API validation.
            Persisting state in etcd.
     19. What is etcd?
     etcd is a distributed, strongly consistent key-value database used to store Kubernetes
     cluster state.
     It stores:
           Deployments.
           Pods.
           Secrets.
           ConfigMaps.
           Nodes.
           RBAC resources.
     It uses the Raft consensus algorithm.
     20. What is the Raft algorithm?
     Raft is a consensus algorithm used to maintain consistent replicated state.
     A cluster elects a leader, which coordinates log replication.
     A majority quorum is required to commit entries.
     For example, a three-member etcd cluster can tolerate one member failure.
     21. What is kube-scheduler?
     The scheduler selects an appropriate node for an unscheduled Pod.
     It considers:
          CPU and memory requests.
          Node affinity.
          Taints and tolerations.
          Topology spread.
          Pod affinity/anti-affinity.
          Resource availability.
          Scheduling policies.
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 37

12/15/26, 6:48 PM                                                Interview Preparation Plan




     22. What is kube-controller-manager?
     It runs controllers that continuously reconcile actual cluster state with desired state.
     Examples:
          Deployment controller.
          ReplicaSet controller.
          Node controller.
          Job controller.
          Namespace controller.
     23. What is a reconciliation loop?
     A controller repeatedly:
       1. Observes current state.
       2. Compares it with desired state.
       3. Identifies differences.
       4. Takes corrective action.
       5. Repeats.
     Example: Desired replicas = 5, actual replicas = 3. The ReplicaSet controller creates two
     more Pods.
     24. What is kubelet?
     Kubelet runs on each worker node and ensures assigned Pods and containers are running
     according to their specifications.
     It communicates with the API Server and container runtime.
     25. What is a container runtime?
     Software responsible for running containers.
     Examples:
         containerd.
         CRI-O.
     Kubernetes communicates with the runtime through CRI (Container Runtime Interface).


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 38

12/15/26, 6:48 PM                                                Interview Preparation Plan



     26. What is CRI?
     Container Runtime Interface is the standard interface through which kubelet communicates
     with container runtimes.
     27. What is CNI?
     Container Network Interface is a standard for configuring container networking.
     Examples:
         Cilium.
         Calico.
         AWS VPC CNI.
         Flannel.
     CNI handles Pod networking, IP allocation and network configuration.
     28. What is CSI?
     Container Storage Interface standardises how storage systems integrate with Kubernetes.
     Examples:
         AWS EBS CSI.
         GCE PD CSI.
         EFS CSI.
     29. What happens internally when you create a Pod?




     This is one of the most important questions.
     Step-by-step:
       1. User executes kubectl apply .

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 39

12/15/26, 6:48 PM                                                Interview Preparation Plan



       2. kubectl sends an API request.
       3. API Server authenticates the request.
       4. RBAC authorization is evaluated.
       5. Admission controllers validate/mutate the object.
       6. API Server persists the Pod object in etcd.
       7. Scheduler watches for unscheduled Pods.
       8. Scheduler selects a suitable node.
       9. Binding information is persisted through API Server.
      10. Kubelet on the selected node detects the assigned Pod.
      11. Kubelet requests image pull and container creation through CRI.
      12. CNI configures Pod networking.
      13. Volumes are mounted through CSI or other volume mechanisms.
      14. Containers start.
      15. Probes determine application readiness and health.
     Important distinction: A standalone Pod is not created by a ReplicaSet controller. A
     Deployment creates a ReplicaSet, which creates Pods.
     30. What happens when you delete a Pod?
        1. API Server marks the object for deletion.
        2. Pod termination grace period starts.
        3. Termination hooks and SIGTERM are delivered.
        4. Application performs graceful shutdown.
        5. Containers are eventually killed if they do not exit.
        6. CNI and storage cleanup occur.
        7. The API object is removed.
     If controlled by a ReplicaSet, the controller creates a replacement Pod to maintain desired
     replicas.
     31. What is a Deployment?
     A Deployment manages stateless application rollouts through ReplicaSets.
     Features:
         Rolling updates.
         Rollbacks.
         Scaling.
         Declarative desired state.

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 40

12/15/26, 6:48 PM                                                  Interview Preparation Plan



     32. What is a ReplicaSet?
     Ensures that a specified number of matching Pods are running.
     33. Deployment vs StatefulSet?
     Deployment                                                  StatefulSet
     Stateless workloads                                         Stateful workloads
     Interchangeable Pods                                        Stable Pod identity
     Flexible Pod names                                          Ordered Pod names
     General scaling                                             Ordered scaling
     Usually shared storage patterns                             Stable persistent volume association

     34. What is a DaemonSet?
     Ensures that a Pod runs on each eligible node.
     Examples:
         Node monitoring agent.
         Fluent Bit.
         Security agent.
         CNI agent.
     35. What is a Job and CronJob?
         Job: Runs a workload until successful completion.
         CronJob: Schedules Jobs periodically.
     36. What is a Kubernetes Service?
     A Service provides a stable virtual IP/DNS name for accessing a set of Pods.
     Types:
         ClusterIP.
         NodePort.
         LoadBalancer.
         ExternalName.


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 41

12/15/26, 6:48 PM                                                 Interview Preparation Plan



     37. What is EndpointSlice?
     EndpointSlice represents backend endpoints associated with a Service.
     It scales better than managing one large Endpoints object for Services with many backends.
     38. What are readiness, liveness and startup probes?
     Probe                       Purpose
     Readiness                   Determines if Pod should receive traffic
     Liveness                    Determines whether container should be restarted
     Startup                     Allows slow-starting applications time to initialise

     39. What happens if a liveness probe fails?
     Kubelet restarts the affected container after the configured failure threshold is reached.
     40. What happens if a readiness probe fails?
     The Pod becomes unready and is removed from normal Service traffic.
     41. What are requests and limits?
         Requests: Resources used by the scheduler for placement and resource reservation.
         Limits: Maximum resource usage enforced by the runtime/kernel.
     CPU limits generally cause throttling. Memory limits can result in OOM kills.
     42. What are Kubernetes QoS classes?
         Guaranteed: CPU and memory requests equal limits for every container.
         Burstable: At least one resource request/limit is configured, but not all containers satisfy
         Guaranteed requirements.
         BestEffort: No CPU or memory requests/limits.
     43. What is HPA?
     Horizontal Pod Autoscaler increases or decreases replicas based on metrics such as CPU,
     memory or custom/external metrics.



https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 42

12/15/26, 6:48 PM                                                Interview Preparation Plan



     44. What is VPA?
     Vertical Pod Autoscaler recommends or adjusts CPU/memory resource requests for
     workloads.
     45. What is Karpenter?
     Karpenter is a Kubernetes node provisioning system that dynamically provisions and
     consolidates nodes based on unschedulable workloads and configured constraints.
     It can react to workload demand without requiring predefined node-group scaling alone.

     Section 3 – Pods, Containers, Linux Capabilities and Security
       Very important
     46. What is a Pod?
     A Pod is the smallest deployable unit in Kubernetes. It can contain one or more containers
     sharing:
         Network namespace.
         Pod IP.
         Local volumes.
         Lifecycle context.
     Containers in the same Pod communicate using localhost .
     47. What is a pause container?
     A sandbox container that holds the Pod's shared namespaces, especially its network
     namespace, allowing other containers in the Pod to share networking.
     48. What is the difference between containerPort, targetPort and nodePort?
     Field                         Meaning
     containerPort                 Port documented/configured on the container specification
     targetPort                    Backend port to which Service forwards traffic
     port                          Port exposed by the Service
     nodePort                      Port exposed on each eligible node


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 43

12/15/26, 6:48 PM                                                Interview Preparation Plan



     Example:
     apiVersion: v1
     kind: Service
     metadata:
         name: app-service
     spec:
         type: NodePort
         selector:
             app: myapp
         ports:
             - port: 80
                    targetPort: 8080
                    nodePort: 30080


     Traffic:
     NodeIP:30080
             |
     Service port 80
             |
     PodIP:8080


      containerPort              is not a firewall rule and does not itself publish the port.
     49. What are Linux namespaces?
     Namespaces isolate system resources between processes.
     Important namespaces:
         PID: Process IDs.
         NET: Network interfaces and routing.
         MNT: Mount points.
         UTS: Hostname.
         IPC: Inter-process communication.
         USER: User and group IDs.
         CGROUP: Cgroup hierarchy isolation.
     Containers use namespaces to provide isolation.


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 44

12/15/26, 6:48 PM                                                      Interview Preparation Plan



     50. What are Linux cgroups?
     Control groups limit and monitor resource consumption.
     Examples:
         CPU limits.
         Memory limits.
         I/O limits.
         Process counts.
     Kubernetes uses cgroups to enforce container resource constraints.
     51. What are Linux capabilities?
     Capabilities split traditional root privileges into individual permissions.
     Instead of giving a container full root privileges, you can grant only the capabilities it needs.
     Examples:
     Capability                                         Purpose
     NET_ADMIN                                          Configure network interfaces and routes
     NET_RAW                                            Use raw and packet sockets
     SYS_ADMIN                                          Broad system administration privileges
     NET_BIND_SERVICE                                   Bind to privileged ports
     CHOWN                                              Change file ownership
     DAC_OVERRIDE                                       Bypass normal file permission checks
     52. How do you configure Pod capabilities?
     Example:
     apiVersion: v1
     kind: Pod
     metadata:
         name: secure-app
     spec:
         containers:
             - name: app
                    image: nginx:stable


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 45

12/15/26, 6:48 PM                                                Interview Preparation Plan



                    securityContext:
                     runAsNonRoot: true
                     runAsUser: 10001
                     allowPrivilegeEscalation: false
                     capabilities:
                        drop:
                            - ALL
                        add:
                            - NET_BIND_SERVICE


     The example grants only the ability to bind privileged ports while dropping other capabilities.
     Ensure the image and application support running as non-root.
     53. What is privileged mode?
     Privileged containers receive extensive host-level privileges and access. They substantially
     weaken container isolation.
     Avoid privileged containers unless there is a strong operational requirement.
     54. What is seccomp?
     Secure Computing Mode restricts the system calls a process can make.
     Kubernetes supports seccomp profiles such as:
     securityContext:
         seccompProfile:
             type: RuntimeDefault



     55. What is AppArmor?
     AppArmor provides mandatory access control by restricting program capabilities and
     filesystem access using security profiles.
     56. What is Pod Security Admission?
     It enforces Pod Security Standards at the namespace level.
     Three policy levels:
          Privileged.
          Baseline.
          Restricted.
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 46

12/15/26, 6:48 PM                                                Interview Preparation Plan




     57. How do you run a container as non-root?
     securityContext:
         runAsNonRoot: true
         runAsUser: 10001
         runAsGroup: 10001
         readOnlyRootFilesystem: true
         allowPrivilegeEscalation: false


     Also ensure writable application directories use explicitly mounted volumes.
     58. What is hostNetwork?
     Allows a Pod to use the host's network namespace rather than receiving its own isolated Pod
     network namespace.
     Useful for certain node agents, but increases port conflicts and reduces isolation.
     59. What is hostPID?
     Allows a Pod to share the host PID namespace.
     It exposes host process information and should be restricted.
     60. How do you troubleshoot a container that is consuming excessive CPU?
     kubectl top pod -n production
     kubectl top pod --containers -n production
     kubectl describe pod <pod>
     kubectl logs <pod>
     kubectl exec -it <pod> -- top


     Investigate:
         CPU limits and throttling.
         Application loops.
         Thread contention.
         Traffic increase.
         Garbage collection.
         Sidecar resource consumption.

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 47

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Section 4 – Kubernetes Secrets and Encryption
       Very high priority
     61. What is a Kubernetes Secret?
     A Secret stores sensitive configuration such as:
         Passwords.
         API tokens.
         TLS certificates.
         Database credentials.
     Example:
     apiVersion: v1
     kind: Secret
     metadata:
         name: db-secret
     type: Opaque
     stringData:
         username: admin
         password: example-password



     62. Are Kubernetes Secrets encrypted by default?
     No. Kubernetes Secret values are base64-encoded, not encrypted.
     By default, etcd persistence of Secrets may be unencrypted unless encryption at rest is
     configured.
     63. How do you encrypt Kubernetes Secrets at rest?
     Configure API Server encryption at rest using an encryption provider configuration.
     Example:
     apiVersion: apiserver.config.k8s.io/v1
     kind: EncryptionConfiguration
     resources:
         - resources:
                    - secrets
             providers:
                    - aescbc:



https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 48

12/15/26, 6:48 PM                                                Interview Preparation Plan



                        keys:
                            - name: key1
                                secret: BASE64_ENCODED_KEY
                    - identity: {}


     The API Server encrypts new Secret writes before storing them in etcd.
     Important:
         Configure encryption on every API Server.
         Restrict access to encryption keys.
         Re-encrypt existing Secrets.
         Rotate keys safely.
         Keep backups and test recovery.
     64. What is envelope encryption?
     Envelope encryption uses two levels of keys:
      1. Data Encryption Key (DEK) encrypts the actual secret.
      2. Key Encryption Key (KEK) encrypts the DEK.
     The KEK is typically protected by a KMS.




     Advantages:
         Key rotation.
         Centralised key management.
         Reduced exposure of master keys.
         Separation of encryption and key management.
     65. How does AWS KMS integrate with Kubernetes Secrets?
     In Amazon EKS, envelope encryption can use AWS KMS.
     A simplified flow:
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 49

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Kubernetes Secret
                    |
     API Server
                    |
     Generate / use encryption key
                    |
     AWS KMS protects key
                    |
     Encrypted data persisted in etcd


     EKS supports KMS-based encryption for Kubernetes API data, with exact coverage
     depending on the EKS platform version and configuration. Verify the cluster's current
     encryption settings rather than assuming all resources are encrypted.
     66. How does GCP KMS integrate with Kubernetes?
     For self-managed Kubernetes on GCP, API Server encryption providers can integrate with
     Cloud KMS through a supported provider/KMS plugin.
     For GKE, use the documented Secret encryption at rest capabilities for the cluster mode and
     version. GKE also supports Cloud KMS-backed application and storage encryption patterns.
     67. What is the difference between encryption at rest and in transit?
         At rest: Protects data stored in disks, databases and object storage.
         In transit: Protects data moving across networks using TLS or another secure protocol.
     Production systems generally need both.
     68. What is External Secrets Operator?
     It synchronises secrets from external secret stores into Kubernetes Secrets.
     Supported systems can include:
          AWS Secrets Manager.
          AWS Systems Manager Parameter Store.
          Google Secret Manager.
          HashiCorp Vault.
          Azure Key Vault.


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 50

12/15/26, 6:48 PM                                                Interview Preparation Plan



     69. What is the difference between External Secrets Operator and Secrets Store CSI
     Driver?
     External Secrets Operator typically creates Kubernetes Secret objects.
     Secrets Store CSI Driver mounts secrets from external stores into Pods as files, with optional
     Kubernetes Secret synchronisation depending on configuration.
     70. How do you prevent Secrets from being exposed in Git?
     Use:
         External Secrets Operator.
         Secret Manager.
         Vault.
         SOPS with KMS.
         Sealed Secrets.
     Never commit plaintext credentials.
     71. What is SOPS?
     Mozilla SOPS is a tool for encrypting structured configuration files such as YAML, JSON and
     environment files.
     It can integrate with AWS KMS, GCP KMS, Azure Key Vault and age.
     72. How do you rotate Kubernetes Secrets without downtime?
       1. Rotate credentials in the external secret store.
       2. Ensure the application can accept the new credential.
       3. Update the Kubernetes Secret or mounted value.
       4. Trigger application reload or controlled rollout.
       5. Validate new authentication.
       6. Revoke the old credential.
     Important: Updating a Secret does not automatically update environment variables in
     already-running containers. A Pod restart is generally required for environment-variable
     consumers.

     Section 5 – Kubernetes Networking and kube-proxy
       Extremely high priority
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 51

12/15/26, 6:48 PM                                                Interview Preparation Plan




     73. What is kube-proxy?
     kube-proxy is a Kubernetes node-level network component that implements Service virtual
     IP forwarding to backend endpoints.
     It watches Service and EndpointSlice information and programs network rules.
     74. How does kube-proxy work?
     Traditional implementations include:
     iptables mode:
         Creates iptables rules.
         Matches traffic destined for Service IP and port.
         Selects a backend endpoint.
         Applies NAT as required.
         Forwards traffic to the selected Pod.
     IPVS mode:
         Uses Linux IP Virtual Server.
         Maintains virtual services and real-server destinations.
         Provides kernel-level load balancing.
     Newer Linux systems can also use nftables mode.
     75. Explain kube-proxy traffic flow.
     Example:
     Client Pod
           |


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 52

12/15/26, 6:48 PM                                                Interview Preparation Plan



     Service ClusterIP:80
           |
     Node networking rules
           |
     Backend selection
           |
     Pod IP:8080


     The Service IP is generally virtual; traffic is intercepted and redirected by the networking
     implementation.
     76. What happens if kube-proxy goes down?
     Existing programmed networking rules generally continue functioning, but updates to
     Services and endpoints may stop being applied.
     New Services or endpoint changes may not propagate correctly.
     77. Is kube-proxy mandatory?
     No. Kubernetes networking implementations can replace its Service proxy functionality.
     For example, Cilium can implement Service load balancing using eBPF.
     78. What is eBPF?
     Extended Berkeley Packet Filter allows programs to execute safely in the Linux kernel for
     networking, observability and security use cases.
     Cilium uses eBPF for:
          Network policy enforcement.
          Service load balancing.
          Traffic visibility.
          Connection tracking.
     79. What is the difference between CNI and kube-proxy?
     CNI                                                                   kube-proxy
     Pod networking                                                        Service virtual IP handling
     Pod IP assignment                                                     Service endpoint forwarding
     Network interface configuration                                       Traffic routing/load balancing

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 53

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Network policies in supported plugins                                 Service proxy rules
     Some modern networking implementations combine these responsibilities.
     80. How does Pod-to-Pod communication work?
     In a typical Kubernetes network model, Pods receive IP addresses and can communicate
     directly across nodes without requiring NAT between Pods.
     The CNI plugin implements the underlying connectivity.
     81. How does Pod-to-Service communication work?
     The Pod sends traffic to the Service ClusterIP.
     The networking dataplane selects a healthy endpoint and forwards the request.
     82. How does CoreDNS work?
     CoreDNS provides DNS resolution within Kubernetes.
     Example:
     my-service.production.svc.cluster.local


     It resolves the service name to the Service IP.
     83. What happens when a Pod cannot resolve DNS?
     Check:
     kubectl get pods -n kube-system
     kubectl get svc -n kube-system
     kubectl logs -n kube-system deploy/coredns
     kubectl exec -it <pod> -- cat /etc/resolv.conf
     kubectl exec -it <pod> -- nslookup kubernetes.default


     Investigate:
         CoreDNS health.
         DNS configuration.
         NetworkPolicy.
         Upstream DNS.
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 54

12/15/26, 6:48 PM                                                Interview Preparation Plan



            CNI connectivity.
            Node-level packet drops.
     84. What is a NetworkPolicy?
     A NetworkPolicy controls ingress and egress traffic for selected Pods.
     Example:
     apiVersion: networking.k8s.io/v1
     kind: NetworkPolicy
     metadata:
         name: allow-frontend
     spec:
         podSelector:
             matchLabels:
                    app: backend
         policyTypes:
             - Ingress
         ingress:
             - from:
                     - podSelector:
                            matchLabels:
                                app: frontend
                    ports:
                     - protocol: TCP                        port: 8080


     Important: NetworkPolicy enforcement requires a supporting network plugin.
     85. What is MTU?
     Maximum Transmission Unit is the largest packet payload that can be transmitted over a
     network link without fragmentation at that layer.
     Overlay networking and encapsulation can reduce effective MTU.
     MTU mismatch can cause connectivity issues, especially for large packets.
     86. What is SNAT?
     Source Network Address Translation changes the source IP address of a packet.
     Used for outbound traffic and network address translation.
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 55

12/15/26, 6:48 PM                                                Interview Preparation Plan




     87. What is DNAT?
     Destination Network Address Translation changes the destination IP address.
     Often used for traffic forwarding to backend services.
     88. How do you troubleshoot intermittent packet loss between Pods?
     Check:
      1. Pod and node health.
      2. NetworkPolicy.
      3. CNI logs.
      4. Interface drops.
      5. MTU.
      6. Conntrack exhaustion.
      7. CPU saturation.
      8. TCP retransmissions.
      9. Firewall/security group rules.
     10. Packet captures using tcpdump.

     Section 6 – TLS, Certificates and Networking Protocols
       Extremely high priority




     89. What is TLS?
     Transport Layer Security is a cryptographic protocol that provides:
         Confidentiality.
         Integrity.
         Authentication.
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 56

12/15/26, 6:48 PM                                                Interview Preparation Plan



     It protects communication between clients and servers.
     90. Explain TLS 1.3 handshake.
     A simplified full handshake:
       1. Client sends ClientHello with supported cipher suites, key shares and extensions.
       2. Server sends ServerHello and its selected key share.
       3. Both sides derive handshake traffic secrets.
       4. Server sends encrypted handshake messages, including its certificate and
          CertificateVerify.
       5. Server sends Finished.
       6. Client verifies the server's messages and sends Finished.
       7. Both sides exchange encrypted application data.
     TLS 1.3 typically completes the full handshake in one round trip after connection
     establishment.
     91. What is a ClientHello?
     The initial TLS handshake message sent by the client.
     It can contain:
          Supported TLS versions.
          Cipher suites.
          Key shares.
          SNI.
          ALPN.
          Supported extensions.
     92. What is a ServerHello?
     The server's response selecting the TLS parameters and key share for the handshake.
     93. What is SNI?
     Server Name Indication is a TLS extension that allows a client to specify the hostname it
     wants to reach during the handshake.
     It helps servers select the correct certificate when hosting multiple domains.


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 57

12/15/26, 6:48 PM                                                Interview Preparation Plan



     94. What is ALPN?
     Application-Layer Protocol Negotiation selects the application protocol during the TLS
     handshake.
     Examples:
         HTTP/1.1.
         h2 (HTTP/2).
         h3 is negotiated through QUIC/TLS mechanisms rather than the ordinary TCP TLS
         handshake.
     95. What is a certificate chain?
     A trust chain typically consists of:
     Root CA
           |
     Intermediate CA
           |
     Server certificate


     The client validates the chain against trusted roots and verifies the certificate's hostname
     and validity.
     96. What is mutual TLS?
     In normal TLS, the server authenticates itself to the client.
     In mTLS, both client and server authenticate each other using certificates.
     Common use cases:
          Service-to-service communication.
          Istio.
          Zero-trust systems.
          Internal APIs.
     97. What is a cipher suite?
     A collection of cryptographic algorithms used to protect a TLS connection.
     In TLS 1.3, cipher suites specify the symmetric encryption and hash algorithms. Key
     exchange and signature algorithms are negotiated separately.

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 58

12/15/26, 6:48 PM                                                Interview Preparation Plan



     98. What is a CSR?
     Certificate Signing Request.
     It contains a public key and identity information submitted to a Certificate Authority for
     certificate issuance.
     99. What is certificate rotation?
     Replacing an existing certificate with a new certificate before expiration or when
     compromised.
     Automate renewal, distribution and application reloads.
     100. How do you troubleshoot TLS failures?
     openssl s_client \
         -connect example.com:443 \
         -servername example.com \
         -showcerts


     Check:
        Certificate expiry.
        SAN hostname.
        Certificate chain.
        Trust store.
        SNI.
        TLS version.
        Cipher compatibility.
        System clock.
        mTLS client certificate.
        ALPN negotiation.
     101. Explain TCP three-way handshake.
     Client                            Server
         | ---- SYN -----> |
         | <--- SYN-ACK -- |
         | ---- ACK -----> |




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 59

12/15/26, 6:48 PM                                                   Interview Preparation Plan



     This establishes a TCP connection.
     102. TCP vs UDP?
     TCP                                                         UDP
     Connection-oriented                                         Connectionless
     Reliable byte stream                                        Best-effort datagrams
     Ordered delivery                                            No inherent ordering
     Retransmissions                                             No built-in retransmission
     Flow/congestion control                                     No built-in TCP-style control
     Examples:
        TCP: HTTPS, SSH, MySQL.
        UDP: DNS queries commonly, QUIC, some streaming and real-time applications.
     103. Explain HTTP/1.1 vs HTTP/2 vs HTTP/3.
         HTTP/1.1: Text-based request/response protocol, generally one request at a time per
         connection unless pipelining is used.
         HTTP/2: Binary framing, multiplexed streams, header compression.
         HTTP/3: Runs over QUIC, which uses UDP and provides stream multiplexing and
         integrated TLS [REDACTED PHONE]. What is DNS?
     Domain Name System maps domain names to IP addresses and other resource records.
     Common record types:
         A: IPv4.
         AAAA: IPv6.
         CNAME: Alias.
         MX: Mail exchange.
         TXT: Text records.
         NS: Name server.
         SRV: Service discovery.


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 60

12/15/26, 6:48 PM                                                Interview Preparation Plan



     105. What is WebSocket?
     WebSocket is a protocol providing full-duplex communication over a single persistent
     connection.
     Common use cases:
         Live notifications.
         Chat applications.
         Real-time dashboards.
         Trading applications.
     106. How does a WebSocket handshake work?
     For a traditional HTTP/1.1 WebSocket connection:
     GET /ws HTTP/1.1
     Host: example.com
     Upgrade: websocket
     Connection: Upgrade
     Sec-WebSocket-Key: ...
     Sec-WebSocket-Version: 13


     Server responds:
     HTTP/1.1 101 Switching Protocols
     Upgrade: websocket
     Connection: Upgrade
     Sec-WebSocket-Accept: ...


     After the upgrade, the connection supports bidirectional WebSocket frames.
     For HTTP/2, WebSockets use extended CONNECT as defined by RFC 8441, rather than the
     HTTP/1.1 101 upgrade flow.
     107. Why do WebSockets fail behind a load balancer?
     Possible reasons:
         Upgrade headers not forwarded.
         Idle timeout.
         Connection timeout.
         Missing backend support.
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 61

12/15/26, 6:48 PM                                                     Interview Preparation Plan



        TLS termination issues.
        Proxy buffering or connection handling.
        Incorrect health checks.
     Configure appropriate idle timeouts, connection draining and upgrade support.
     108. What is QUIC?
     QUIC is a transport protocol built over UDP.
     It provides:
          Integrated TLS 1.3.
          Multiplexed streams.
          Connection migration.
          Reduced connection establishment latency.
          Improved handling of packet loss across independent streams.

     Section 7 – Ingress, Gateway API, WebSockets and Load Balancing
     109. What is Kubernetes Ingress?
     Ingress is a Kubernetes API resource defining HTTP/HTTPS routing rules to Services.
     It requires an Ingress Controller to implement those rules.
     Examples:
          NGINX Ingress Controller.
          HAProxy Ingress.
          Traefik.
     110. What is the difference between Ingress and Gateway API?
     Ingress                                                     Gateway API
     Older, established API                                      Newer, extensible API
     Primarily HTTP/HTTPS                                        HTTP, TCP, TLS and other routing models
     Limited traffic policy expression                           Richer routing and policy model
     Mostly simple host/path routing                             Role-oriented infrastructure model
     Ingress Controller required                                 Gateway implementation required
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 62

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Gateway API separates infrastructure ownership and application routing.
     111. Explain Gateway API components.
          GatewayClass: Defines a gateway implementation.
          Gateway: Configures a gateway instance.
          HTTPRoute: Defines HTTP routing.
          GRPCRoute: Defines gRPC routing.
          TCPRoute: Defines TCP routing.
          TLSRoute: Defines TLS routing.
     Availability of route kinds depends on the implementation.
     112. What is the difference between API Gateway and Ingress?
     An Ingress primarily handles north-south HTTP/HTTPS routing into Kubernetes.
     An API Gateway can provide:
          Authentication.
          Authorization.
          Rate limiting.
          API keys.
          Request transformation.
          API analytics.
          Versioning.
          Quotas.
     They can overlap, but their responsibilities are not identical.
     113. What is an AWS Application Load Balancer?
     ALB is a Layer 7 load balancer supporting HTTP/HTTPS routing, host-based routing, path-
     based routing and WebSocket support.
     114. What is an AWS Network Load Balancer?
     NLB is a Layer 4 load balancer supporting TCP, UDP and TLS use cases, with high-
     performance connection handling.



https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 63

12/15/26, 6:48 PM                                                      Interview Preparation Plan



     115. ALB vs NLB?
     ALB                                                         NLB
     Layer 7                                                     Layer 4
     HTTP/HTTPS                                                  TCP/UDP/TLS
     Path routing                                                Connection-level routing
     HTTP-aware rules                                            Transport-level forwarding
     WebSocket support                                           TCP connection support
     116. What is sticky session?
     A mechanism that attempts to route a client consistently to the same backend.
     Useful for legacy stateful applications, but stateless services with externalised session
     storage are generally more scalable.
     117. How do you handle WebSockets in Kubernetes?
       1. Use a WebSocket-capable ingress/gateway.
       2. Preserve connection upgrade semantics.
       3. Configure appropriate timeouts.
       4. Ensure readiness and graceful shutdown.
       5. Support connection draining.
       6. Monitor active connections.
       7. Avoid routing assumptions that require one backend to remain available forever.
     118. What is north-south vs east-west traffic?
         North-south: Traffic entering or leaving a cluster.
         East-west: Communication between services inside a cluster or internal infrastructure.

     Section 8 – Linux and Network Troubleshooting Commands
       Practical interview priority
     This section is worth practising directly in a Linux VM or your Mac terminal.


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 64

12/15/26, 6:48 PM                                                Interview Preparation Plan



     119. How do you check listening ports?
     ss -tulnp


     Options:
          -t : TCP.
          -u : UDP.
          -l : Listening.
          -n : Numeric output.
          -p : Process information.


     120. How do you check which process uses port 8080?
     sudo lsof -i :8080


     Or:
     sudo ss -lntp | grep ':8080'



     121. How do you test TCP connectivity?
     nc -vz example.com [REDACTED PHONE]. How do you troubleshoot DNS?
     dig example.com
     dig example.com A
     dig example.com MX
     nslookup example.com
     host example.com



     123. How do you trace the network route?
     traceroute example.com




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 65

12/15/26, 6:48 PM                                                Interview Preparation Plan



     Linux alternative:
     tracepath example.com



     124. How do you capture packets?
     sudo tcpdump -i any host 10.0.0.10


     Capture a specific port:
     sudo tcpdump -i any port 443


     Capture DNS traffic:
     sudo tcpdump -i any port [REDACTED PHONE]. How do you inspect network interfaces?
     ip addr
     ip link
     ip route
     ip neigh



     126. How do you check established TCP connections?
     ss -ant


     Count connections:
     ss -ant | wc -l



     127. How do you check packet drops and interface errors?
     ip -s link




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 66

12/15/26, 6:48 PM                                                Interview Preparation Plan



     Also:
     ethtool -S eth0


     Where supported.
     128. How do you troubleshoot high CPU?
     top
     htop
     ps aux --sort=-%cpu | head
     mpstat -P ALL 1
     pidstat -u [REDACTED PHONE]. How do you troubleshoot high memory?
     free -h
     vmstat 1
     ps aux --sort=-%mem | head
     cat /proc/meminfo



     130. How do you identify disk issues?
     df -h
     du -sh /*
     iostat -xz 1
     lsblk



     131. How do you troubleshoot connection exhaustion?
     ss -s
     ss -ant state time-wait
     ss -ant state established
     cat /proc/sys/net/netfilter/nf_conntrack_count
     cat /proc/sys/net/netfilter/nf_conntrack_max


     Investigate:
         Connection leaks.
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 67

12/15/26, 6:48 PM                                                Interview Preparation Plan



            TIME_WAIT accumulation.
            Application connection pools.
            NAT/conntrack limits.
            File descriptor exhaustion.
     132. How do you check file descriptor limits?
     ulimit -n
     cat /proc/<PID>/limits



     133. How do you check kernel logs?
     dmesg -T | tail -100
     journalctl -k
     journalctl -u kubelet



     134. How do you check systemd services?
     systemctl status kubelet
     systemctl restart kubelet
     journalctl -u kubelet -f



     135. How do you debug a Kubernetes node?
     kubectl describe node <node>
     kubectl get events -A --sort-by=.lastTimestamp
     kubectl top nodes
     kubectl get pods -A -o wide



     136. How do you troubleshoot a Pod network issue?
     kubectl exec -it <pod> -- sh


     ip addr
     ip route
     cat /etc/resolv.conf
     nslookup kubernetes.default
     nc -vz service-name 8080


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 68

12/15/26, 6:48 PM                                                Interview Preparation Plan




     For minimal images without debugging utilities, use an ephemeral debug container:
     kubectl debug -it <pod> \
         --image=nicolaka/netshoot \
         --target=<container>



     137. How do you debug a packet reaching a node but not the Pod?
     Investigate:
         Host firewall.
         Security groups.
         Network ACLs.
         iptables/nftables.
         CNI configuration.
         Routing.
         NetworkPolicy.
         Conntrack.
         Pod namespace packet capture.
     138. What is the difference between connection refused and connection timed out?
         Connection refused: A reachable endpoint actively rejects the connection, commonly
         because nothing is listening on the destination port.
         Connection timed out: No successful response arrives before the timeout, potentially
         due to dropped packets, firewall rules, routing issues or an overloaded destination.

     Section 9 – AWS and GCP Architecture and Networking
       Cloud architecture priority
     139. What is an AWS VPC?
     A logically isolated virtual network in AWS.
     It contains:
          Subnets.
          Route tables.
          Internet gateways.
          NAT gateways.
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 69

12/15/26, 6:48 PM                                                   Interview Preparation Plan



            Security groups.
            Network ACLs.
     140. Public vs private subnet?
     Public subnet: Has a route to an Internet Gateway. Resources still require public addressing
     and appropriate security rules to be internet reachable.
     Private subnet: Does not have a direct route to an Internet Gateway. It may use NAT
     Gateway for outbound IPv4 internet access.
     141. What is an Internet Gateway?
     A VPC component enabling internet connectivity for appropriately routed and publicly
     addressed resources.
     142. What is NAT Gateway?
     A managed AWS service enabling private subnet resources to initiate outbound internet
     connections without directly accepting unsolicited inbound internet connections.
     143. Security Group vs NACL?
     Security Group                                              NACL
     Stateful                                                    Stateless
     Associated with ENIs/resources                              Associated with subnets
     Allow rules                                                 Allow and deny rules
     Return traffic automatically allowed                        Return traffic must be explicitly permitted
     144. What is VPC Peering?
     Private network connectivity between two VPCs using AWS networking.
     It is not transitive.
     145. What is Transit Gateway?
     A central network hub connecting multiple VPCs and on-premises networks.
     Useful for large multi-account and hybrid architectures.

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 70

12/15/26, 6:48 PM                                                Interview Preparation Plan



     146. What is AWS PrivateLink?
     Private connectivity to supported services through interface VPC endpoints, without
     requiring public internet exposure.
     147. How does EKS networking work?
     In the standard Amazon VPC CNI architecture:
       1. Worker nodes receive VPC IP addresses.
       2. CNI assigns Pod IPs from available VPC subnet address space.
       3. Pods communicate using VPC networking.
       4. Security groups and network policies can control traffic depending on configuration.
       5. Service routing is implemented by kube-proxy or an alternative dataplane.
     148. What is the difference between EKS and ECS?
     EKS                                                           ECS
     Managed Kubernetes                                            AWS-native container orchestrator
     Kubernetes API and ecosystem                                  AWS ECS APIs and ecosystem
     More platform flexibility                                     Simpler AWS integration
     Supports Helm, operators and CRDs                             Task and service model
     Greater operational complexity                                Often simpler operational model
     Why choose EKS?
         Existing Kubernetes expertise.
         Multi-cloud/hybrid portability requirements.
         Kubernetes ecosystem.
         Advanced scheduling and platform extensions.
         Existing Helm and GitOps standards.
     Why choose ECS?
         AWS-centric workloads.
         Simpler orchestration requirements.
         Less Kubernetes operational overhead.
         Strong integration with AWS services.
     Don't say EKS is always better. Choose based on business requirements and operational
     maturity.
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 71

12/15/26, 6:48 PM                                                Interview Preparation Plan




     149. What is GCP VPC?
     Google Cloud VPC is a global virtual network with regional subnets.
     Unlike AWS, a single GCP VPC network spans multiple regions.
     150. What is Shared VPC?
     A networking architecture where a host project owns the VPC and service projects use its
     shared subnets.
     Useful for centralised network governance across teams and environments.
     151. What is Cloud NAT?
     Cloud NAT enables resources without external IP addresses to initiate outbound connections
     to the internet.
     It does not accept unsolicited inbound connections.
     152. What is VPC Peering in GCP?
     Private connectivity between VPC networks.
     It is non-transitive and does not automatically share all network routes across multiple peers.
     153. What is Private Service Connect?
     Private connectivity to Google services or supported producer services using internal IP
     addresses and endpoints.
     154. GCP Load Balancer types?
     Important types include:
         External Application Load Balancer.
         Internal Application Load Balancer.
         External passthrough Network Load Balancer.
         Internal passthrough Network Load Balancer.
         Proxy Network Load Balancer.
     Choose based on application-layer routing, internal/external access and protocol
     requirements.

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 72

12/15/26, 6:48 PM                                                Interview Preparation Plan



     155. What is Workload Identity in GKE?
     Allows Kubernetes workloads to authenticate as Google Cloud IAM identities without
     embedding long-lived service account keys.
     156. What is the difference between AWS IAM Role and GCP Service Account?
     Both represent identities for workloads or users.
     AWS IAM roles provide temporary credentials through AWS STS.
     GCP service accounts provide identities that can be granted IAM roles and used by
     workloads through supported identity mechanisms.
     157. How would you design a secure multi-cloud network?
     Discuss:
       1. Network segmentation.
       2. CIDR planning and overlap avoidance.
       3. Private connectivity.
       4. Centralised DNS.
       5. Identity federation.
       6. Encryption in transit.
       7. Firewall policies.
       8. Centralised logging.
       9. Routing and failover.
     10. Least privilege.
     158. How would you connect on-premises infrastructure to AWS and GCP?
     AWS:
          Site-to-Site VPN.
          Direct Connect.
          Transit Gateway.
     GCP:
          Cloud VPN.
          Cloud Interconnect.
          Cloud Router with BGP.
     For enterprise multi-cloud, use redundant connections, BGP routing, route filtering and
     tested failover.
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 73

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Section 10 – Kubernetes RBAC, OPA and Security
       Principal-level security
     159. What is Kubernetes RBAC?
     Role-Based Access Control manages who can perform which actions on Kubernetes
     resources.
     Four major resources:
         Role.
         ClusterRole.
         RoleBinding.
         ClusterRoleBinding.
     160. Role vs ClusterRole?
         Role: Grants permissions within one namespace.
         ClusterRole: Can grant cluster-wide permissions or permissions reusable through
         namespace-scoped bindings.
     161. RoleBinding vs ClusterRoleBinding?
         RoleBinding: Grants permissions within a namespace.
         ClusterRoleBinding: Grants ClusterRole permissions across the cluster.
     162. Write a Kubernetes RBAC example.
     apiVersion: rbac.authorization.k8s.io/v1
     kind: Role
     metadata:
         namespace: production
         name: pod-reader
     rules:
         - apiGroups: [""]
             resources: ["pods"]
             verbs: ["get", "list", "watch"]
     ---
     apiVersion: rbac.authorization.k8s.io/v1
     kind: RoleBinding
     metadata:
         name: developer-pod-reader


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 74

12/15/26, 6:48 PM                                                Interview Preparation Plan



         namespace: production
     subjects:
         - kind: User
             name: [REDACTED EMAIL]
             apiGroup: rbac.authorization.k8s.io
     roleRef:
         kind: Role
         name: pod-reader
         apiGroup: rbac.authorization.k8s.io



     163. How do you debug RBAC?
     kubectl auth can-i get pods \
         --namespace production \
         --as [REDACTED EMAIL]


     kubectl describe rolebinding -n production
     kubectl get role,rolebinding -n production



     164. What is OPA?
     Open Policy Agent is a general-purpose policy engine that evaluates policy decisions.
     It uses the Rego policy language.
     165. What is Gatekeeper?
     Gatekeeper integrates OPA with Kubernetes admission control to enforce policies.
     Examples:
         Require resource limits.
         Prevent privileged containers.
         Require image registries.
         Enforce labels.
         Restrict hostPath mounts.
     166. What is Kyverno?
     Kyverno is a Kubernetes-native policy engine using YAML-based policies.
     It supports validation, mutation, generation and image verification capabilities.

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 75

12/15/26, 6:48 PM                                                       Interview Preparation Plan



     167. OPA Gatekeeper vs Kyverno?
     OPA Gatekeeper                                              Kyverno
     Uses Rego                                                   Uses Kubernetes-oriented YAML policies
     General-purpose policy engine                               Kubernetes-focused policy engine
     Constraint Templates                                        Policy resources
     Flexible policy language                                    Often easier for Kubernetes administrators

     168. What is admission control?
     Admission control occurs after authentication and authorization but before the API request is
     persisted.
     It includes:
           Mutating admission.
           Validating admission.
     169. What is Pod Security Standards?
     A Kubernetes security framework defining Privileged, Baseline and Restricted security levels.
     170. How would you secure a multi-tenant Kubernetes cluster?
     Use:
         Namespace isolation.
         RBAC.
         NetworkPolicy.
         ResourceQuota.
         LimitRange.
         Pod Security Admission.
         Secrets encryption.
         Admission policies.
         Runtime security.
         Audit logging.




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 76

12/15/26, 6:48 PM                                                Interview Preparation Plan



     Section 11 – Terraform and Infrastructure as Code
     171. What is Terraform?
     Terraform is an Infrastructure as Code tool used to provision and manage infrastructure
     declaratively.
     172. Explain Terraform workflow.
     terraform init
                    |
     terraform validate
                    |
     terraform plan
                    |
     terraform apply
                    |
     Infrastructure created



     173. What is Terraform state?
     State maps Terraform configuration to real infrastructure resources.
     It tracks resource IDs, dependencies and attributes.
     174. Why use remote state?
     Remote state allows teams to collaborate and centralise state management.
     Examples:
          AWS S3 with locking using a supported mechanism.
          Terraform Cloud.
          GCS.
     For AWS S3, use the supported S3 native locking configuration in current Terraform versions
     or the appropriate supported locking mechanism for your version.
     175. What is state locking?
     Prevents multiple Terraform operations from concurrently modifying the same state.
     176. What are Terraform modules?
     Reusable collections of Terraform resources and configuration.
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 77

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Example:
     terraform/
         modules/
             eks/
             vpc/
             rds/
         environments/
             dev/
             staging/
             production/



     177. What is depends_on?
     Explicitly defines dependency ordering between resources or modules when Terraform
     cannot infer the dependency.
     178. What is for_each vs count?
          count : Creates indexed resource instances.
          for_each : Creates instances identified by map keys or set elements.

      for_each is often preferable when resource identity should remain stable if other entries
     change.
     179. What is a Terraform data source?
     Reads existing infrastructure information without necessarily creating or managing that
     resource.
     180. How do you handle Terraform drift?
       1. Run plan.
       2. Identify actual changes.
       3. Check whether the change is intentional.
       4. Update configuration or reconcile infrastructure.
       5. Apply approved changes.
     181. How do you manage secrets in Terraform?
         Avoid hardcoding secrets.
         Use sensitive variables where appropriate.
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 78

12/15/26, 6:48 PM                                                Interview Preparation Plan



         Use a secret manager.
         Protect state.
         Restrict state access.
         Avoid exposing secrets in outputs and logs.
     Important: sensitive = true hides output in many CLI/UI contexts but does not
     automatically encrypt or remove the secret from Terraform state.
     182. How do you create infrastructure across multiple environments?
     Use reusable modules and separate environment configurations/state.
     Example:
     environments/
         dev/
         staging/
         production/
     modules/
         networking/
         eks/
         database/



     183. How do you prevent accidental destruction?
     Use:
         Code reviews.
         CI plan approval.
          prevent_destroy .
         State protection.
         IAM restrictions.
         Production change controls.

     Section 12 – Python, Shell and Automation
       Hands-on coding priority
     184. How do you automate Kubernetes CPU monitoring?
     You can use:
         Metrics Server.
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 79

12/15/26, 6:48 PM                                                Interview Preparation Plan



             kubectl top           .
         Prometheus.
         Kubernetes Metrics API.
         Python client for Kubernetes.
     For a quick operational tool, kubectl top is convenient.
     185. Write a Python script to monitor node and Pod CPU.
     This is an interview-ready implementation.
     It:
         Checks node CPU.
         Checks Pod CPU.
         Detects threshold violations.
         Prints warnings.
         Runs continuously.

     import subprocess
     import time


     NODE_CPU_THRESHOLD = 80
     POD_CPU_THRESHOLD = 80
     INTERVAL = 60


     def run_command(command):
             try:
                    result = subprocess.run(
                            command,
                            capture_output=True,
                            text=True,
                            check=True,
                            timeout=20
                    )
                    return result.stdout
             except subprocess.CalledProcessError as e:
                    print(f"Command failed: {e.stderr}")
             except subprocess.TimeoutExpired:
                    print("Command timed out")
             return ""


     def parse_cpu(value):


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 80

12/15/26, 6:48 PM                                                Interview Preparation Plan



             value = value.strip()


             if value.endswith("m"):
                    return float(value[:-1]) / 1000


             return float(value)


     def get_nodes():
             output = run_command(["kubectl", "top", "nodes"])
             lines = output.strip().splitlines()


             if len(lines) < 2:
                    return []


             nodes = []


             for line in lines[1:]:
                    parts = line.split()


                    if len(parts) >= 3:
                            nodes.append({
                                   "name": parts[0],
                                   "cpu": parse_cpu(parts[1]),
                                   "cpu_percent": float(parts[2].replace("%", ""))
                            })


             return nodes


     def get_pods(namespace="production"):
             output = run_command([
                    "kubectl", "top", "pods",
                    "-n", namespace, "--containers"
             ])


             lines = output.strip().splitlines()


             if len(lines) < 2:
                    return []


             pods = []


             for line in lines[1:]:
                    parts = line.split()


                    if len(parts) >= 4:


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 81

12/15/26, 6:48 PM                                                Interview Preparation Plan



                            pods.append({
                                   "pod": parts[0],
                                   "container": parts[1],
                                   "cpu": parts[2],
                                   "memory": parts[3]
                            })


             return pods


     def monitor():
             while True:
                    print("\n--- NODE CPU MONITOR ---")


                    for node in get_nodes():
                            print(node)


                            if node["cpu_percent"] >= NODE_CPU_THRESHOLD:
                                   print(
                                           f"WARNING: Node {node['name']} "
                                           f"CPU is {node['cpu_percent']}%"
                                   )


                    print("\n--- POD CPU MONITOR ---")


                    for pod in get_pods():
                            print(pod)


                            # Add per-container CPU thresholds here
                            # using resource requests or limits.


                    time.sleep(INTERVAL)


     if __name__ == "__main__":
             monitor()


     Principal-level improvement: The example is a simple operational monitor. kubectl top
     nodes provides usage percentages relative to node capacity, while Pod CPU values alone do
     not provide a utilisation percentage. For accurate Pod alerting, retrieve resource requests
     and compare CPU usage with requests, or use Prometheus queries.
     In production, I would use Prometheus, Alertmanager and a Grafana dashboard instead of
     continuously spawning kubectl processes.

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 82

12/15/26, 6:48 PM                                                Interview Preparation Plan



     186. How do you monitor Pod CPU using Prometheus?
     Example PromQL:
     sum by (namespace, pod) (
          rate(container_cpu_usage_seconds_total{
              container!="",
              image!=""
          }[5m])
     )


     This returns CPU cores consumed per Pod.
     Compare with CPU requests:
     100 *
     sum by (namespace, pod) (
          rate(container_cpu_usage_seconds_total{
              container!="",
              image!=""
          }[5m])
     )
     /
     sum by (namespace, pod) (
          kube_pod_container_resource_requests{
              resource="cpu",
              unit="core"
          }
     )


     This provides approximate CPU usage as a percentage of requested CPU, assuming
     matching scrape coverage and correctly aggregated series.
     187. How do you monitor node CPU?
     100 *
     (1 - avg by (instance) (
          rate(node_cpu_seconds_total{mode="idle"}[5m])
     ))


     This calculates node CPU utilisation percentage.

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 83

12/15/26, 6:48 PM                                                Interview Preparation Plan



     188. How do you automate unhealthy Pod detection?
     Use:
         Kubernetes API watches.
         Prometheus alerts.
         Kubernetes events.
         Health checks.
         Restart count monitoring.
     Example:
     kubectl get pods -A \
         --field-selector=status.phase!=Running


     Remember that Completed Pods are normal for Jobs, so production monitoring must
     distinguish expected states.
     189. How do you build a self-healing automation?
     Architecture:
     Prometheus Alert
                    |
     Alertmanager
                    |
     Automation Service
                    |
     Validate incident
                    |
     Check runbook / policy
                    |
     Approved remediation
                    |
     Execute action
                    |
     Verify recovery
                    |
     Audit log


     Do not blindly restart Pods whenever CPU is high. First determine whether high CPU is
     expected, whether scaling is appropriate and whether the workload is healthy.

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 84

12/15/26, 6:48 PM                                                Interview Preparation Plan



     190. How do you handle Python subprocess errors?
     Use:
          try/except .
          subprocess.run .
          check=True .
         Timeouts.
         Captured stdout/stderr.
         Return-code validation.
         Structured logging.
     191. How do you implement retries in Python?
     import time
     import random


     def retry(func, attempts=4):
             for attempt in range(attempts):
                    try:
                            return func()
                    except Exception:
                            if attempt == attempts - 1:
                                   raise


                            delay = 2 ** attempt + random.uniform(0, 1)
                            time.sleep(delay)


     Production code should catch specific transient exceptions rather than every exception.
     192. How do you automate a Kubernetes node health check?
     Check:
         Node Ready condition.
         CPU/memory pressure.
         Disk pressure.
         Filesystem availability.
         Kubelet health.
         Container runtime.
         Network connectivity.
         Pod eviction events.

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 85

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Section 13 – Database High Availability and Performance
       Important for Rakuten
     193. What is database high availability?
     Database HA ensures continued database service despite infrastructure or component
     failures.
     Techniques:
          Replication.
          Failover.
          Clustering.
          Multi-AZ deployment.
          Backups.
          Connection pooling.
          Monitoring.
     194. What is synchronous replication?
     The primary waits for acknowledgement from a replica or quorum according to the
     database's commit rules.
     It can improve durability guarantees but may increase write latency.
     195. What is asynchronous replication?
     The primary acknowledges writes without waiting for replicas to apply them.
     It reduces write latency but can result in data loss during failover if recent writes have not
     replicated.
     196. What is MySQL replication?
     MySQL replication copies database changes from a source to replicas through binary logs
     and replication processes.
     It can support read scaling and failover architectures.
     197. What is MySQL Group Replication?
     A MySQL technology providing group-based replication and consensus-oriented
     coordination, supporting single-primary and multi-primary modes.
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 86

12/15/26, 6:48 PM                                                Interview Preparation Plan




     198. What is Redis Sentinel?
     Redis Sentinel monitors Redis instances and supports automatic failover in a primary/replica
     setup.
     It does not shard the dataset.
     199. What is Redis Cluster?
     Redis Cluster partitions data across multiple primary nodes and supports replica-based
     failover.
     It provides horizontal scaling and distributed availability.
     200. What is Cassandra?
     Apache Cassandra is a distributed wide-column NoSQL database designed for high
     availability and horizontal scalability.
     201. How does Cassandra replication work?
     Cassandra distributes partitions across nodes based on its partitioner and replication
     strategy.
     Replication factor determines how many replicas hold each partition.
     202. What is a Cassandra consistency level?
     It determines how many replica acknowledgements are required for reads or writes.
     Examples:
          ONE.
          QUORUM.
          ALL.
          LOCAL_QUORUM.
          EACH_QUORUM.
     203. How do you prevent database connection exhaustion?
     Use:
         Connection pooling.
         Bounded application concurrency.
         Appropriate pool sizing.
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 87

12/15/26, 6:48 PM                                                Interview Preparation Plan



            Connection timeouts.
            Query optimisation.
            Admission control.
            Database capacity monitoring.
     204. How do you handle database failover?
      1. Detect primary failure.
      2. Elect or promote a suitable replica.
      3. Update connection routing.
      4. Reconnect applications.
      5. Validate data consistency.
      6. Monitor replication.
      7. Rebuild redundancy.
     205. What is a database connection pool?
     A pool maintains reusable connections so applications do not establish a new database
     connection for every request.
     Examples: HikariCP for Java and SQLAlchemy pooling for Python.
     206. What is a database index?
     An index improves query lookup efficiency by maintaining a searchable structure.
     However, indexes consume storage and can slow writes because they must also be updated.
     207. What is a database deadlock?
     A deadlock occurs when transactions wait on resources held by each other in a cycle.
     Resolve through transaction rollback and redesigning lock acquisition order, transaction
     scope or query patterns.

     Section 14 – AI, ML, LLM and AIOps
       Explicit interview requirement
     208. What is Artificial Intelligence?
     AI is the broader field of building systems that perform tasks requiring capabilities such as
     reasoning, perception, prediction and language understanding.
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 88

12/15/26, 6:48 PM                                                Interview Preparation Plan




     209. What is Machine Learning?
     Machine Learning is a subset of AI in which models learn patterns from data to make
     predictions or decisions.
     210. Supervised vs unsupervised learning?
         Supervised: Trains using labelled data.
         Unsupervised: Finds patterns in unlabelled data.
     211. What is Deep Learning?
     A subset of machine learning using multi-layer neural networks.
     212. What is an LLM?
     Large Language Model: A model trained on large text datasets to understand and generate
     language.
     Examples include GPT, Gemini and Llama.
     213. What is a Transformer?
     A neural network architecture that uses attention mechanisms to model relationships
     between tokens.
     Major components include:
         Attention.
         Feed-forward networks.
         Positional information.
         Normalisation.
         Token embeddings.
     214. What is attention?
     Attention allows a model to weigh the relevance of different tokens when processing a
     sequence.
     215. What is an embedding?
     A numerical vector representing semantic or other learned properties of data.
     Used in:

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 89

12/15/26, 6:48 PM                                                Interview Preparation Plan



            Semantic search.
            Recommendation systems.
            Retrieval.
            Clustering.
     216. What is a vector database?
     A database optimised for storing and searching vectors using similarity measures.
     Examples:
         Pinecone.
         Milvus.
         Weaviate.
         pgvector.
         FAISS (a similarity-search library, not a full database).
     217. What is RAG?
     Retrieval-Augmented Generation combines external retrieval with LLM generation.
     User Query
             |
     Embedding Model
             |
     Vector Search
             |
     Retrieve Relevant Documents
             |
     LLM Context
             |
     Generated Answer



     218. What is fine-tuning?
     Fine-tuning adapts a pretrained model using additional task-specific training data.
     It differs from RAG: RAG provides external context at inference time, while fine-tuning
     modifies model parameters.



https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 90

12/15/26, 6:48 PM                                                Interview Preparation Plan



     219. What is quantization?
     Reducing numerical precision of model weights or activations to reduce memory
     requirements and potentially improve inference speed.
     For example, moving from FP16 to INT8 or INT4 representations.
     220. What is GPU scheduling in Kubernetes?
     GPU scheduling allocates GPU resources to Pods using device plugins or supported vendor
     integrations.
     Example:
     resources:
         limits:
             nvidia.com/gpu: 1


     The NVIDIA device plugin advertises GPU resources to Kubernetes.
     221. What is vLLM?
     vLLM is an LLM inference and serving framework designed for high-throughput generation.
     It uses techniques such as PagedAttention and continuous batching to improve GPU memory
     utilisation and throughput.
     222. What is KV cache?
     The Key-Value cache stores intermediate attention information from previous tokens to avoid
     recomputing it during autoregressive generation.
     It can become a significant GPU memory constraint.
     223. What metrics do you monitor in an LLM platform?
         Time to First Token (TTFT).
         Time Per Output Token (TPOT).
         Tokens per second.
         Request latency.
         Queue depth.
         GPU utilisation.
         GPU memory.

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 91

12/15/26, 6:48 PM                                                Interview Preparation Plan



            Token usage.
            Model loading time.
            Error rate.
     224. How would you build an AI-powered SRE platform?
     Architecture:
     Kubernetes
           |
     Prometheus / OpenTelemetry
           |
     Logs + Metrics + Traces
           |
     Data Pipeline
           |
     Incident Correlation
           |
     LLM + RAG
           |
     Root Cause Suggestions
           |
     Runbook Recommendations
           |
     Approval / Policy Engine
           |
     Controlled Remediation


     A safe implementation must use restricted identities, policy enforcement, human approval for
     high-impact changes, audit trails and rollback mechanisms.

     Section 15 – SRE, Production Incidents and Principal Engineer Scenarios
       Critical for Lead / Principal interview
     These are not definition questions. These test whether you can take ownership of production
     systems.
     225. A production Kubernetes cluster suddenly becomes unavailable. What do you do?
     Answer:

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 92

12/15/26, 6:48 PM                                                Interview Preparation Plan



       1. Declare an incident and identify severity.
       2. Check control plane and API Server availability.
       3. Check node health.
       4. Check networking and DNS.
       5. Check recent deployments and infrastructure changes.
       6. Identify customer impact.
       7. Mitigate through rollback, traffic shifting or failover.
       8. Restore service.
       9. Perform root cause analysis.
      10. Create preventive actions.
     226. All Pods in a node suddenly become NotReady. What could be the reason?
     Potential reasons:
         Kubelet failure.
         Container runtime failure.
         Node network failure.
         Disk pressure.
         Memory pressure.
         Node unreachable.
         CNI failure.
         Certificate issues.
     Commands:
     kubectl describe node <node>
     kubectl get events -A --sort-by=.lastTimestamp


     journalctl -u kubelet
     journalctl -u containerd


     df -h
     free -h
     dmesg -T



     227. Your cluster has 1,000 nodes. How would you operate it efficiently?
     Discuss:
         Cluster topology and workload isolation.
         Capacity planning.
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 93

12/15/26, 6:48 PM                                                Interview Preparation Plan



          Cluster upgrades.
          Centralised observability.
          GitOps.
          Policy enforcement.
          Standardised node pools.
          Automated remediation.
          Resource governance.
          Upgrade and disaster recovery strategy.
     Avoid assuming that one cluster should always contain all 1,000 nodes. Evaluate cluster
     limits, failure domains and operational boundaries.
     228. Your application deployment causes an outage. How do you prevent it?
     Use:
         Canary deployments.
         Blue-green deployments.
         Rolling updates.
         Automated health checks.
         Deployment verification.
         Progressive traffic shifting.
         Automated rollback.
         Deployment guardrails.
     229. How do you design a zero-downtime Kubernetes deployment?
     Example:
     spec:
         replicas: 3
         strategy:
             type: RollingUpdate
             rollingUpdate:
                    maxSurge: 1
                    maxUnavailable: 0


     Additionally:
         Configure readiness probes.
         Configure graceful termination.
         Use PodDisruptionBudgets.
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 94

12/15/26, 6:48 PM                                                   Interview Preparation Plan



            Ensure sufficient capacity.
            Support backward-compatible application and database changes.
            Drain connections properly.
     230. How do you upgrade Kubernetes without downtime?
      1. Review API deprecations.
      2. Check add-on compatibility.
      3. Upgrade control plane.
      4. Upgrade node pools gradually.
      5. Drain nodes safely.
      6. Verify workload availability.
      7. Monitor errors and latency.
      8. Upgrade CNI, CSI and other components according to compatibility requirements.
     231. How do you troubleshoot high latency in microservices?
     Use distributed tracing to identify the slowest service.
     Then investigate:
         Database query latency.
         Connection pool saturation.
         Network retransmissions.
         CPU throttling.
         GC pauses.
         Queue backlog.
         Downstream service latency.
     232. How do you design a disaster recovery strategy?
     Define:
         RTO: Maximum acceptable recovery time.
         RPO: Maximum acceptable data loss.
     Example:
     Component                                    Strategy
     Kubernetes                                   Secondary region
     Database                                     Replication and backups

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 95

12/15/26, 6:48 PM                                                     Interview Preparation Plan




     Object storage                               Cross-region replication
     DNS                                          Failover routing
     Secrets                                      Secure cross-region recovery
     GitOps                                       Reproducible deployments
     Monitoring                                   Independent failure-domain visibility
     Test DR through actual failover exercises, not just documentation.
     233. How do you reduce MTTR?
        Better alerts.
        Centralised logs.
        Distributed traces.
        Standardised runbooks.
        Automated diagnostics.
        Automated rollback.
        Incident ownership.
        Historical incident correlation.
        Repeated failure elimination.
     234. How do you reduce infrastructure cost without impacting availability?
     Discuss:
         CPU/memory rightsizing.
         Autoscaling.
         Bin packing.
         Spot instances for suitable workloads.
         Reserved capacity or committed-use discounts.
         Storage lifecycle policies.
         Network transfer optimisation.
         Idle resource elimination.
         Cost per transaction monitoring.
     235. How do you manage error budgets?
     Set SLOs and calculate allowed unreliability.
     When error budget consumption increases:

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 96

12/15/26, 6:48 PM                                                Interview Preparation Plan



            Identify the cause.
            Review risky deployments.
            Prioritise reliability improvements.
            Adjust release policies based on risk.
            Communicate business impact.
     236. How do you handle a disagreement with an application development team?
     Use evidence rather than authority.
      1. Understand their business requirements.
      2. Present reliability and security risks.
      3. Explain technical trade-offs.
      4. Propose alternatives.
      5. Agree on measurable acceptance criteria.
      6. Document the decision.
     237. How do you mentor junior engineers?
         Pair programming.
         Design reviews.
         Troubleshooting sessions.
         Runbook development.
         Technical presentations.
         Gradually increasing ownership.
         Regular feedback.
     238. How do you establish an SRE culture?
     Build shared ownership between development and operations.
     Establish:
          SLOs.
          Error budgets.
          Blameless postmortems.
          Automation.
          Production readiness reviews.
          Observability standards.
          Toil reduction.
          Reliability-focused engineering roadmaps.

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 97

12/15/26, 6:48 PM                                                  Interview Preparation Plan



     239. How do you decide whether to build an internal platform or purchase a managed
     service?
     Evaluate:
         Business differentiation.
         Operational overhead.
         Security and compliance.
         Availability guarantees.
         Total cost of ownership.
         Integration requirements.
         Vendor lock-in.
         Team capability.
         Long-term support.
     A Principal Engineer should not introduce technology merely because it is popular.


     16. The 15 most important commands to memorise
     These are worth practising until you can explain their output without hesitation.
     Purpose                                Command
     Cluster information                     kubectl cluster-info

     Nodes                                   kubectl get nodes -o wide

     Pod details                             kubectl describe pod POD

     Events                                  kubectl get events -A --sort-by=.lastTimestamp

     Pod CPU/memory                          kubectl top pods -A

     Node CPU/memory                         kubectl top nodes

     Container logs                          kubectl logs POD -c CONTAINER

     Previous logs                           kubectl logs POD --previous

     Service endpoints                       kubectl get endpointslices -A

     RBAC test                               kubectl auth can-i --list

     Network connectivity                    nc -vz HOST PORT



https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 98

12/15/26, 6:48 PM                                                Interview Preparation Plan




     DNS                                     dig DOMAIN

     Packet capture                          tcpdump -i any port 443

     Listening ports                         ss -tulnp

     TLS debugging                           openssl s_client -connect HOST:443 -servername HOST



     17. Five architecture diagrams you should be able to draw
     During the interview, don't just explain verbally. Draw these architectures on a whiteboard.
     1. Production Kubernetes architecture




     2. Multi-region cloud networking




     3. Secrets management architecture




     4. Highly available database architecture

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 99

12/15/26, 6:48 PM                                                Interview Preparation Plan




     5. AI-powered SRE architecture




     18. Common interview traps – make sure you know these
     Interviewer asks                                            Correct understanding
     Are Kubernetes Secrets encrypted?                           Not necessarily; base64 is not encryption.
     Does containerPort expose a port?                           No, it documents the container port.
     Is kube-proxy responsible for Pod networking?               Primarily Service virtual IP forwarding. CNI handles
                                                                 Pod networking.
     Does a failed readiness probe restart a                     No. Liveness failure can restart it.
     container?
     Is HPA responsible for adding nodes?                        No, node provisioning is handled separately.
     Does NetworkPolicy work without CNI support?                No.
     Is Gateway API the same as API Gateway?                     No, they have overlapping but distinct purposes.
     Does TLS encrypt the entire application data at             No, it protects data in transit.
     rest?
     Is EKS always better than ECS?                              No, choose according to requirements.
     Does Terraform sensitive hide state secrets?                No, sensitive mainly controls display.
     Is Redis Cluster the same as Sentinel?                      No, Cluster shards data; Sentinel manages failover.


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 100

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Does a WebSocket connection repeatedly         No, it maintains a persistent bidirectional
     establish HTTP requests?                       connection.
     Does Kubernetes automatically encrypt Secrets? Don't assume so; verify configuration and
                                                    managed-service guarantees.
     Does CPU limit reserve CPU?                    No, requests guide scheduling; limits enforce
                                                    maximum usage.
     Is AI remediation safe without human approval? Not for unrestricted production actions.

     19. How I would spend your remaining preparation time
     Since your interview is tomorrow, use this final order:
        Final revision priorities
          1 First 90 minutes – Kubernetes
            Architecture, Pod lifecycle, kube-proxy, CNI, capabilities, Secrets, RBAC and OPA.
          2 Next 60 minutes – Networking
            TCP, TLS handshake, DNS, HTTP, WebSockets, Gateway vs Ingress and
            troubleshooting commands.
          3 Next 60 minutes – System design and cloud
            Multi-region, AWS vs GCP, EKS vs ECS, VPC, database HA and scaling.
          4 Next 45 minutes – Automation and SRE
            Python monitoring script, PromQL, incident response, SLO and Terraform.
          5 Next 30 minutes – AI
            LLM, RAG, embeddings, GPU scheduling, vLLM and AIOps.
          6 Final 15 minutes – Leadership
            Introduction, production incident story, architecture decision and mentoring
            examples.
     20. Let's simulate your actual Rakuten interview
     My recommendation is to practise in interviewer mode rather than simply reading all 239
     questions.
     I would conduct this as a Principal Engineer technical interview:
         Round 1: Kubernetes internals.
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

