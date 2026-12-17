# Rakuten Interview Plan

**Source:** Interview Preparation Plan.pdf, pages 1-29. Original question numbering, answers, examples and ordering are retained. The supplied edition and its visual links are documented in the companion section below.

**Study companion:** Use the [curated study plan](../../read.html?path=guides/01-study-plan.md) to pace review, then rehearse with the [mock interview plan](../../read.html?path=guides/11-mock-interview.md).

## Visual companion

> These images come from the supplied 775-page PDF. Their physical page numbers are separate from the historical 922-page edition cited in the source note above. See the [complete visual index](../../read.html?path=resources/source-materials/visuals/README.md) and the [editable supplemental flows](../../read.html?path=resources/diagrams/README.md).

### E-commerce request architecture — supplied PDF page 3

![E-commerce request architecture, extracted from supplied PDF physical page 3](../../resources/source-materials/visuals/ecommerce-request-architecture-p03.jpg)

**Review:** Trace the synchronous request path separately from queued background work; identify payment idempotency and data ownership.

### Multi-cluster Kubernetes — supplied PDF page 3

![Multi-cluster Kubernetes, extracted from supplied PDF physical page 3](../../resources/source-materials/visuals/multicluster-kubernetes-p03.jpg)

**Review:** Mark cluster trust boundaries, global routing ownership, cross-cluster identity, and behavior when the global control plane is unavailable.


## Original PDF page 1

12/15/26, 6:47 PM                                                      Interview Preparation Plan




     You said:
                                                    I am happy to share that you’ve been shortlisted to the 2nd
                                                    interview.


                                                    This would be a technical interview, and you can except in depth
                                                    questions around system designs / Kubernetes / networking and
                                                    AI.


                                                    I will get Olivia to share the interview slots with you.


                                                    Thank you
                                                    ----
                                                    I have interview tomorrow with rakuten singapore for the
                                                    lead/principal devops/sre role..
                                                    I have 11.5 years of experience in devops and sre,.. I want to
                                                    brush up important interview concepts for this.. give me the
                                                    details.. I have roughly 18 hrs.. in that I can spend 4-6 hrs for
                                                    this..

     ChatGPT said:
     Congratulations! Getting shortlisted for the second technical interview is a good sign. Now
     you need to prepare at a different level.
     For a Lead/Principal DevOps/SRE role at Rakuten Singapore, with 11.5 years of experience,
     I would not recommend spending your limited preparation time memorising Kubernetes
     commands or basic AWS definitions.
     You need to demonstrate that you can operate at a Principal Engineer / Technical Lead
     level:
       1. Design highly available, scalable distributed systems.
       2. Understand Kubernetes internals and troubleshoot complex production failures.
       3. Design enterprise networking and cloud infrastructure.
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 2

12/15/26, 6:48 PM                                                    Interview Preparation Plan



      4. Build reliable CI/CD and GitOps platforms.
      5. Understand AI infrastructure, LLM deployment and GPU workloads.
      6. Lead technical decisions, mentor engineers and drive reliability improvements.
     You have roughly 18 hours until the interview, but only 4–6 hours of actual preparation time.
     So we'll prioritise topics based on likely interview impact.
     1. Your interview preparation strategy
       6-hour preparation plan
        Recommended allocation · 360 minutes
        01. System Design & Distributed Systems                                                   90 minutes
        02. Kubernetes Internals & Troubleshooting                                                75 minutes
        03. Networking & Cloud Architecture                                                       60 minutes
        04. SRE, Observability & Reliability                                                      45 minutes
        05. AI / ML Infrastructure                                                                35 minutes
        06. Leadership & Scenario-based Questions                                                 35 minutes
        07. Final revision                                                                        20 minutes

     My recommendation: Spend 70% of your time on system design, Kubernetes, networking
     and SRE. These are where a Principal-level candidate should demonstrate depth.
     2. System Design – highest priority
     This is probably the most important section.
     You should be prepared to design systems from scratch and explain the trade-offs behind
     your decisions.
     Topics you must revise
     Topic                                               What you must understand


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 3

