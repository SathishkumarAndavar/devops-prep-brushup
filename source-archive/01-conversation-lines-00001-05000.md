# Conversation archive — source lines 1–5000



## PDF page 1 / 922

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

## PDF page 2 / 922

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

## PDF page 3 / 922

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

## PDF page 4 / 922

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

## PDF page 5 / 922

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

## PDF page 6 / 922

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

## PDF page 7 / 922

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

## PDF page 8 / 922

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

## PDF page 9 / 922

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

## PDF page 10 / 922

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

## PDF page 11 / 922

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

## PDF page 12 / 922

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

## PDF page 13 / 922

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

## PDF page 14 / 922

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

## PDF page 15 / 922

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

## PDF page 16 / 922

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

## PDF page 17 / 922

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

## PDF page 18 / 922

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

## PDF page 19 / 922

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

## PDF page 20 / 922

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

## PDF page 21 / 922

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

## PDF page 22 / 922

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

## PDF page 23 / 922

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

## PDF page 24 / 922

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

## PDF page 25 / 922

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

## PDF page 26 / 922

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

## PDF page 27 / 922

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

## PDF page 28 / 922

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

## PDF page 29 / 922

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

## PDF page 30 / 922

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

## PDF page 31 / 922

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

## PDF page 32 / 922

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

## PDF page 33 / 922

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

## PDF page 34 / 922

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

## PDF page 35 / 922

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

## PDF page 36 / 922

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

## PDF page 37 / 922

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

## PDF page 38 / 922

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

## PDF page 39 / 922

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

## PDF page 40 / 922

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

## PDF page 41 / 922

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

## PDF page 42 / 922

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

## PDF page 43 / 922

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

## PDF page 44 / 922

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

## PDF page 45 / 922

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

## PDF page 46 / 922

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

## PDF page 47 / 922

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

## PDF page 48 / 922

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

## PDF page 49 / 922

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

## PDF page 50 / 922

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

## PDF page 51 / 922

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

## PDF page 52 / 922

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

## PDF page 53 / 922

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

## PDF page 54 / 922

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

## PDF page 55 / 922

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

## PDF page 56 / 922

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

## PDF page 57 / 922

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

## PDF page 58 / 922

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

## PDF page 59 / 922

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

## PDF page 60 / 922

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

## PDF page 61 / 922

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

## PDF page 62 / 922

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

## PDF page 63 / 922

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

## PDF page 64 / 922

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

## PDF page 65 / 922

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

## PDF page 66 / 922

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

## PDF page 67 / 922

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

## PDF page 68 / 922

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

## PDF page 69 / 922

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

## PDF page 70 / 922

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

## PDF page 71 / 922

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

## PDF page 72 / 922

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

## PDF page 73 / 922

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

## PDF page 74 / 922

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

## PDF page 75 / 922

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

## PDF page 76 / 922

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

## PDF page 77 / 922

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

## PDF page 78 / 922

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

## PDF page 79 / 922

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

## PDF page 80 / 922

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

## PDF page 81 / 922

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

## PDF page 82 / 922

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

## PDF page 83 / 922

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

## PDF page 84 / 922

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

## PDF page 85 / 922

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

## PDF page 86 / 922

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

## PDF page 87 / 922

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

## PDF page 88 / 922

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

## PDF page 89 / 922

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

## PDF page 90 / 922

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

## PDF page 91 / 922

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

## PDF page 92 / 922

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

## PDF page 93 / 922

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

## PDF page 94 / 922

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

## PDF page 95 / 922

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

## PDF page 96 / 922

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

## PDF page 97 / 922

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

## PDF page 98 / 922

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

## PDF page 99 / 922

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

## PDF page 100 / 922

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

## PDF page 101 / 922

12/15/26, 6:48 PM                                                     Interview Preparation Plan



         Round 2: Networking and TLS troubleshooting.
         Round 3: AWS/GCP architecture.
         Round 4: Security, RBAC, OPA and encryption.
         Round 5: Terraform and Python automation.
         Round 6: Database HA and system design.
         Round 7: AI infrastructure.
         Round 8: Leadership and production scenarios.
     For every answer, I'll evaluate:
     Evaluation area                                                                               Weight
     Technical depth                                                                                 30%
     Architecture and design                                                                         25%
     Troubleshooting                                                                                 20%
     Production experience                                                                           15%
     Communication and leadership                                                                    10%

        Start your Principal SRE mock interview
          Question 1 of 30
        Your interviewer asks:
        "Explain what happens internally when you execute kubectl apply -f pod.yaml .
        Walk me through API Server, authentication, authorization, admission controllers, etcd,
        scheduler, kubelet, container runtime, CNI and networking. Also explain what happens if
        the scheduler is unavailable."
        Interview level
               Senior              Lead              Principal
           Explain your answer as you would to the interviewer...



                                                       Submit my interview answer


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 102 / 922

12/15/26, 6:48 PM                                                     Interview Preparation Plan



     My advice: At 11.5 years, your biggest advantage is your production experience. Don't
     answer like someone who has only studied Kubernetes. Answer like someone who has
     operated thousands of clusters, experienced outages, made architectural decisions and
     understands the consequences of those decisions.
     You said:
                                                    Did you go through all the interview questions for devops from
                                                    public websites?

     ChatGPT said:
     No. I want to be transparent: I did not systematically review all publicly available
     DevOps/SRE interview questions from websites before generating the 239-question
     guide.
     The previous guide was based on established DevOps, Kubernetes, SRE, cloud architecture
     and Principal Engineer interview topics, along with the technical areas you explicitly
     requested and the Rakuten role context.
     It was not an exhaustive collection of questions sourced from:
          Glassdoor interview experiences.
          AmbitionBox.
          LeetCode discussions.
          GeeksforGeeks.
          InterviewBit.
          Medium engineering interview articles.
          Reddit (r/devops, r/kubernetes, r/sre).
          CNCF and Kubernetes community discussions.
     What I found in public sources
     I have now searched for actual interview experiences and public question banks. These are
     useful findings:
     Rakuten-specific interview experiences
     1. Glassdoor – Rakuten DevOps Engineer interviews – A Singapore interview experience
     mentions Linux administration, Kubernetes upgrades and deployment processes. Another
     reported MySQL monitoring questions.

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 103 / 922

