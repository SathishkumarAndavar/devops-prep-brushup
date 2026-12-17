# Hands-on drills and runbook templates

These exercises use read-only inspection commands. Run Kubernetes commands only against a cluster you are authorized to inspect. Replace example names and endpoints with values from a lab environment; do not paste secrets or customer data into notes.

## Common drill path

```mermaid
flowchart TD
    SYMPTOM[State the user-visible symptom and scope] --> TIME[Set the time window, compare healthy and failing cases]
    TIME --> CHANGE[Check deploy, config, certificate, quota, and provider events]
    CHANGE --> LAYER{Choose the nearest failing layer}
    LAYER -->|Host/process| HOST[CPU, memory, disk, sockets, process logs]
    LAYER -->|Kubernetes| K8S[Events, scheduling, probes, endpoints, node capacity]
    LAYER -->|Network/TLS| NET[DNS, route, policy, TCP, certificate, HTTP status]
    LAYER -->|SLO/capacity| SRE[Good/bad events, burn, queue age, saturation]
    HOST --> TEST[Form one testable hypothesis]
    K8S --> TEST
    NET --> TEST
    SRE --> TEST
    TEST --> ACT[Choose one bounded, reversible action]
    ACT --> VERIFY[Verify customer SLI and dependency health]
    VERIFY -->|Not recovered| LAYER
    VERIFY -->|Recovered| RECORD[Record evidence, owner, and follow-up]
```

The command is a way to collect evidence, not a diagnosis by itself. Preserve timestamps and scope, redact credentials, and change one variable at a time so the before/after signal can confirm or reject the hypothesis.

## Drill 1: Linux process and resource triage

**Scenario:** an API host has rising latency, high CPU, and intermittent timeouts.

```bash
uptime
top
ps -eo pid,ppid,stat,%cpu,%mem,cmd --sort=-%cpu | head -20
free -h
vmstat 1 5
ss -s
journalctl -p warning --since "30 minutes ago"
```

**Explain:** whether CPU is busy or waiting, whether memory pressure or swap is present, which process/thread dominates, whether sockets or retransmits suggest network pressure, and which timestamped logs support the hypothesis. Do not infer a memory leak from one snapshot.

## Drill 2: Kubernetes rollout diagnosis

**Scenario:** a Deployment has available replicas below its desired count.

```bash
kubectl rollout status deployment/<name> --timeout=30s
kubectl describe deployment/<name>
kubectl get pods -o wide
kubectl get events --sort-by=.lastTimestamp
kubectl describe pod/<pod-name>
kubectl logs pod/<pod-name> --all-containers
kubectl logs pod/<pod-name> --all-containers --previous
kubectl get endpointslices
```

**Explain:** separate admission/image errors, scheduling constraints, startup failure, readiness failure, and service routing. State what evidence would justify a rollback and how you would verify recovery from the user's perspective.

## Drill 3: DNS, TLS, and HTTP path

**Scenario:** one region cannot reach an HTTPS endpoint.

```bash
dig +short <hostname>
curl -v --connect-timeout 5 https://<hostname>/health
openssl s_client -connect <hostname>:443 -servername <hostname> -showcerts
```

**Explain:** compare resolver answers with a known-good region, identify connection versus certificate versus HTTP failure, inspect certificate subject/chain/expiry, and continue through load balancer, gateway, service endpoints, and application logs. Redact tokens and private host details from shared output.

## Drill 4: SLO and error-budget calculation

Use a request-based success target of 99.9% for a sample of 1,000,000 eligible requests.

1. Calculate the unsuccessful request budget: 0.1% × 1,000,000 = 1,000.
2. Decide which status codes and request classes count as eligible.
3. Compare the observed error rate and burn rate over fast and slow windows.
4. Explain whether a release should proceed, pause, or use a smaller canary.

The exercise is only meaningful when the SLI boundary, time window, and exclusions are explicit.