12/15/26, 6:48 PM                                                      Interview Preparation Plan




     Load balancing                                      L4 vs L7, reverse proxy, health checks
     Distributed systems                                 CAP theorem, consistency, partitioning
     Scalability                                         Horizontal vs vertical, sharding
     Availability                                        Multi-AZ, multi-region, failover
     Caching                                             Redis, cache invalidation, eviction
     Messaging                                           Kafka, partitioning, replication
     Database                                            SQL vs NoSQL, replication, indexing
     Resilience                                          Circuit breaker, retries, backoff
     Reliability                                         SLI, SLO, SLA, error budgets
     Traffic management                                  Rate limiting, throttling, queues

     Five system designs to practise
                                1. Design a highly available e-commerce platform
                                API Gateway → Microservices → Redis → Kafka → Database.
                                Discuss scaling, traffic spikes, payment consistency and failure recovery.

                                2. Design a multi-cluster Kubernetes platform
                                Cluster isolation, deployment strategy, GitOps, ingress, secrets and disaster
                                recovery.

                                3. Design centralized observability
                                OpenTelemetry → Collector → Metrics, Logs, Traces →
                                Prometheus/OpenSearch/Grafana.

                                4. Design multi-region disaster recovery
                                DNS routing, active-active vs active-passive, RTO, RPO and data
                                replication.



https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 4

12/15/26, 6:48 PM                                                Interview Preparation Plan



                                5. Design an enterprise CI/CD platform
                                GitHub → Jenkins/GitHub Actions → Artifact Registry → ArgoCD →
                                Kubernetes.
     Important questions and expected answers
     Q1. How would you design a highly available application across multiple regions?
     Your answer should cover:
         Global DNS or Global Load Balancer.
         Regional load balancers.
         Multiple Kubernetes clusters.
         Stateless application workloads.
         Database replication.
         Redis caching.
         Kafka or another messaging layer.
         Health checks and automated failover.
         Observability and disaster recovery.
     Principal-level discussion:
         What happens if an entire region fails?
         How do you avoid split-brain?
         How do you handle writes during failover?
         How do you prevent cascading failures?
         What is your RTO/RPO?
         How do you test disaster recovery?
     Q2. Explain CAP theorem with a real-world example.
         Consistency: Every read gets the latest successful write.
         Availability: Every request receives a response.
         Partition tolerance: System continues operating despite network partition.
     During a network partition, distributed systems must make trade-offs between consistency
     and availability.
     Don't just define CAP. Explain how you would choose consistency or availability depending
     on the application.
     Q3. How do you handle a sudden 10x traffic spike?

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 5

12/15/26, 6:48 PM                                                Interview Preparation Plan



     Expected answer:
      1. CDN and caching.
      2. Load balancing.
      3. Horizontal Pod Autoscaler.
      4. Cluster Autoscaler/Karpenter.
      5. Queue-based asynchronous processing.
      6. Rate limiting.
      7. Database connection pooling.
      8. Circuit breakers.
      9. Backpressure.
     10. Capacity planning.
     Q4. Explain how you prevent cascading failures.
     Discuss timeouts, bounded retries, exponential backoff with jitter, circuit breakers,
     bulkheads, load shedding and graceful degradation.

     3. Kubernetes – 75 minutes
       Very high priority
     Given your experience managing 1,000+ Kubernetes clusters and working with EKS, GKE,
     RKE2, Helm, ArgoCD and Terraform, this should be one of your strongest areas.
     However, expect questions beyond Pods, Deployments and Services.
     A. Kubernetes architecture




     Understand these components thoroughly:

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 6

12/15/26, 6:48 PM                                                  Interview Preparation Plan



     Component                           Responsibility
     API Server                          Entry point for Kubernetes API
     etcd                                Distributed key-value store
     Scheduler                           Assigns Pods to nodes
     Controller Manager                  Reconciliation loops
     Kubelet                             Manages Pods on nodes
     Kube-proxy                          Implements Service networking rules, typically via iptables/IPVS
     CNI                                 Pod networking
     CSI                                 Storage integration
     Questions you must answer
     Q1. What happens when you execute kubectl apply -f deployment.yaml ?
     Explain the complete lifecycle:
      1. kubectl sends an API request.
      2. API Server authenticates and authorizes the request.
      3. Admission controllers validate and mutate the request.
      4. Desired state is persisted in etcd.
      5. Deployment controller creates a ReplicaSet.
      6. ReplicaSet controller creates Pods.
      7. Scheduler assigns Pods to nodes.
      8. Kubelet receives Pod specifications.
      9. Container runtime pulls images and starts containers.
     10. CNI configures networking.
     11. Readiness probes determine when Pods can receive traffic.
     Q2. A Pod is stuck in Pending. How do you troubleshoot?
     Check:
     kubectl describe pod <pod>
     kubectl get events --sort-by=.lastTimestamp
     kubectl get nodes
     kubectl describe node <node>
     kubectl get pvc