12/15/26, 6:48 PM                                                Interview Preparation Plan



     2. Jointaro – Rakuten Singapore DevOps interview – A candidate reported Linux server
     boot process and Linux administration questions.
     3. Rakuten SRE interview experience – YouTube – Covers Kubernetes, Ingress, DNS,
     Terraform, Linux and troubleshooting.
     4. Rakuten DevOps interview questions – LinkedIn – Covers Jenkins, Docker,
     Kubernetes, Helm, AWS networking and production scenarios.
     These are individual candidate reports, not an official Rakuten question bank. The positions
     and interview dates also differ from yours.
     Broader Principal DevOps/SRE question banks
     Resource                                                    What makes it useful
     Expert Kubernetes interview questions                       Control plane, etcd, eBPF, multi-tenancy
     200 Networking and DevSecOps questions                      TLS, mTLS, SPIFFE, Vault, OPA
     Comprehensive DevOps GitHub repository                      Linux, networking, AWS, Terraform, Kubernetes
     Advanced Principal DevOps questions                         eBPF, Cilium, production failures, architecture
     GeeksforGeeks DevOps interview bank                         General DevOps fundamentals
                                                                 Community interview preparation
     One particularly useful finding: the Rakuten interview reports reinforce that Linux
     troubleshooting, Kubernetes upgrades, deployment architecture and networking deserve
     more attention than a generic DevOps question bank might suggest.
     My recommendation
     I would improve the existing 239-question guide with a second, research-backed question
     bank covering areas that were underrepresented:
         Linux boot process, systemd, signals, kernel and process troubleshooting.
         Docker internals, namespaces, cgroups, container runtime and image layers.
         Kubernetes etcd recovery, API Server failure, scheduler failure and CNI internals.
         Advanced TCP, BGP, routing, MTU, conntrack and packet captures.
         CI/CD, Jenkins, GitHub Actions, Helm and ArgoCD.
         Supply-chain security, SBOM, image signing, SPIFFE/SPIRE and Vault.
         Database failover and replication scenarios.
         Principal-level architecture and coding exercises.
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 104 / 922

12/15/26, 6:48 PM                                                Interview Preparation Plan




     I would target 300–350 thoroughly answered questions rather than simply increasing
     the count with repetitive questions.
     The important distinction is that we should label questions as:
       1. Reported in a Rakuten interview.
       2. Frequently appearing in public DevOps/SRE interview banks.
       3. Principal-level scenario questions derived from production engineering practices.
     That way, you know what is actual interview evidence versus what is preparation material.
     You said:
                                                                                              Give me 500

     ChatGPT said:
     500 DevOps, SRE & Principal Platform Engineer Interview Questions with
     Answers       500 questions Senior / Lead / Principal Production scenarios included
     This is an expanded interview preparation bank for your Rakuten Singapore Lead/Principal
     DevOps/SRE interview, designed around your 11.5 years of experience.
     I've cross-referenced the topic coverage against public DevOps/SRE question banks,
     community interview experiences and production troubleshooting guides. Public resources
     include a 2,200+ question GitHub collection, a 200-question scenario-based SRE bank,
     Kubernetes-specific interview banks and reported Rakuten interview experiences. GitHub +4
     Important: These are independently written, interview-oriented answers based on those
     public topic areas. They are not 500 verified questions previously asked by Rakuten, nor a
     claim that every public website has been exhaustively searched.
     Distribution of 500 questions
           # Domain                                                                               Questions
           1 Linux internals and administration                                                          [REDACTED PHONE] Linux troubleshooting and performance                                                       [REDACTED PHONE] Networking and TCP/IP                                                                       25

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 105 / 922

12/15/26, 6:48 PM                                                Interview Preparation Plan




           4 TLS, certificates and protocols                                                        [REDACTED PHONE] Docker and container internals                                                         [REDACTED PHONE] Kubernetes architecture and lifecycle                                                  [REDACTED PHONE] Kubernetes workloads and scheduling                                                    [REDACTED PHONE] Kubernetes networking and kube-proxy                                                   [REDACTED PHONE] Kubernetes storage and cluster operations                                              [REDACTED PHONE] Kubernetes security, Secrets and RBAC                                                   [REDACTED PHONE] Ingress, Gateway API and service mesh                                                  [REDACTED PHONE] AWS architecture and networking                                                         [REDACTED PHONE] GCP architecture and networking                                                         [REDACTED PHONE] Terraform and Infrastructure as Code                                                    [REDACTED PHONE] CI/CD, GitOps and release engineering                                                   [REDACTED PHONE] Observability and SRE                                                                   [REDACTED PHONE] Python, Shell and automation                                                            [REDACTED PHONE] Database and distributed storage                                                        [REDACTED PHONE] System design and distributed systems                                                   [REDACTED PHONE] AI/ML, leadership and production scenarios                                              25
             Total                                                                                 500
     Answers are deliberately concise enough to revise quickly. For scenario questions, I've
     included the reasoning expected from a senior or principal engineer.

     Part 1 – Linux Internals and Administration
     Questions 1–25
     1. What happens when a Linux system boots?
     BIOS/UEFI initializes hardware, GRUB loads the kernel and initramfs, the kernel initializes
     hardware and mounts the root filesystem, then systemd starts configured services and
     targets.
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 106 / 922

