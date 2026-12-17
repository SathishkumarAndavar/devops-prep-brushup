# Batch Coverage and Progress

**Source:** Interview Preparation Plan.pdf, pages 705-713. Original question numbering, answers, examples, code and order are retained. The supplied edition and its visual links are documented in the companion section below.

**Study companion:** Use the [curriculum map](../../read.html?path=guides/README.md) to turn coverage gaps into a short, evidence-based review plan.

## Visual companion

> These images come from the supplied 775-page PDF. Their physical page numbers are separate from the historical 922-page edition cited in the source note above. See the [complete visual index](../../read.html?path=resources/source-materials/visuals/README.md) and the [editable supplemental flows](../../read.html?path=resources/diagrams/README.md).

> **Supplemental platform follow-up:** the [node selection, GKE Autopilot, GCS, EKS, Redis, and PDB guide](../../read.html?path=guides/13-node-selection-storage-cache.md) adds practical explanations and interview Q&A. These additions do not change the historical question numbering below.

No directly matched diagram is embedded for this topic in the supplied PDF. Use the visual index to browse adjacent topics; do not treat a general architecture picture as topic-specific evidence.

### Supplemental quick glance: keep source and practice sets distinct

```mermaid
flowchart LR
    PDF[Historical source PDF] --> EXTRACT[Phase folders preserve source scope and numbering]
    EXTRACT --> AUDIT[Source archive supports audit and page lookup]
    PRACTICE[Reconstructed question sets] --> SUPP[Supplemental practice folder]
    EXTRACT -. guides but does not become .-> PRACTICE
    CURRICULUM[Curated study guides] --> BOTH[Link to source and supplemental practice]
    AUDIT --> BOTH
    SUPP --> BOTH
```

The [supplemental practice index](../../read.html?path=archive/supplemental-practice/README.md) contains the reconstructed capacity and resume sets. Historical question numbering remains unchanged.


## Original PDF page 705

12/15/26, 6:48 PM                                                Interview Preparation Plan



        1. What is a service mesh?
        2. Istio architecture and components.
        3. Istiod and Envoy sidecars.
        4. Control plane vs data plane.
        5. Sidecar injection.
        6. Mutual TLS (mTLS).
        7. Traffic splitting and canary deployments.
        8. Circuit breaking.
        9. Retries and timeouts.
      10. Service-to-service communication.
      11. Ingress Gateway and egress traffic.
      12. Ambient mesh architecture.
      13. Service mesh observability.
      14. Troubleshooting service-to-service connectivity.
     However, for a Lead/Principal DevOps interview, I recommend deeper preparation. These
     additional areas deserve dedicated questions:
           Istio vs Linkerd vs Consul.
           Sidecar vs ambient mesh.
           Istio VirtualService, DestinationRule and Gateway.
           AuthorizationPolicy and PeerAuthentication.
           Envoy filters and xDS.
           Multi-cluster Istio.
           East-west gateways.
           Service mesh performance overhead.
           mTLS certificate rotation.
           Service mesh troubleshooting in EKS/GKE.
           Istio with Argo CD and Helm.
           Production service mesh architecture for 1,000+ microservices.
     I can prepare a dedicated 50-question Service Mesh interview pack (Istio, Envoy, Linkerd
     and Consul) with architecture diagrams, YAML manifests, commands and production
     troubleshooting scenarios.
     You said:
                                                                                              AI related also added?



https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 706