https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 7

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Possible reasons:
          Insufficient CPU/memory.
          Node selectors or affinity mismatch.
          Untolerated taints.
          PVC not bound.
          ResourceQuota exceeded.
          Pod topology constraints.
          Scheduling constraints.
     Q3. A Pod is Running but the application is unavailable. What do you check?
     Follow this sequence:
     Pod status
           ↓
     Application logs
           ↓
     Readiness/Liveness probes
           ↓
     Container port
           ↓
     Service selectors
           ↓
     Endpoints / EndpointSlices
           ↓
     NetworkPolicy
           ↓
     Ingress / LoadBalancer
           ↓
     DNS


     Commands:
     kubectl logs <pod> --previous
     kubectl describe pod <pod>
     kubectl get svc
     kubectl get endpoints
     kubectl get endpointslices
     kubectl get ingress
     kubectl get networkpolicy




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 8

12/15/26, 6:48 PM                                                      Interview Preparation Plan



     Q4. Explain Kubernetes scheduling.
     Know:
         Requests and limits.
         Node affinity and anti-affinity.
         Pod affinity and anti-affinity.
         Taints and tolerations.
         Topology spread constraints.
         PriorityClasses and preemption.
         QoS classes: Guaranteed, Burstable, BestEffort.
         Eviction and node pressure.
     Q5. Explain HPA, VPA and Cluster Autoscaler.
     Mechanism                                          What it scales
     HPA                                                Pod replicas
     VPA                                                Pod resource requests
     Cluster Autoscaler                                 Number of cluster nodes
     Karpenter                                          Node provisioning and consolidation
     Understand how they interact and how scaling delays can cause production problems.
     B. Advanced Kubernetes questions
     These are especially important for a Principal-level interview.
      1. How does Kubernetes networking work internally?
      2. What happens when a node becomes NotReady?
      3. How does kube-proxy implement ClusterIP?
      4. What is the difference between iptables and IPVS?
      5. How does CoreDNS resolve service names?
      6. How does Kubernetes handle graceful termination?
      7. Explain PodDisruptionBudget.
      8. How do you upgrade a production Kubernetes cluster without downtime?
      9. How do you troubleshoot CrashLoopBackOff?
     10. How do you handle etcd failure?
     11. How do you secure a multi-tenant Kubernetes cluster?
     12. How would you design Kubernetes across multiple regions?
     13. How do you handle noisy-neighbour problems?
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 9

12/15/26, 6:48 PM                                                Interview Preparation Plan



      14. How would you investigate CPU throttling?
      15. How do you prevent resource exhaustion?
     C. Istio / Service Mesh
       Important for this role




     Revise:
          What is a service mesh?
          Why use Istio instead of Kubernetes Services alone?
          Sidecar proxy vs ambient mesh.
          Envoy architecture.
          Istiod responsibilities.
          mTLS.
          Service discovery.
          Traffic splitting.
          Circuit breaking.
          Retries and timeouts.
          Fault injection.
          Authorization policies.
          Ingress Gateway vs Egress Gateway.
     Important question: Why do you need Istio when Kubernetes already provides
     networking?
     Kubernetes provides basic service discovery and connectivity. Istio adds application-layer
     traffic management, workload identity, mTLS, authorization, observability and advanced
     traffic control.
     Example: You can route 90% of traffic to version 1 and 10% to version 2 without changing
     application code.

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 10

12/15/26, 6:48 PM                                                   Interview Preparation Plan



     Another important question: How can Istio itself cause production outages?
     Discuss:
         Sidecar resource exhaustion.
         Incorrect VirtualService configuration.
         mTLS mismatch.
         Certificate expiration.
         Envoy configuration propagation issues.
         Retry amplification.
         Misconfigured circuit breakers.
         Control-plane availability.
     4. Networking and Cloud Architecture – 60 minutes
       High priority
     You need to be comfortable explaining networking from the browser to the application
     container.
     A. Networking fundamentals




     Revise these concepts:
     Topic                                       Must know
     OSI                                         Seven layers
     TCP                                         Three-way handshake, retransmission
     UDP                                         Connectionless communication
     DNS                                         Recursive resolution, TTL, caching
     TLS                                         Handshake, certificates, mTLS


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 11