## Drill 5: Capacity and queue behavior

For a consumer group, write down arrival rate, processing rate per replica, partition count, oldest-message age, and downstream request budget. Estimate replicas, then explain why scaling beyond useful partitions or dependency capacity might make the incident worse. Use the [capacity Q171–Q180 set](../read.html?path=archive/supplemental-practice/16-capacity-reliability-leadership/02-autoscaling-overload-q171-q180.md) for a worked discussion.

## Incident runbook template

```text
Service / incident ID:
Incident lead / technical lead / communications:
Start time and current status:
Customer impact and affected scope:
SLI/SLO signal and dashboard:
Recent changes or provider events:
Current evidence (timestamped):
Working hypothesis and how it will be tested:
Mitigation, expected effect, and rollback:
Verification signal and observation period:
Next update time and audience:
Resolution time:
Follow-up action, owner, due date:
```

Use the runbook to communicate facts and next actions. Keep hypotheses clearly labelled until evidence supports them. For a full incident flow, see [observability and SRE](../read.html?path=guides/07-observability-sre.md) and the [production incident diagram](../read.html?path=resources/diagrams/production-request-path.md).

## Evidence ladder

```mermaid
flowchart TD
    C[Customer and SLI impact] --> T[Timestamp and scope]
    T --> E[Change, configuration, and dependency timeline]
    E --> H[Hypothesis]
    H --> X[Small test or reversible mitigation]
    X --> V[User-facing verification]
    V --> R[Rollback or restoration]
    R --> P[Post-incident evidence and prevention]
```

Before a drill is complete, say out loud:

1. What is the first customer-visible signal?
2. Which evidence separates this hypothesis from alternatives?
3. What reversible action reduces impact with the least collateral risk?
4. What signal proves the mitigation worked?
5. What remains to be repaired or prevented after the immediate recovery?

## Interviewer-led live troubleshooting prompts

For each prompt, speak in this order: user impact, safe checks, one hypothesis, reversible action, verification, and follow-up prevention.

1. **A Linux host is slow, but CPU is only 30%. What evidence do you collect before restarting anything?**

   Check load average against CPU count, memory pressure and swap, I/O wait/latency, disk space/inodes, blocked tasks, process/thread limits, and network retransmits. Compare a time window with a healthy host and inspect recent deploys. Restart only when impact and evidence support it; otherwise it can erase the signal or worsen recovery.

2. **A Kubernetes service returns 502 after a successful deployment. How do you narrow the fault quickly?**

   Identify which hop generated the status, then check ingress/gateway route, Service endpoints, Pod readiness, port/protocol, NetworkPolicy, and application logs/traces. Compare old/new replica health and rollout events. Restore traffic to known-good capacity if users are impacted, then test the exact failing request path.

3. **A database connection pool is exhausted after horizontal Pod scaling. What are your immediate and lasting fixes?**

   Calculate total possible connections across replicas and compare with database safe capacity. Check leaks, queue wait, query duration, retries, and connection churn. Stabilize with bounded concurrency and backpressure; then tune pool sizes, add a suitable pooler, optimize slow queries, or scale the database based on measured limits. Avoid adding replicas that multiply connections without a cap.

4. **A DNS change appears not to have taken effect. What do you tell the interviewer and what do you check?**

   Explain that resolver caching follows TTL and client/application caches may persist independently. Compare authoritative and recursive answers, record type, TTL, delegation, split-horizon views, and client resolver. Verify endpoint health separately; DNS propagation does not establish load-balancer or application health.

## Quick self-check

<details>
<summary>A runbook says “restart the service” but gives no verification step. What is missing?</summary>

It needs a customer-impact signal and scope, evidence to collect first, the restart's expected effect and risk, authorization/owner, rollback or escalation criteria, and a time-bounded verification period. Define what healthy looks like (for example, success rate and latency) and what to do if it does not recover.

</details>