12/15/26, 6:48 PM                                                    Interview Preparation Plan



     ChatGPT said:
     Yes, AI-related topics were included to some extent, but AI/ML and AI infrastructure were
     not covered as a dedicated interview section in the 550-question DevOps/SRE preparation
     series.
     The existing batches primarily covered traditional DevOps, SRE, cloud infrastructure,
     Kubernetes, CI/CD, observability, databases and architecture.
     For a Lead/Principal DevOps/SRE role, I recommend adding a dedicated AI/ML + MLOps +
     LLM Infrastructure interview pack.
     Proposed AI/ML interview pack — 50 questions
     Area                                     Topics
     1. AI/ML fundamentals                    AI vs ML vs DL, supervised/unsupervised learning, neural networks,
                                              transformers
     2. LLM fundamentals                      Tokens, embeddings, attention, context windows, inference, fine-tuning
     3. RAG architecture                      Vector databases, chunking, retrieval, reranking, hallucination reduction
     4. MLOps                                 ML pipelines, experiment tracking, model registry, model deployment,
                                              model versioning
     5. Kubernetes AI                         GPU scheduling, NVIDIA GPU Operator, GPU sharing, KServe, Ray
     infrastructure
     6. LLM serving              vLLM, TensorRT-LLM, batching, KV cache, quantization
     7. AI observability         Token usage, inference latency, GPU utilization, model quality, tracing
     8. AI security              Prompt injection, model security, secrets, data privacy, access control
     9. Agentic AI               Agents vs LLMs, tool calling, MCP, orchestration, multi-agent systems
     10. Production architecture Scalable AI platforms, multi-tenant GPU infrastructure, cost optimization,
                                 reliability

     Recommended additional preparation
        AI/ML + MLOps                                                                                     50 questions
        ML lifecycle, model deployment and production pipelines.

        LLM + RAG + Agentic AI                                                                            50 questions

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 707

12/15/26, 6:48 PM                                                     Interview Preparation Plan



        LLM architecture, vector search, RAG, agents and MCP.

        AI Infrastructure + GPU Platform Engineering                                                      50 questions
        Kubernetes GPU orchestration, distributed inference, scaling and reliability.

     My recommendation: Add these 150 questions to your existing 550-question preparation.
     This will bring your preparation to 700 questions, covering traditional SRE/DevOps as well as
     modern AI platform engineering.
     I'll keep the answers at Lead/Principal Engineer level, with architecture diagrams, Kubernetes
     YAML, Terraform, Python examples, commands and real production troubleshooting
     scenarios.
     You said:
                                                    Lead / Principal Site Reliability (DevOps) Engineer (INPD)
                                                    Apply
                                                    locations
                                                    Singapore
                                                    time type
                                                    Full time
                                                    posted on
                                                    Posted 26 Days Ago
                                                    job requisition id
                                                    1039580
                                                    Job Description:
                                                    Rakuten Group, Inc. is a global leader in internet services and has
                                                    a diverse ecosystem spanning across e-commerce, fintech,
                                                    communications and more serving approximately 1.8 billion
                                                    members worldwide. Founded in Tokyo in 1997, the Group
                                                    operates in over 30 countries and regions with more than 30,000
                                                    employees.
                                                    Based in Singapore's Central Business District, Rakuten Asia Pte.
                                                    Ltd. serves as the regional headquarters for Asia, driving value
                                                    through areas such as advertising product development, product
                                                    strategy, and data management to support Rakuten Group's
                                                    global ecosystem. Learn more at:
                                                    https://global.rakuten.com/corp/


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 708

12/15/26, 6:48 PM                                                     Interview Preparation Plan



                                                    Our Incentive Platform Department (INPD) drives Rakuten's core
                                                    loyalty and coupon product strategy, executes product
                                                    development, and ensures successful implementation. We
                                                    empower Rakuten's ecosystem by creating highly scalable and
                                                    resilient platforms that prioritize our customers. The Coupon
                                                    Platform Section is specifically responsible for developing and
                                                    operating Rakuten Coupon Platform, handling massive real-time
                                                    traffic daily. We contribute directly to Rakuten's growth and user
                                                    experience by delivering seamless, impactful solutions.

                                                    We are seeking a Senior Site Reliability Engineer to serve as a key
                                                    technical leader within our organization. You will be the architect
                                                    of our platform’s reliability, partnering with engineering
                                                    leadership to bridge the gap between rapid feature delivery and
                                                    bulletproof system stability.

                                                    Main Responsibilities:
                                                    Lead the architectural design and evolution of Coupon Platform
                                                    infrastructure.
                                                    Ensure systems are highly available, resilient, and scalable to
                                                    support extreme traffic spikes during peak promotional seasons.
                                                    Act as the primary technical authority. Drive the adoption of
                                                    emerging technologies (e.g., Service Mesh, GitOps, AI-driven
                                                    operations) to maintain competitive advantage.
                                                    Define and own the Service Level Objectives (SLOs) and Error
                                                    Budgets for the entire platform.
                                                    Lead advanced capacity forecasting and cost optimization
                                                    strategies, ensuring cloud/infrastructure spending is aligned with
                                                    business growth and ROI.

                                                    Required Qualifications:
                                                    10+ years of experience in SRE or Systems Engineering, with at
                                                    least 5+ years in a lead or principal role managing large-scale,
                                                    mission-critical distributed systems.
                                                    Demonstrated success in architecting and migrating large-scale
                                                    platforms (e.g., transition to microservices, cloud migration, or
                                                    major infrastructure re-platforming).
                                                    Deep expertise in distributed systems design, performance
                                                    analysis, and troubleshooting of complex inter-service
                                                    dependencies.
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 709