12/15/26, 6:48 PM                                                   Interview Preparation Plan




     HTTP                                        HTTP/1.1, HTTP/2, HTTP/3
     Load balancing                              L4 vs L7
     NAT                                         SNAT, DNAT
     Routing                                     Route tables, gateways
     Firewall                                    Security groups, NACLs
     CDN                                         Edge caching, origin
     BGP                                         Routing fundamentals

     B. Scenario-based networking questions
     Q1. A user cannot access your application. How do you troubleshoot end-to-end?
     Your troubleshooting flow:
     Client
         |
     DNS resolution
         |
     CDN / WAF
         |
     Public Load Balancer
         |
     Ingress Gateway
         |
     Kubernetes Service
         |
     Pod
         |
     Application
         |
     Database / Downstream service


     Explain how you isolate the failure at each layer.
     Useful commands:
     dig example.com
     nslookup example.com
     curl -v https://example.com


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 12

12/15/26, 6:48 PM                                                Interview Preparation Plan



     curl -I https://example.com
     traceroute example.com
     ss -tulnp
     ip route
     tcpdump -i any
     openssl s_client -connect example.com:443


     Q2. Explain TCP three-way handshake.
       1. SYN – Client requests connection.
       2. SYN-ACK – Server acknowledges and responds.
       3. ACK – Client acknowledges.
     Also understand:
          TIME_WAIT.
          Connection reset.
          Connection timeout.
          Retransmission.
          MTU and fragmentation.
          TCP congestion control.
     Q3. Why is DNS resolution failing inside Kubernetes?
     Potential causes:
          CoreDNS unavailable.
          Incorrect DNS configuration.
          NetworkPolicy restrictions.
          Upstream DNS unavailable.
          Incorrect search domains.
          DNS query timeout.
          Node-level networking issues.
     Q4. What happens when TLS certificates expire?
     Discuss certificate chains, trust stores, SAN, CA, certificate rotation, mTLS and automated
     renewal.
     C. GCP architecture
     The job description specifically mentions GCP and private cloud architecture.
     Revise these services:
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 13

12/15/26, 6:48 PM                                                     Interview Preparation Plan




     GCP service                                                 Purpose
     GKE                                                         Managed Kubernetes
     VPC                                                         Network isolation
     Cloud NAT                                                   Outbound internet access
     Cloud Load Balancing                                        Traffic distribution
     Cloud DNS                                                   DNS
     Cloud SQL                                                   Managed relational database
     Memorystore                                                 Managed Redis
     Cloud Storage                                               Object storage
     Cloud IAM                                                   Identity and access
     Cloud Monitoring                                            Monitoring
     Cloud Logging                                               Centralized logs
     Artifact Registry                                           Container images
     Understand:
          Shared VPC.
          Private GKE clusters.
          Workload Identity.
          VPC peering vs Private Service Connect.
          Cloud NAT vs Internet Gateway concepts.
          Regional vs zonal clusters.
          GKE Autopilot vs Standard.
          GKE upgrade strategies.
     Likely question: How would you architect a production GKE platform for multiple
     application teams?
     Your answer should cover:
       1. Organization, folders and projects.
       2. Shared VPC and subnet design.
       3. Separate environments.
       4. Private GKE clusters.
       5. Workload Identity.
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 14

12/15/26, 6:48 PM                                                    Interview Preparation Plan



       6. Network policies.
       7. GitOps.
       8. Centralized logging and monitoring.
       9. Multi-region disaster recovery.
      10. Cost governance and security policies.

     5. SRE, Observability and Production Reliability – 45 minutes
     This is where you need to demonstrate ownership rather than just tool knowledge.
     A. SLI, SLO, SLA and Error Budgets
     Concept                                    Meaning
     SLI                                        Actual measurement of reliability
     SLO                                        Internal reliability target
     SLA                                        External contractual commitment
     Error budget                               Permitted unreliability
     Example:
     Suppose your availability SLO is 99.9%.
        Monthly availability target
        99.9%
        30-day month · 43,200 minutes

        Allowed downtime
        43.2 minutes
        Available time
        43,156.8 minutes
     Know these availability targets:
     Availability                                                                                 Approx. monthly downtime
     99%                                                                                                            7h 12m

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 15

12/15/26, 6:48 PM                                                Interview Preparation Plan




     99.9%                                                                                    43.2m
     99.95%                                                                                   21.6m
     99.99%                                                                                   4.32m
     Principal-level question: What happens when an error budget is exhausted?
         Review reliability incidents.
         Identify major contributing factors.
         Prioritise reliability work.
         Potentially restrict risky feature releases.
         Introduce additional testing and safeguards.
         Agree on actions with engineering leadership.
     Do not simply say that all deployments stop. Explain a risk-based release policy.
     B. Four Golden Signals
      1. Latency.
      2. Traffic.
      3. Errors.
      4. Saturation.
     Understand RED and USE methodologies as well.
     C. Observability architecture




     Your existing OpenTelemetry, Prometheus, Grafana and OpenSearch experience is
     particularly relevant.
     Revise:
          Metrics vs logs vs traces.
          OpenTelemetry architecture.
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 16