12/15/26, 6:48 PM                                                Interview Preparation Plan



     2. What is the Linux kernel?
     The kernel manages CPU scheduling, memory, processes, devices, filesystems, networking
     and system calls.
     3. What is PID 1?
     The first userspace process. On most modern Linux distributions, it is systemd and it
     manages services and system lifecycle.
     4. What is the difference between a process and a thread?
     A process has its own address space and resources. Threads within a process share memory
     and resources but execute independently.
     5. What is a zombie process?
     A terminated process whose exit status has not yet been collected by its parent using
      wait() .

     6. What is an orphan process?
     A process whose parent has exited. It is adopted by an appropriate system reaper, typically
     PID 1 or a configured subreaper.
     7. What are Linux signals?
     Signals are asynchronous notifications sent to processes. Examples include SIGTERM,
     SIGKILL, SIGINT, SIGHUP and SIGSTOP.
     8. SIGTERM vs SIGKILL?
     SIGTERM requests graceful termination and can be handled. SIGKILL forcibly terminates a
     process and cannot be caught or ignored.
     9. What is a context switch?
     The CPU switches execution from one thread/process to another, saving and restoring
     execution state.
     10. What is virtual memory?
     An abstraction that gives processes virtual address spaces mapped to physical memory and
     potentially backed by swap or file mappings.

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 107 / 922

12/15/26, 6:48 PM                                                Interview Preparation Plan



     11. What is swap?
     Disk-backed memory used to hold memory pages that are not currently resident in RAM.
     12. What is an inode?
     A filesystem structure containing metadata about a file, including permissions, ownership,
     timestamps and block references.
     13. What is a file descriptor?
     An integer handle through which a process accesses an open file, socket, pipe or other I/O
     resource.
     14. What are Linux permissions?
     Read, write and execute permissions for owner, group and others. They are represented
     using modes such as 755 and [REDACTED PHONE]. What is umask?
     A process setting that removes permission bits from default file/directory creation modes.
     16. What is a hard link?
     Another directory entry pointing to the same inode. It generally cannot cross filesystem
     boundaries.
     17. What is a symbolic link?
     A special file containing a path reference to another file or directory.
     18. What is systemd?
     A Linux system and service manager that handles boot targets, service dependencies,
     logging integration and system lifecycle.
     19. What is a systemd target?
     A grouping of units representing a system state, such as multi-user or graphical mode.
     20. How do you check running processes?
     Use ps aux , top , htop or pidstat .
     21. How do you identify the parent process of a process?
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 108 / 922

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Use ps -ef --forest or pstree -p .
     22. What is load average?
     The average number of runnable and uninterruptible tasks over 1, 5 and 15 minutes. It is not
     simply CPU utilisation.
     23. What is the difference between user CPU and system CPU?
     User CPU is time spent executing application code; system CPU is time spent executing
     kernel code on behalf of processes.
     24. What is an environment variable?
     A key-value setting inherited by child processes, commonly used for runtime configuration.
     25. How do you inspect system calls?
     Use strace -p PID to trace system calls and signals made by a process.
     Part 2 – Linux Troubleshooting and Performance
     Questions 26–[REDACTED PHONE]. A server has 100% CPU. How do you troubleshoot?
     Use top , pidstat , ps and application profiling to identify the process, thread and
     workload consuming CPU.
     27. A server is slow but CPU usage is low. Why?
     Possible causes include disk I/O waits, network latency, lock contention, memory pressure,
     external dependencies and blocked processes.
     28. What is iowait?
     CPU time spent idle while outstanding disk I/O operations are pending. High iowait may
     indicate storage bottlenecks.
     29. How do you investigate memory usage?
     Use free -h , vmstat , ps aux --sort=-%mem , /proc/meminfo and application-
     specific profiling.
     30. What is OOM Killer?
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 109 / 922

12/15/26, 6:48 PM                                                Interview Preparation Plan




     A kernel mechanism that terminates processes when memory exhaustion threatens system
     stability.
     31. What is the difference between cache and buffers in Linux?
     Both are used for efficient I/O. Page cache stores file contents; buffers are used for
     filesystem and block-device metadata and I/O operations.
     32. How do you check disk utilisation?
     Use df -h for filesystem capacity and du -sh for directory usage.
     33. Disk is 100% full. What do you do?
     Identify large files and directories, inspect deleted-but-open files using lsof +L1 , safely
     reclaim space, then fix log rotation or retention.
     34. What is inode exhaustion?
     A filesystem has exhausted available inodes, preventing new files from being created even
     when disk space remains.
     35. How do you find deleted files still consuming disk?
     Run sudo lsof +L1 and inspect processes holding deleted files open.
     36. What is the difference between df and du ?
      df reports filesystem-level usage; du calculates space used by files and directories.

     37. What is a file system mount?
     It attaches a filesystem to a directory in the Linux directory hierarchy.
     38. What is NFS?
     Network File System allows clients to access remote filesystems over a network.
     39. What is an LVM?
     Logical Volume Manager abstracts physical storage into flexible logical volumes that can be
     resized and managed.
     40. What is RAID?

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 110 / 922

12/15/26, 6:48 PM                                                Interview Preparation Plan



     A storage technique combining multiple disks for redundancy, performance or both.
     41. How do you check open ports?
     Use ss -tulnp or lsof -i .
     42. What is ulimit ?
     A shell interface for setting resource limits, such as maximum open file descriptors and
     process counts.
     43. How do you investigate high disk latency?
     Use iostat -xz 1 , pidstat -d 1 and storage-specific telemetry.
     44. What is D-state?
     Uninterruptible sleep, typically while waiting for kernel operations such as I/O.
     45. How do you check kernel logs?
     Use dmesg -T or journalctl -k .
     46. What is a core dump?
     A snapshot of a process's memory and execution state, usually generated following a fatal
     signal for debugging.
     47. What is CPU affinity?
     A mechanism restricting a process or thread to run on selected CPU cores.
     48. What is NUMA?
     Non-Uniform Memory Access is an architecture where memory access latency depends on
     which CPU socket owns the memory.
     49. What is the difference between a hard and soft resource limit?
     A soft limit is the currently enforced limit that can generally be raised up to the hard limit; the
     hard limit is the maximum permitted value for an unprivileged process.
     50. A Linux service keeps restarting. How do you investigate?
     Check systemctl status , journalctl -u SERVICE , exit codes, dependencies,
     configuration, resource limits and systemd restart policies.
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 111 / 922

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Part 3 – Networking and TCP/IP
     Questions 51–[REDACTED PHONE]. Explain the OSI model.
     Physical, Data Link, Network, Transport, Session, Presentation and Application layers.
     52. What is the TCP/IP model?
     It groups networking into Link, Internet, Transport and Application layers.
     53. TCP vs UDP?
     TCP provides reliable ordered byte-stream delivery; UDP provides connectionless datagrams
     without built-in reliability.
     54. Explain the TCP three-way handshake.
     SYN → SYN-ACK → ACK establishes a TCP connection.
     55. Explain TCP connection termination.
     Typically FIN, ACK, FIN, ACK, with the exact sequence depending on which side closes first
     and whether connections are half-closed.
     56. What is TIME_WAIT?
     A TCP state that helps ensure delayed packets do not interfere with a subsequent
     connection and allows final connection termination to complete safely.
     57. What is a TCP retransmission?
     Resending data when acknowledgements are not received within expected time or loss is
     detected.
     58. What is TCP congestion control?
     Mechanisms that adjust transmission rate based on network conditions to avoid congestion.
     59. What is a TCP window?
     The amount of data a sender can transmit before receiving further acknowledgements,
     subject to flow and congestion control.

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 112 / 922