12/15/26, 6:48 PM                                                        Interview Preparation Plan



                                                    Strong ability to lead cross-team initiatives, drive consensus, and
                                                    manage technical debt in high-pressure environments.
                                                    Exceptional stakeholder management skills; ability to translate
                                                    complex technical challenges into business risks and
                                                    opportunities for senior leadership.
                                                    Expert-level proficiency in the following domains:Languages:
                                                    Java, Kotlin, and at least one scripting language
                                                    (Python/Go).Orchestration/Cloud: Advanced Kubernetes (K8s)
                                                    internals, Istio/Service Mesh, and GCP/Private Cloud
                                                    architecture.Data/Storage: Experience in high-throughput, low-
                                                    latency data stores (Cassandra, Redis, MySQL).Observability:
                                                    Ability to design comprehensive observability frameworks
                                                    (Prometheus, Grafana, ELK, OpenSearch).
                                                    IaC/Automation: Terraform, Ansible, and the implementation of
                                                    GitOps workflows.
                                                    Proven ability to leverage AI/LLM-driven operations (AIOps) to
                                                    synthesize complex telemetry data, automate incident
                                                    remediation, and provide predictive insights for high-traffic
                                                    environments.
                                                    Rakuten is an equal opportunities employer and welcomes
                                                    applications regardless of sex, marital status, ethnic origin,
                                                    sexual orientation, religious belief, or age.
                                                    All these levels covered

     ChatGPT said:
     Almost all the major technical domains are covered in your 550-question preparation,
     but I would not say every requirement in the Rakuten job description is fully covered yet.
     I compared the job description for Lead / Principal Site Reliability (DevOps) Engineer –
     INPD, Singapore (Requisition 1039580) against the 10 batches.
     Here is the gap analysis.
     1. Rakuten job requirements vs preparation coverage
       Covered Partial Needs dedicated preparation
     Rakuten requirement                                         Existing preparation                 Coverage
     Advanced Kubernetes internals                               Batches 2, 3, 10                      Covered
     Istio / Service Mesh                                        Batch 3                               Partial

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 710

12/15/26, 6:48 PM                                                        Interview Preparation Plan




     GCP architecture                                            Batch 5, 10                          Covered
     Private Cloud architecture                                  Batch 5, 10                          Partial
     Distributed systems                                         Batch 9, 10                          Covered
     Java / Kotlin                                               Not a dedicated section              Needs preparation
     Python / Go                                                 Coding and scripting topics          Partial
     Cassandra                                                   Not deeply covered                   Needs preparation
     Redis                                                       Batch 9                              Covered
     MySQL                                                       Batch 9                              Covered
     Prometheus / Grafana                                        Batch 8                              Covered
     ELK / OpenSearch                                            Batch 8                              Covered
     Terraform                                                   Batches 5, 10                        Covered
     Ansible                                                     Mentioned, but not deeply covered    Partial
     GitOps                                                      Batch 7, 10                          Covered
     SLO / SLI / Error Budgets                                   Batch 8, 10                          Covered
     Capacity forecasting                                        Batch 10                             Partial
     Cost optimization                                           Batch 10                             Partial
     High-traffic architecture                                   Batches 3, 9, 10                     Covered
     Large-scale migration                                       Batch 10                             Partial
     Leadership / Stakeholder management                         Batch 10                             Partial
     AI / LLM-driven operations                                  Not deeply covered                   Needs preparation

     2. The most important gaps to close
     These are the areas I would prioritize specifically for this Rakuten role.
        Priority 1 — AI-driven SRE / AIOps
          High priority
               LLM-powered incident investigation.

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 711