12/15/26, 6:48 PM                                                Interview Preparation Plan



          OTLP gRPC vs HTTP.
          Collector receivers, processors and exporters.
          Sampling strategies.
          Trace context propagation.
          Prometheus pull vs push.
          PromQL.
          Alertmanager.
          Grafana dashboards.
          Log cardinality and metric cardinality.
          Distributed tracing across microservices.
     Important question: How would you identify the root cause of latency in a microservices
     environment?
     Explain:
       1. Detect latency increase using RED metrics.
       2. Identify affected endpoints.
       3. Examine distributed traces.
       4. Find the slowest downstream dependency.
       5. Correlate with application logs.
       6. Check CPU, memory, network and database metrics.
       7. Identify the bottleneck.
       8. Mitigate and establish preventive measures.
     D. Incident management
     Prepare this scenario:
     "Your production platform has suddenly experienced a 50% increase in API latency. What
     would you do?"
     A strong response:
          Establish incident severity and incident commander.
          Assess customer and business impact.
          Check dashboards and recent changes.
          Compare latency across services.
          Identify the bottleneck.
          Mitigate first: rollback, traffic shift, scale or disable problematic functionality.
          Communicate status to stakeholders.
          Validate recovery.
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 17

12/15/26, 6:48 PM                                                   Interview Preparation Plan



        Conduct blameless postmortem.
        Convert findings into engineering improvements.
     Remember: Mitigation first, root cause second.

     6. AI / ML Infrastructure – 35 minutes
       Explicitly mentioned in the interview scope
     This is an area where you can differentiate yourself.
     You don't need to pretend to be an ML researcher. You need to demonstrate that you
     understand how to run AI applications reliably in production.
     A. Important AI concepts
     Topic                                    What to understand
     LLM                                      Large Language Model
     Transformer                              Attention-based architecture
     RAG                                      Retrieval-Augmented Generation
     Embeddings                               Numerical vector representation
     Vector DB                                Similarity search
     Inference                                Model prediction/generation
     Fine-tuning                              Adapting pretrained models
     Quantization                             Reducing model precision/size
     GPU                                      Parallel compute for AI
     Token                                    Unit of LLM input/output processing




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 18

12/15/26, 6:48 PM                                                Interview Preparation Plan



     B. LLM production architecture




     Understand this architecture:
     Users
         |
     API Gateway
         |
     Authentication / Rate Limiting
         |
     LLM Application
         |
     RAG Pipeline
         |----------------|
         |                               |
     Embedding Model                   Vector Database
         |
     LLM Inference Server
         |
     GPU Nodes
         |
     Response



     C. Important AI infrastructure questions
     Q1. How would you deploy an LLM model on Kubernetes?
     Discuss:
      1. GPU-enabled node pools.
      2. NVIDIA GPU device plugin.
      3. GPU resource requests.
      4. Model serving using vLLM or Triton.
      5. Model storage and loading.
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 19

12/15/26, 6:48 PM                                                  Interview Preparation Plan



      6. Horizontal scaling based on inference demand.
      7. Load balancing.
      8. Model versioning.
      9. Observability.
     10. Cost optimisation.
     Q2. How would you scale an LLM inference platform?
     Discuss:
         Continuous batching.
         KV cache management.
         GPU memory utilisation.
         Quantization.
         Model parallelism.
         Request queues.
         Dynamic batching.
         Autoscaling.
         Admission control.
         Token-based rate limiting.
     Q3. What metrics would you monitor for an LLM platform?
     Metric                                                      Why it matters
     TTFT                                                        Time to first token
     TPOT                                                        Time per output token
     Tokens per second                                           Throughput
     Request latency                                             User experience
     Queue depth                                                 Pending workload
     GPU utilisation                                             Hardware efficiency
     GPU memory                                                  Capacity
     Error rate                                                  Reliability
     Token consumption                                           Cost
     Model loading time                                          Startup performance
     Q4. What is RAG?
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 20