12/15/26, 6:48 PM                                                Interview Preparation Plan



     60. What is MTU?
     Maximum Transmission Unit: the largest packet payload supported by a link at a particular
     network layer.
     61. What is MSS?
     Maximum Segment Size: the maximum TCP payload size in one segment, generally derived
     from MTU minus IP and TCP headers.
     62. What is NAT?
     Network Address Translation modifies packet source or destination addressing.
     63. SNAT vs DNAT?
     SNAT changes source addresses; DNAT changes destination addresses.
     64. What is CIDR?
     Classless Inter-Domain Routing represents IP networks using address/prefix notation, such
     as 10.0.0.0/[REDACTED PHONE]. What is a subnet mask?
     It identifies which bits of an IP address represent the network prefix.
     66. What is ARP?
     Address Resolution Protocol maps IPv4 addresses to link-layer MAC addresses on a local
     network.
     67. What is ICMP?
     Internet Control Message Protocol provides network diagnostic and error-reporting
     messages.
     68. What is BGP?
     Border Gateway Protocol exchanges routing information between autonomous systems and
     is also used for routing in cloud and enterprise networks.
     69. What is an autonomous system?


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 113 / 922

12/15/26, 6:48 PM                                                Interview Preparation Plan



     A network or group of networks managed under a common routing policy and identified by
     an Autonomous System Number.
     70. What is asymmetric routing?
     Request and response traffic follow different network paths, potentially causing firewall,
     state tracking or troubleshooting problems.
     71. What is a reverse proxy?
     A server that receives client requests and forwards them to backend servers, often providing
     TLS termination and routing.
     72. What is a forward proxy?
     A proxy acting on behalf of clients to access external resources.
     73. What is a CDN?
     A Content Delivery Network distributes cached content closer to users to reduce latency and
     origin load.
     74. What is a firewall?
     A security control that allows or denies network traffic according to configured policies.
     75. How do you troubleshoot intermittent packet loss?
     Check interface errors, packet drops, retransmissions, MTU, routing, firewall rules,
     congestion and packet captures.
     Part 4 – TLS, Certificates and Protocols
     Questions 76–[REDACTED PHONE]. What is TLS?
     A protocol that provides confidentiality, integrity and authentication for communication.
     77. Explain TLS 1.3 handshake.
     ClientHello and key share → ServerHello and key share → encrypted server handshake and
     certificate verification → Finished messages → encrypted application data.
     78. What is SSL?

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 114 / 922

12/15/26, 6:48 PM                                                Interview Preparation Plan



     An older predecessor to TLS. SSL versions are obsolete and should not be used.
     79. What is a Certificate Authority?
     An entity trusted to issue and sign digital certificates.
     80. What is a CSR?
     A Certificate Signing Request containing public-key information and identity details
     submitted to a CA.
     81. What is SAN?
     Subject Alternative Name lists the DNS names or IP addresses a certificate is valid for.
     82. What is SNI?
     Server Name Indication allows the client to indicate the requested hostname during the TLS
     handshake.
     83. What is ALPN?
     Application-Layer Protocol Negotiation selects protocols such as HTTP/1.1 or HTTP/2 during
     TLS negotiation.
     84. What is mTLS?
     Mutual TLS authenticates both the client and server using certificates.
     85. What is certificate pinning?
     An application restricts trust to a particular certificate or public key, reducing reliance on the
     general CA trust store but complicating rotation.
     86. What is a certificate chain?
     A chain of trust from the server certificate through intermediate CAs to a trusted root CA.
     87. What is a private key?
     A secret cryptographic key used for signing or decryption, depending on the cryptographic
     scheme.
     88. What is a public key?

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 115 / 922

12/15/26, 6:48 PM                                                Interview Preparation Plan



     A key that can be distributed openly and used to verify signatures or establish encryption
     keys.
     89. Symmetric vs asymmetric encryption?
     Symmetric encryption uses the same secret key for encryption and decryption; asymmetric
     cryptography uses a public/private key pair.
     90. What is a cipher suite?
     A set of cryptographic algorithms used for a TLS connection; TLS 1.3 separates cipher suite
     selection from key exchange and signature negotiation.
     91. What is certificate revocation?
     Invalidating a certificate before its expiry, commonly using CRLs or OCSP.
     92. How do you inspect a TLS certificate?
     openssl s_client -connect example.com:443 -servername example.com


     93. What is HTTP/1.1?
     A text-based HTTP protocol using persistent connections and request/response semantics.
     94. What is HTTP/2?
     A binary-framed HTTP protocol supporting multiplexed streams over a connection and
     header compression.
     95. What is HTTP/3?
     HTTP over QUIC, using UDP with integrated TLS 1.3 and multiplexed streams.
     96. What is WebSocket?
     A persistent, full-duplex communication protocol commonly initiated using an HTTP upgrade
     or an HTTP/2 extended CONNECT mechanism.
     97. What is gRPC?
     A high-performance RPC framework commonly using Protocol Buffers and HTTP/[REDACTED PHONE]. What is DNS?

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 116 / 922

