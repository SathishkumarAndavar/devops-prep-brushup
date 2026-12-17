# Public Resources

**Source:** Interview Preparation Plan.pdf, pages 101-104. Original question numbering, answers, examples and ordering are retained. The supplied edition and its visual links are documented in the companion section below.

**Study companion:** Follow the [curated preparation route](../../read.html?path=guides/README.md) to connect these resources to focused study and practice.

## Visual companion

> These images come from the supplied 775-page PDF. Their physical page numbers are separate from the historical 922-page edition cited in the source note above. See the [complete visual index](../../read.html?path=resources/source-materials/visuals/README.md) and the [editable supplemental flows](../../read.html?path=resources/diagrams/README.md).

No directly matched diagram is embedded for this topic in the supplied PDF. Use the visual index to browse adjacent topics; do not treat a general architecture picture as topic-specific evidence.

### Supplemental quick glance: use a source well

```mermaid
flowchart LR
    TOPIC[Study topic] --> SOURCE[Historical question bank]
    TOPIC --> GUIDE[Curated explanation]
    GUIDE --> DOCS[Official product documentation]
    GUIDE --> DIAGRAM[Diagram and failure flow]
    SOURCE --> PRACTICE[Answer aloud]
    DOCS --> PRACTICE
    DIAGRAM --> PRACTICE
    PRACTICE --> GAP[Record one gap and revisit]
```

Use historical material for interview scope, curated notes for a readable explanation, and official documentation when a provider detail can change. The [preparation curriculum](../../read.html?path=guides/README.md) is the guided route through those sources.


## Original PDF page 101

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

## Original PDF page 102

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

## Original PDF page 103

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

## Original PDF page 104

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