12/15/26, 6:48 PM                                                Interview Preparation Plan



     Retrieval-Augmented Generation combines a retrieval system with an LLM.
       1. User asks a question.
       2. Convert the query into an embedding.
       3. Search relevant documents in a vector database.
       4. Retrieve contextual information.
       5. Send the context and query to the LLM.
       6. Generate a response.
     Q5. What is AIOps?
     AIOps uses AI/ML to improve IT operations.
     Examples:
          Anomaly detection.
          Log summarisation.
          Root cause analysis assistance.
          Alert correlation.
          Predictive capacity planning.
          Incident summarisation.
          Automated remediation.
     D. Principal-level AIOps design question
     "How would you use AI to reduce MTTR in a large Kubernetes environment?"
     Your answer should be:
       1. Collect metrics, logs, events and traces.
       2. Centralise telemetry.
       3. Correlate alerts with deployment changes.
       4. Use an LLM to summarise relevant evidence.
       5. Retrieve historical incidents using RAG.
       6. Suggest possible root causes.
       7. Recommend remediation from approved runbooks.
       8. Require policy checks and human approval for risky changes.
       9. Record outcomes and improve the system.
     Important: Never give an unrestricted AI agent production cluster-admin permissions. Use
     least privilege, scoped actions, audit trails, approvals and rollback mechanisms.


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 21

12/15/26, 6:48 PM                                                  Interview Preparation Plan



     7. Database, Distributed Storage and Messaging
     This is another area I would not ignore.
     The Rakuten Lead/Principal INPD job description explicitly mentions Cassandra, Redis and
     MySQL for high-throughput, low-latency workloads. It also focuses on a coupon platform
     handling significant traffic spikes. rakuten.wd1… +1
     Important concepts
     Technology                   Important concepts
     Redis                        Cache eviction, persistence, replication, Cluster, Sentinel
     MySQL                        Indexing, query optimisation, replication, transactions
     Cassandra                    Partition keys, replication factor, consistency levels
     Kafka                        Partitions, consumer groups, offsets, replication
     PostgreSQL                   Indexes, transactions, connection pooling

     Questions to practise
       1. Redis vs Memcached.
       2. Redis Sentinel vs Redis Cluster.
       3. How do you prevent cache stampede?
       4. What is cache invalidation?
       5. How do you handle database connection exhaustion?
       6. How do you scale MySQL read traffic?
       7. Explain Cassandra's architecture.
       8. What is a partition key in Cassandra?
       9. Strong consistency vs eventual consistency.
      10. How do Kafka consumer groups work?
      11. How do you prevent duplicate message processing?
      12. How do you handle a slow database affecting all microservices?
     Important scenario:
     Suppose Rakuten runs a coupon platform and a promotional campaign generates 10x normal
     traffic.
     How would you design the coupon redemption mechanism?

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 22

12/15/26, 6:48 PM                                                Interview Preparation Plan



     Discuss:
         Redis caching for coupon metadata.
         Database transactions for redemption.
         Atomic operations to prevent duplicate redemption.
         Idempotency keys.
         Distributed locking where appropriate.
         Queue-based processing for asynchronous work.
         Rate limiting.
         Inventory or coupon quota protection.
         Database partitioning and capacity planning.
     One critical point: caching coupon information is relatively straightforward. Preventing two
     users from redeeming the same limited coupon requires carefully designed concurrency
     control and atomicity.
     8. Leadership and Principal Engineer Questions
       Do not underestimate this section
     With 11.5 years of experience, they will assess how you make decisions, not just how many
     technologies you know.
     You should prepare six stories using the STAR format.
     Question                                                                      What to demonstrate
     Describe a major production incident                                          Ownership and troubleshooting
     Tell me about a difficult architecture decision                               Technical judgment
     How did you reduce infrastructure costs?                                      Business impact
     How do you handle disagreements between teams?                                Collaboration
     How do you mentor engineers?                                                  Technical leadership
     How do you manage technical debt?                                             Long-term thinking

     Seven questions I would expect
     1. How would you define the technical roadmap for an SRE organisation?
     Talk about:
          Reliability baseline.
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 23

12/15/26, 6:48 PM                                                Interview Preparation Plan



          Current architecture assessment.
          SLOs.
          Operational toil.
          Automation opportunities.
          Platform standardisation.
          Capacity planning.
          Security and compliance.
          Cost optimisation.
     2. How do you convince developers to prioritise reliability over feature delivery?
     Use error budgets, production incidents, customer impact and measurable reliability metrics.
     3. How do you manage a critical production incident when multiple teams are involved?
     Discuss incident commander, communication channels, ownership, mitigation, escalation
     and postmortems.
     4. How do you decide whether to introduce a new technology?
     Evaluate:
          Business problem.
          Operational complexity.
          Performance improvement.
          Cost.
          Security.
          Team expertise.
          Migration risk.
          Long-term maintainability.
     5. How would you handle a team that repeatedly introduces production issues?
     Talk about engineering practices, production readiness reviews, automated testing,
     observability, deployment guardrails and blameless learning.
     6. How do you measure the success of an SRE team?
     Mention:
          SLO compliance.
          Error budget consumption.
          MTTR.

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 24