12/15/26, 6:48 PM                                                Interview Preparation Plan



     A distributed naming system mapping domain names to records such as A, AAAA, CNAME
     and MX.
     99. What is DNS TTL?
     Time to Live, the duration a DNS record may be cached by resolvers.
     100. How do you troubleshoot a TLS certificate error?
     Check expiry, hostname/SAN, certificate chain, trust store, system clock, SNI, protocol
     compatibility and client certificate requirements.

     Part 5 – Docker and Container Internals
     Questions 101–[REDACTED PHONE]. What is Docker?
     A platform for building, distributing and running containerised applications.
     102. What is a Docker image?
     An immutable template made of filesystem layers and image metadata used to create
     containers.
     103. What is a Docker container?
     An isolated process or group of processes running from an image with configured
     namespaces, cgroups and filesystem isolation.
     104. What is the difference between an image and a container?
     An image is the packaged template; a container is a running or stopped instance of that
     image.
     105. Explain Docker architecture.
     Docker CLI communicates with Docker Engine API, which coordinates image management,
     container creation and runtime operations.
     106. What is containerd?
     A container runtime responsible for image transfer, storage, container lifecycle and execution
     management.
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 117 / 922

12/15/26, 6:48 PM                                                Interview Preparation Plan




     107. What is runc?
     A low-level OCI runtime that creates and runs containers according to the OCI runtime
     specification.
     108. What is OCI?
     Open Container Initiative defines standards for container images and runtimes.
     109. What are Docker layers?
     Image filesystem changes are stored in layers, allowing image sharing and caching.
     110. What is OverlayFS?
     A union filesystem that combines lower read-only image layers with an upper writable
     container layer.
     111. What is a multi-stage Docker build?
     A build technique using multiple stages so build dependencies can be excluded from the
     final runtime image.
     112. CMD vs ENTRYPOINT?
     ENTRYPOINT defines the main executable; CMD provides default arguments or a default
     command.
     113. COPY vs ADD?
     COPY copies files; ADD also supports certain additional operations such as local archive
     extraction and remote URL sources.
     114. What is Docker networking?
     Docker networking connects containers through bridge, host, overlay and other supported
     network drivers.
     115. What is a Docker bridge network?
     A software bridge connecting containers on a host with network isolation and NAT where
     configured.
     116. What is host networking?

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 118 / 922

12/15/26, 6:48 PM                                                Interview Preparation Plan



     The container shares the host network namespace, eliminating normal container network
     isolation.
     117. What are Docker volumes?
     Persistent storage mechanisms managed by Docker and independent of a container's
     writable layer.
     118. How do you reduce Docker image size?
     Use multi-stage builds, minimal base images, fewer layers, .dockerignore and removal of
     unnecessary build dependencies.
     119. How do you scan Docker images?
     Use tools such as Trivy, Grype or cloud registry vulnerability scanning.
     120. What is a rootless container?
     A container runtime configuration that runs without requiring a privileged root daemon or
     root user for normal container execution.
     121. What is a container namespace?
     A Linux isolation mechanism that provides separate views of processes, networking, mounts
     and other resources.
     122. What is a container cgroup?
     A Linux control group used to limit and account for CPU, memory, I/O and other resources.
     123. Why does a container exit immediately?
     Its main process has terminated, crashed or completed. Containers generally remain alive
     only while their main process runs.
     124. How do you troubleshoot Docker disk exhaustion?
     Inspect docker system df , image/container usage, volumes, logs and overlay storage;
     clean up only verified unused resources.
     125. Why should containers not run as root?
     Running as non-root reduces the impact of application compromise and limits privileges
     within the container.
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 119 / 922

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Part 6 – Kubernetes Architecture and Lifecycle
     Questions 126–[REDACTED PHONE]. What is Kubernetes?
     A declarative container orchestration platform that manages deployment, scheduling, scaling
     and recovery of workloads.
     127. What are Kubernetes control-plane components?
     API Server, etcd, Scheduler, Controller Manager and optionally Cloud Controller Manager.
     128. What is kube-apiserver?
     The Kubernetes API entry point that handles authentication, authorization, admission and API
     object persistence.
     129. What is etcd?
     A distributed, strongly consistent key-value store holding Kubernetes cluster state.
     130. What is the Raft algorithm?
     A consensus algorithm that elects a leader and replicates committed state across cluster
     members using majority quorum.
     131. What is kube-scheduler?
     The component that selects nodes for unscheduled Pods based on resource availability and
     scheduling constraints.
     132. What is kube-controller-manager?
     Runs controllers that continuously reconcile observed state with desired state.
     133. What is a reconciliation loop?
     A repeated process of observing actual state, comparing it with desired state and making
     corrective changes.
     134. What is kubelet?
     The node agent responsible for ensuring assigned Pods and containers are running as
     specified.
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 120 / 922

12/15/26, 6:48 PM                                                Interview Preparation Plan



     135. What is CRI?
     Container Runtime Interface, the interface between kubelet and the container runtime.
     136. What is CNI?
     Container Network Interface, a standard for configuring container network connectivity.
     137. What is CSI?
     Container Storage Interface, a standard for connecting Kubernetes to storage systems.
     138. What happens when you execute kubectl apply -f pod.yaml ?
     The request reaches the API Server, passes authentication, authorization and admission, is
     stored in etcd, is observed by the scheduler, bound to a node and started by kubelet through
     the runtime and CNI.
     139. What happens when the scheduler goes down?
     Already scheduled workloads continue running, but new unscheduled Pods generally remain
     Pending until scheduling resumes.
     140. What happens when the API Server goes down?
     New API operations and control-plane reconciliation are disrupted. Existing containers
     generally continue running, but management and state changes are affected.
     141. What happens when etcd loses quorum?
     The cluster cannot commit normal etcd writes, so control-plane operations requiring
     persistence are severely impaired. Existing workloads may continue running.
     142. What happens when a worker node fails?
     Node controller detects the failure, Pods become unavailable, and workload controllers
     create replacement Pods where appropriate.
     143. What is a static Pod?
     A Pod managed directly by kubelet using local manifest files rather than a normal API-
     managed workload controller.
     144. What is a Pod sandbox?

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 121 / 922