12/15/26, 6:48 PM                                                Interview Preparation Plan



               Correlating logs, metrics and distributed traces.
               AI-based root cause analysis.
               Automated incident remediation with approval controls.
               Predictive anomaly detection and capacity forecasting.
               RAG-based SRE knowledge assistants.
               AI agents for Kubernetes troubleshooting.

        Priority 2 — Cassandra and distributed databases
          High priority
               Cassandra architecture and gossip protocol.
               Replication factor and consistency levels.
               Partition keys and data modeling.
               Compaction, tombstones and repair.
               Hot partitions and latency troubleshooting.
               Cassandra vs Redis vs MySQL.

        Priority 3 — Java / Kotlin production troubleshooting
          High priority
               JVM architecture and garbage collection.
               Heap, stack and memory troubleshooting.
               Thread dumps and deadlocks.
               CPU profiling and latency analysis.
               Connection pool exhaustion.
               Java/Kotlin microservice performance in Kubernetes.

        Priority 4 — Service Mesh deep dive
          Important
               Istio architecture and Envoy internals.
               xDS configuration.
               mTLS and authorization policies.
               Traffic management and canary releases.
               Multi-cluster service mesh.
               Production troubleshooting.

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 712

12/15/26, 6:48 PM                                                Interview Preparation Plan



        Priority 5 — Principal-level architecture and leadership
          Important
               Designing systems for extreme promotional traffic.
               Capacity modeling and load testing.
               Multi-region disaster recovery.
               Cloud and private cloud migration.
               Cost versus reliability trade-offs.
               Technical decision-making and stakeholder communication.
     3. Additional preparation I recommend
     I would add another 200 focused questions, rather than repeating the existing 550.
     Additional pack                                                                          Questions
     AI/LLM-driven SRE and AIOps                                                                     50
     Cassandra and distributed database engineering                                                  30
     Java/Kotlin and JVM production troubleshooting                                                  30
     Istio, Envoy and Service Mesh deep dive                                                         30
     Advanced Ansible and private cloud                                                              20
     Principal-level capacity, performance and leadership scenarios                                  40
     Total additional questions                                                                    [REDACTED PHONE]
        Total preparation target
        550 existing questions + 200 Rakuten-specific additional questions.

        The objective: Prepare to answer not just how to operate infrastructure, but how to
        architect, scale, troubleshoot and lead a mission-critical coupon platform.
     4. One important point about the interview
     For this position, expect architecture and production scenarios rather than only definitions.
     For example:
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 713

12/15/26, 6:48 PM                                                    Interview Preparation Plan



       1. Rakuten runs a major coupon campaign. Traffic increases 20x within minutes. How
          would you prevent the platform from collapsing?
       2. Redis latency suddenly increases. How would you identify whether the issue is Redis,
          Kubernetes, networking or application code?
       3. Cassandra experiences hot partitions. How would you investigate and fix the problem?
       4. Istio starts returning intermittent 503 responses between microservices. How would you
          debug it?
       5. How would you build an AI agent that correlates Prometheus metrics, OpenSearch logs
          and OpenTelemetry traces to identify root causes?
       6. How would you define SLOs for a coupon redemption transaction?
       7. How would you convince engineering leadership to prioritize reliability over feature
          delivery?
     My recommendation: Complete the existing preparation, then focus on the 200 additional
     questions above. The biggest areas to strengthen are AIOps, Cassandra, JVM
     troubleshooting, and deep Istio expertise. These are particularly important because they are
     explicitly called out in the job description.
     You said:
                                                    Cover few questions what all are not covered 100-200 questions
                                                    with answers like above

     ChatGPT said:
     Rakuten Lead / Principal SRE – Gap-Focused Interview Preparation
     We'll add 200 questions with detailed answers, specifically covering the areas that were
     missing or only partially covered in your original 550-question preparation.
     These are additional questions, not repetitions of the previous batches. The focus is on
     Rakuten's Coupon Platform: high-throughput transactions, extreme promotional traffic,
     distributed databases, JVM microservices, service mesh, AIOps and principal-level technical
     leadership.
     Additional 200-question structure
     Batch          Subject                                                                                Questions
     11             AI/LLM-driven SRE and AIOps                                                                1–[REDACTED PHONE]             Cassandra and distributed database engineering                                            41–75

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