12/15/26, 6:48 PM                                                Interview Preparation Plan



         Change failure rate.
         Deployment frequency.
         Toil reduction.
         Incident recurrence.
         Infrastructure cost per transaction.
     7. How would you balance reliability and cloud cost?
     Discuss rightsizing, autoscaling, commitment discounts, spot capacity for fault-tolerant
     workloads, storage optimisation, FinOps dashboards and cost per transaction.

     9. How to position your existing experience
     You have a good technical foundation for this role. Your strongest differentiators are
     Kubernetes at scale, cloud infrastructure, Terraform, GitOps and observability.
     I would position your experience like this:
     Your experience                                             How to position it
     1,000+ Kubernetes clusters                                  Large-scale platform engineering
     AWS, GCP, Azure                                             Multi-cloud architecture
     Terraform and Terragrunt                                    Infrastructure standardisation
     ArgoCD and Spinnaker                                        GitOps and progressive delivery
     Istio and load balancing                                    Service networking
     Prometheus and Grafana                                      Reliability engineering
     OpenTelemetry and OpenSearch                                Distributed observability
     Python and Golang                                           Infrastructure automation
     Mentoring 3 engineers                                       Technical leadership

     Your 90-second introduction
     Prepare this answer and practise it aloud.

          Writing

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 25

12/15/26, 6:48 PM                                                Interview Preparation Plan



          I have around 11.5 years of experience in DevOps, SRE and Platform Engineering, specialising
          in building and operating large-scale cloud-native infrastructure.
          My core expertise includes Kubernetes, AWS, GCP, Terraform, CI/CD automation, GitOps,
          observability and production reliability.
          In my current role at Salesforce, I work on maintaining the availability and performance of
          more than 1,000 Kubernetes-based clusters across multiple environments. I have been
          involved in infrastructure automation, deployment standardisation, platform reliability
          improvements and troubleshooting complex production issues.
          I have hands-on experience with technologies such as Python, Golang, Terraform, ArgoCD,
          Spinnaker, Prometheus, Grafana, OpenTelemetry and Istio.
          Apart from implementation, I have also been involved in mentoring engineers, coordinating
          with multiple teams and driving technical improvements.
          At this stage of my career, I am particularly interested in taking broader technical ownership,
          designing highly scalable and resilient platforms, improving engineering efficiency and
          applying automation and AI to modern SRE practices.

     One important preparation gap
     The Rakuten job description also calls out Java and Kotlin, along with Python/Go.
          rakuten.wd1… +1

     You should be prepared to discuss:
         How Java applications behave inside containers.
         JVM heap vs container memory.
         Garbage collection and memory pressure.
         Thread pools and connection pools.
         CPU throttling and application latency.
         Basic JVM troubleshooting using thread dumps and heap dumps.
     You do not need to become a Java developer overnight. But you should demonstrate that
     you can troubleshoot Java/Kotlin-based production workloads.

     10. Your final 4–6 hour revision checklist
     Here is the order I would actually follow.
        Preparation tracker                                                                   0/29 completed
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 26

12/15/26, 6:48 PM                                                Interview Preparation Plan




        1. System design                                                                      90 min
             Multi-region high-availability architecture
             10x traffic spike architecture
             Distributed systems and CAP theorem
             Redis, Kafka and database scaling
             Resilience patterns and failure handling

        2. Kubernetes                                                                         75 min
            Control plane and etcd internals
            Pod scheduling and resource management
            Networking and DNS troubleshooting
            HPA, VPA, Karpenter
            Istio, mTLS and traffic management
            Cluster upgrade and disaster recovery

        3. Networking and GCP                                                                 60 min
            TCP, DNS, TLS and HTTP
            L4 vs L7 load balancing
            End-to-end troubleshooting
            GKE private cluster and Shared VPC
            IAM and Workload Identity

        4. SRE and observability                                                              45 min
            SLI, SLO, SLA and error budgets
            Four Golden Signals and RED/USE
            OpenTelemetry and distributed tracing
            Incident response and postmortems

        5. AI infrastructure                                                                  35 min

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 27