12/15/26, 6:48 PM                                                Interview Preparation Plan



     The runtime environment created for a Pod, including its shared namespaces and network
     configuration.
     145. What is a pause container?
     A sandbox container commonly used to hold a Pod's shared namespaces so application
     containers can join them.
     146. What is a Kubernetes API resource?
     A typed object managed through the Kubernetes API, such as Pods, Services, Deployments
     and ConfigMaps.
     147. What is a CRD?
     CustomResourceDefinition extends the Kubernetes API with new resource types.
     148. What is a Kubernetes Operator?
     An application-specific controller that automates deployment and lifecycle management
     using custom resources and reconciliation loops.
     149. What is an API admission webhook?
     An external service invoked during API admission to mutate or validate API requests.
     150. What is the difference between declarative and imperative Kubernetes
     management?
     Declarative management specifies the desired state; imperative management specifies
     direct actions to perform.
     Part 7 – Kubernetes Workloads and Scheduling
     Questions 151–[REDACTED PHONE]. What is a Pod?
     The smallest Kubernetes deployable unit, containing one or more containers sharing network
     identity and potentially volumes.
     152. Deployment vs ReplicaSet?
     Deployment manages ReplicaSets and rollout history; ReplicaSet maintains a desired number
     of matching Pods.
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 122 / 922

12/15/26, 6:48 PM                                                Interview Preparation Plan




     153. Deployment vs StatefulSet?
     Deployment manages interchangeable application replicas; StatefulSet provides stable
     identities and storage associations for stateful workloads.
     154. What is a DaemonSet?
     Ensures that a Pod runs on each eligible node.
     155. What is a Job?
     Runs Pods until a specified task completes successfully or reaches configured failure
     conditions.
     156. What is a CronJob?
     Creates Jobs on a scheduled basis.
     157. What is a Sidecar container?
     A supporting container running alongside an application container in the same Pod.
     158. What is an init container?
     A container that must complete successfully before application containers start.
     159. What is a native sidecar?
     A restartable init container that can run alongside application containers, with lifecycle
     behaviour managed by kubelet.
     160. What is a readiness probe?
     Determines whether a container is ready to receive traffic.
     161. What is a liveness probe?
     Determines whether a container is unhealthy and should be restarted.
     162. What is a startup probe?
     Protects slow-starting applications by delaying liveness and readiness checks until startup
     succeeds.
     163. What is OOMKilled?

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 123 / 922

12/15/26, 6:48 PM                                                Interview Preparation Plan



     The container was terminated because memory usage exceeded an enforced memory
     boundary or system memory pressure triggered an OOM action.
     164. What is CrashLoopBackOff?
     A container repeatedly crashes and Kubernetes increases the delay between restart
     attempts.
     165. What is ImagePullBackOff?
     Kubernetes cannot pull the requested container image and is retrying with backoff.
     166. What is Pending state?
     The Pod has not yet been scheduled or fully started. Inspect scheduling events, volumes and
     resource constraints.
     167. What is node affinity?
     A scheduling rule that attracts or restricts Pods to nodes with matching labels.
     168. What is Pod anti-affinity?
     A rule that prevents or discourages Pods from scheduling near other matching Pods.
     169. What are taints and tolerations?
     Taints repel Pods from nodes; tolerations allow matching Pods to schedule onto tainted
     nodes.
     170. What is topology spread constraint?
     A scheduling mechanism that distributes Pods across failure domains such as zones or
     nodes.
     171. What are CPU requests and limits?
     Requests influence scheduling and resource reservation; limits define an upper bound
     enforced by the container runtime/kernel.
     172. What are Kubernetes QoS classes?
     Guaranteed, Burstable and BestEffort, determined by container CPU and memory requests
     and limits.

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 124 / 922

12/15/26, 6:48 PM                                                Interview Preparation Plan



     173. What is HPA?
     Horizontal Pod Autoscaler adjusts workload replica counts based on metrics.
     174. What is VPA?
     Vertical Pod Autoscaler recommends or adjusts CPU and memory requests for containers.
     175. What is Karpenter?
     A Kubernetes node provisioning system that creates, consolidates and removes nodes based
     on workload requirements and configured constraints.
     Part 8 – Kubernetes Networking and kube-proxy
     Questions 176–[REDACTED PHONE]. What is kube-proxy?
     A node-level component that implements Kubernetes Service virtual IP forwarding to
     backend endpoints.
     177. How does kube-proxy work?
     It watches Service and EndpointSlice objects and programs a node networking dataplane to
     select and forward traffic to backend Pods.
     178. What is kube-proxy iptables mode?
     It uses Linux iptables rules to perform Service traffic selection and NAT.
     179. What is kube-proxy IPVS mode?
     It uses Linux IP Virtual Server for kernel-level virtual service load balancing.
     180. What is kube-proxy nftables mode?
     It uses nftables to implement Service proxy rules on supported Kubernetes and Linux
     versions.
     181. What happens if kube-proxy stops?
     Existing rules can continue working, but Service and endpoint changes may not propagate
     correctly.
     182. Can Kubernetes work without kube-proxy?
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 125 / 922

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Yes. Alternative networking dataplanes, such as Cilium, can implement Service routing.
     183. What is eBPF?
     A technology allowing verified programs to execute in the Linux kernel for networking,
     observability and security.
     184. How does Pod-to-Pod communication work?
     CNI provides Pod network interfaces and IP connectivity, allowing Pods to communicate
     across nodes according to the cluster networking model.
     185. How does Pod-to-Service communication work?
     The Pod sends traffic to a Service IP, which the networking dataplane forwards to a selected
     backend endpoint.
     186. What is ClusterIP?
     The default Service type providing a virtual IP reachable inside the cluster.
     187. What is NodePort?
     A Service type exposing a port on eligible cluster nodes and forwarding traffic to Service
     backends.
     188. What is LoadBalancer Service?
     A Service type that requests an external or internal load balancer through a supporting cloud
     provider or implementation.
     189. What is ExternalName?
     A Service type that maps a Kubernetes DNS name to an external DNS hostname through a
     CNAME record.
     190. What is CoreDNS?
     A DNS server commonly deployed in Kubernetes to resolve service names and forward
     external queries.
     191. What is EndpointSlice?
     A scalable API representation of Service backend endpoints.

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 126 / 922

12/15/26, 6:48 PM                                                Interview Preparation Plan



     192. What is NetworkPolicy?
     An API resource defining allowed ingress and egress traffic for selected Pods, provided the
     network plugin enforces it.
     193. What is Pod IP?
     The IP assigned to a Pod's network namespace.
     194. What is Service IP?
     A virtual IP representing a Kubernetes Service, implemented by the network dataplane.
     195. What is hairpin traffic?
     Traffic from a Pod to a Service that ultimately routes back to the same Pod.
     196. What is conntrack?
     Linux connection tracking maintains information about network flows and their connection
     states.
     197. What is CNI IP exhaustion?
     The network plugin cannot allocate additional Pod IPs due to exhausted available address
     space or allocation limits.
     198. How do you troubleshoot Pod DNS failures?
     Inspect CoreDNS health, Pod resolver configuration, DNS queries, NetworkPolicy, CNI
     connectivity and upstream DNS.
     199. How do you troubleshoot cross-node Pod connectivity?
     Check routes, CNI agents, security groups, firewall policies, MTU, packet drops, conntrack
     and node health.
     200. What is Cilium?
     A Kubernetes networking, observability and security platform using eBPF for capabilities
     such as networking, load balancing and policy enforcement.



https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 127 / 922

12/15/26, 6:48 PM                                                Interview Preparation Plan



     Part 9 – Kubernetes Storage and Cluster Operations
     Questions 201–[REDACTED PHONE]. What is a PersistentVolume?
     A cluster storage resource representing provisioned persistent storage.
     202. What is a PersistentVolumeClaim?
     A workload's request for storage with specified capacity and access requirements.
     203. What is StorageClass?
     Defines storage provisioning parameters and provisioner configuration for dynamic volume
     creation.
     204. What is dynamic provisioning?
     Automatically creating storage volumes when a matching PVC is requested.
     205. What is static provisioning?
     Administrators manually create PV resources before workloads claim them.
     206. What are access modes?
     They describe how a volume can be mounted: ReadWriteOnce, ReadOnlyMany,
     ReadWriteMany and ReadWriteOncePod, subject to driver support.
     207. What is reclaim policy?
     Defines what happens to a PV after its PVC is deleted: Retain, Delete or Recycle, with
     Recycle deprecated.
     208. What is a CSI driver?
     A plugin implementing storage operations such as volume provisioning, attachment,
     mounting and deletion.
     209. What is volume attachment?
     The process of making a storage device available to a particular node before mounting it into
     a Pod.
     210. What is the difference between EBS and EFS?
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 128 / 922

12/15/26, 6:48 PM                                                Interview Preparation Plan



     EBS provides block storage volumes; EFS provides managed shared NFS file storage.
     211. Can multiple Pods mount the same EBS volume?
     It depends on the volume type, CSI driver and access mode. Standard EBS volumes
     generally support single-node attachment rather than simultaneous multi-node
     ReadWriteMany access.
     212. What is a volume snapshot?
     A point-in-time storage copy used for recovery, cloning or backup workflows.
     213. What is volume expansion?
     Increasing the capacity of a supported PVC and underlying storage volume.
     214. What is a headless Service?
     A Service with clusterIP: None , allowing DNS to return individual Pod endpoint
     addresses rather than a virtual ClusterIP.
     215. How do you perform a Kubernetes cluster upgrade?
     Review compatibility and deprecated APIs, upgrade control plane, upgrade node pools
     gradually, validate workloads and verify add-on compatibility.
     216. What is cordon?
     Marks a node unschedulable for new Pods without evicting existing Pods.
     217. What is drain?
     Evicts eligible Pods from a node to prepare for maintenance, respecting disruption
     constraints where possible.
     218. What is PodDisruptionBudget?
     Defines minimum available or maximum unavailable Pods during supported voluntary
     disruptions.
     219. What is a node lease?
     A lightweight API object used by kubelet to report node heartbeat information.
     220. What is node pressure?
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 129 / 922

12/15/26, 6:48 PM                                                Interview Preparation Plan



     A condition where a node experiences resource pressure such as memory, disk or PID
     exhaustion.
     221. How do you recover a failed etcd cluster?
     Restore a validated snapshot or perform supported member recovery procedures, ensuring
     cluster membership, certificates, data consistency and API Server configuration are correct.
     222. How do you back up etcd?
     Use the etcd snapshot mechanism with appropriate credentials, secure storage and regular
     restore testing.
     223. What is cluster autoscaling?
     Automatically adjusting node capacity based on workload scheduling demand and supported
     scaling policies.
     224. How do you manage Kubernetes multi-tenancy?
     Use namespaces, RBAC, resource quotas, network policies, Pod Security Admission,
     workload identity and admission policies.
     225. What is cluster federation?
     Coordinating workloads and resources across multiple Kubernetes clusters through
     federation-style systems or higher-level multi-cluster platforms.
     Part 10 – Kubernetes Security, Secrets and RBAC
     Questions 226–[REDACTED PHONE]. What is Kubernetes RBAC?
     A permission model that grants users and service accounts access to API resources through
     roles and bindings.
     227. Role vs ClusterRole?
     Role is namespace-scoped; ClusterRole can grant cluster-level permissions or be reused
     through namespace-scoped bindings.
     228. RoleBinding vs ClusterRoleBinding?


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 130 / 922