12/15/26, 6:48 PM                                                       Interview Preparation Plan



               LLM inference architecture
               GPU scheduling and vLLM
               RAG and vector databases
               LLM observability and AIOps

        6. Leadership and revision                                                                   55 min
             Six STAR stories
             90-second introduction
             Java/JVM fundamentals
             Coupon platform design
             Questions to ask the interviewer
                                                                 Reset checklist

     11. Ten questions I would prioritise for a mock interview
     If you can confidently answer these ten questions, you will cover a substantial portion of the
     expected technical discussion.
        1. Design a highly available, multi-region e-commerce/coupon platform capable of
           handling 10x traffic.
        2. Explain Kubernetes internals and the complete lifecycle of a Pod.
        3. A Kubernetes application is experiencing intermittent latency. How do you troubleshoot
           it?
        4. Explain how Istio works internally and how you implement mTLS.        5. Design a multi-tenant GKE platform with secure networking and GitOps.
        6. Explain how you would implement SLOs, error budgets and reliability engineering across
           multiple teams.
        7. How would you troubleshoot a production networking issue involving DNS, TLS and
           Kubernetes ingress?
        8. Design an observability platform using OpenTelemetry, Prometheus, Grafana and
           OpenSearch.
        9. How would you deploy and scale LLM inference workloads on Kubernetes?
      10. How would you introduce AI-driven incident detection and automated remediation
           safely?

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 28

12/15/26, 6:48 PM                                                Interview Preparation Plan



     12. Questions YOU should ask Rakuten
     At Principal level, asking good questions is important.
     Choose three or four:
      1. What are the current architectural bottlenecks in the Coupon Platform?
      2. What is the scale of the platform in terms of peak requests per second and concurrent
         users?
      3. Are you currently operating on GKE, private cloud or a hybrid architecture?
      4. What are the existing SLOs and the biggest reliability challenges?
      5. How mature is your current GitOps and service mesh implementation?
      6. Is the expectation for this position primarily hands-on architecture, technical leadership
         or people management?
      7. What are your current initiatives around AI-driven operations and autonomous
         infrastructure?

     My final recommendation
     I checked the current Rakuten listing for the Lead/Principal SRE (INPD) role. It specifically
     describes ownership of the Coupon Platform, extreme promotional traffic, Kubernetes, Istio,
     GCP, Cassandra/Redis/MySQL, SLOs, AI-driven operations and cost optimisation.
          rakuten.wd1… +1

     That gives us a useful preparation signal: don't prepare as a generic DevOps engineer.
     Prepare as someone who can architect and own a high-traffic distributed platform.
     Your three strongest interview themes should be:
         Architecture: How would you design it?
         Reliability: How would you keep it running when things fail?
         Leadership: How would you make the entire engineering organisation better?
     One final thing: don't try to learn every topic from scratch tonight. Focus on explaining
     concepts, drawing architectures, identifying failure modes and defending trade-offs.
     Let's do a targeted mock interview
     I recommend we simulate the actual second-round interview rather than just reading more
     notes.


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 29

12/15/26, 6:48 PM                                                      Interview Preparation Plan



     I can act as Rakuten's Principal/Staff Engineer interviewer and ask you questions one by one,
     increasing the difficulty. I'll evaluate your answers on technical depth, architecture,
     troubleshooting and leadership.
     Start with this question:
     "Rakuten's coupon platform receives a massive traffic spike during a promotional campaign.
     Design a highly available Kubernetes-based architecture that can handle 10x normal traffic
     without impacting existing users. Explain the architecture, scaling strategy, database design,
     caching and failure-handling mechanisms."
     Answer as if you're in the actual interview. I'll challenge your design with follow-up questions.
     You said:
                                                    I want 200+ top level interview question with answers, secrets
                                                    encryption, pod cabaility, tls handskae, network debug
                                                    command, web scoket, protocols, what's kubeproxy how it
                                                    works, k8s architecture, what happens you create a pod,
                                                    controller, ports, terraform little bit, how to create automation
                                                    script to monitor the node and pod cpu, rbac , opa, DB high
                                                    availability, like why eks vs ecs, gateway vs ingress.. k8s secrets ,
                                                    gcp and aws networking , Ai basics question
                                                    Cover most of the scenario

     ChatGPT said:
     Rakuten Singapore – Lead / Principal DevOps & SRE Interview Master
     Guide
       220+ interview questions with answers Principal / Lead level
     This preparation guide covers the areas you mentioned, including advanced Kubernetes,
     Linux capabilities, secrets encryption, TLS, networking, AWS, GCP, Terraform, database HA,
     security, automation and AI.
     For your 11.5 years of experience, the objective is not just to answer what is it? You should be
     able to explain:
          How it works internally.
          Why it is required.
          How you implement it in production.
          What happens when it fails.
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