12/15/26, 6:48 PM                                                Interview Preparation Plan



     RoleBinding grants permissions within a namespace; ClusterRoleBinding grants permissions
     at cluster scope.
     229. What is a ServiceAccount?
     An identity used by Pods and workloads to authenticate with the Kubernetes API.
     230. What is least privilege?
     Granting only the minimum permissions required for a user or workload to perform its task.
     231. How do you debug an RBAC failure?
     Use kubectl auth can-i , inspect RoleBindings and ClusterRoleBindings, and verify the
     authenticated identity and groups.
     232. What is a Kubernetes Secret?
     An API object for storing sensitive configuration such as credentials, certificates and tokens.
     233. Are Kubernetes Secrets encrypted by default?
     Do not assume so. Base64 is encoding, not encryption. Verify API Server encryption at rest
     and managed-cluster configuration.
     234. What is encryption at rest?
     Protecting stored data through encryption, such as encrypting Kubernetes Secret values in
     etcd.
     235. What is encryption in transit?
     Protecting network communications through protocols such as TLS.
     236. What is envelope encryption?
     A data encryption key encrypts the actual data, while a key encryption key protects the data
     encryption key.
     237. What is AWS KMS?
     AWS Key Management Service creates and manages cryptographic keys and integrates with
     services requiring encryption.
     238. What is GCP Cloud KMS?

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 131 / 922

12/15/26, 6:48 PM                                                Interview Preparation Plan



     Google Cloud's managed key management service for creating, controlling and using
     cryptographic keys.
     239. How do you encrypt Kubernetes Secrets in EKS?
     Use the documented EKS KMS encryption-at-rest capabilities, configure supported key
     management and verify encryption coverage and migration requirements.
     240. How do you protect GKE secrets?
     Use GKE's documented Secret encryption capabilities, Cloud KMS where supported, IAM
     restrictions, Workload Identity and external secret management.
     241. What is HashiCorp Vault?
     A secrets management platform providing secret storage, dynamic credentials, encryption
     services and access control.
     242. What is External Secrets Operator?
     A Kubernetes controller that retrieves external secret-store values and synchronises them
     into Kubernetes Secret resources.
     243. What is Secrets Store CSI Driver?
     A driver that mounts external secrets into Pods through CSI volumes, with optional
     synchronisation into Kubernetes Secret resources.
     244. What is SOPS?
     A tool for encrypting structured configuration files using supported key management
     systems or age.
     245. What is OPA?
     Open Policy Agent is a general-purpose policy engine using Rego to make policy decisions.
     246. What is Gatekeeper?
     A Kubernetes admission policy system built around OPA for enforcing cluster configuration
     policies.
     247. What is Kyverno?


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 132 / 922

12/15/26, 6:48 PM                                                Interview Preparation Plan



     A Kubernetes-native policy engine that supports validation, mutation, generation and image
     verification.
     248. What is Pod Security Admission?
     A built-in Kubernetes admission mechanism enforcing Privileged, Baseline and Restricted
     Pod Security Standards.
     249. What are Linux capabilities?
     Fine-grained privileges that split traditional root permissions, allowing containers to receive
     only the capabilities they require.
     250. How do you harden a Kubernetes Pod?
     Run as non-root, drop capabilities, use seccomp, disable privilege escalation, restrict host
     namespaces, use read-only filesystems and enforce resource limits.

     Part 11 – Ingress, Gateway API and Service Mesh
     Questions 251–[REDACTED PHONE]. What is Kubernetes Ingress?
     An API resource describing HTTP/HTTPS routing rules into Kubernetes Services.
     252. What is an Ingress Controller?
     A component that watches Ingress resources and implements their routing rules.
     253. What is Gateway API?
     An extensible Kubernetes API for modelling gateways, listeners, routing and infrastructure
     ownership.
     254. What is GatewayClass?
     Defines a class of Gateway implementations.
     255. What is a Gateway?
     Represents a traffic entry point with listeners, addresses and implementation configuration.
     256. What is HTTPRoute?
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 133 / 922

12/15/26, 6:48 PM                                                Interview Preparation Plan



     Defines HTTP routing rules using hostname, path, header and related matching criteria.
     257. What is the difference between Gateway API and API Gateway?
     Gateway API is a Kubernetes traffic-management API; an API Gateway is a broader
     architectural component that can provide authentication, rate limiting, quotas and API
     management.
     258. What is L4 load balancing?
     Transport-layer forwarding using protocols such as TCP or UDP.
     259. What is L7 load balancing?
     Application-layer routing using HTTP information such as paths, hostnames and headers.
     260. What is an AWS ALB?
     A Layer 7 load balancer supporting HTTP/HTTPS routing and application-aware features.
     261. What is an AWS NLB?
     A Layer 4 load balancer supporting high-performance TCP, UDP and TLS connection
     handling.
     262. What is a service mesh?
     An infrastructure layer that manages service-to-service communication, security, traffic
     policies and observability.
     263. What is Istio?
     A service mesh providing traffic management, workload security, mTLS, policy enforcement
     and telemetry integration.
     264. What is Envoy?
     A high-performance proxy commonly used as a data-plane proxy in service meshes and
     gateways.
     265. What is Istiod?
     Istio's control-plane component responsible for service discovery, configuration distribution
     and certificate-related control-plane functions.

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 134 / 922

12/15/26, 6:48 PM                                                Interview Preparation Plan



     266. What is mTLS in Istio?
     Mutual certificate-based authentication between participating workloads, often combined
     with authorisation policies.
     267. What is a VirtualService?
     An Istio resource defining routing rules for traffic to services.
     268. What is a DestinationRule?
     An Istio resource defining policies applied to traffic destinations, such as connection pools
     and subsets.
     269. What is a PeerAuthentication policy?
     An Istio resource controlling the mTLS mode accepted by workloads.
     270. What is a canary deployment?
     Gradually exposing a new version to a small percentage of traffic before expanding the
     rollout.
     271. What is blue-green deployment?
     Maintaining separate old and new environments and switching traffic after validating the new
     version.
     272. What is traffic mirroring?
     Copying production requests to another backend for testing without using its response for
     the actual client request.