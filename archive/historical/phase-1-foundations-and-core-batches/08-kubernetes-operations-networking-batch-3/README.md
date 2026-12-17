# Kubernetes Operations and Networking — Batch 3

**Source:** Interview Preparation Plan.pdf, pages 326-374. Original question numbering, answers, examples and ordering are retained. The supplied edition and its visual links are documented in the companion section below.

**Study companion:** Follow the [Kubernetes operations guide](../../read.html?path=guides/04-kubernetes.md), the [network path guide](../../read.html?path=guides/05-networking-security.md), and the [placement/storage/cache follow-ups](../../read.html?path=guides/13-node-selection-storage-cache.md).

## Visual companion

> These images come from the supplied 775-page PDF. Their physical page numbers are separate from the historical 922-page edition cited in the source note above. See the [complete visual index](../../read.html?path=resources/source-materials/visuals/README.md), the [editable supplemental flows](../../read.html?path=resources/diagrams/README.md), and the [node selection, cloud storage, and cache guide](../../read.html?path=guides/13-node-selection-storage-cache.md).

### DNS and TLS request flow — supplied PDF page 9

![DNS and TLS request flow, extracted from supplied PDF physical page 9](../../resources/source-materials/visuals/dns-tls-request-flow-p09.jpg)

**Review:** Follow cache lookup, recursive resolution, TCP establishment, TLS negotiation, and the HTTPS request.

### Istio service mesh — supplied PDF page 8

![Istio service mesh, extracted from supplied PDF physical page 8](../../resources/source-materials/visuals/istio-service-mesh-p08.jpg)

**Review:** Separate control-plane configuration from data-plane traffic; review certificate rotation, telemetry, and failure behavior.

### TLS handshake sequence — supplied PDF page 46

![TLS handshake sequence, extracted from supplied PDF physical page 46](../../resources/source-materials/visuals/tls-handshake-sequence-p46.jpg)

**Review:** Review certificate validation, negotiated keys, trust roots, and when application data can safely flow.

### Kubernetes networking model — supplied PDF page 42

![Kubernetes networking model, extracted from supplied PDF physical page 42](../../resources/source-materials/visuals/kubernetes-networking-model-p42.jpg)

**Review:** Trace Pod-to-Pod, Pod-to-Service, external-to-Service, and node-to-node paths. The source graphic reuses some example IP addresses; do not memorize them. Real CNI routes and Service dataplanes vary by implementation.


## Original PDF page 326

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Commands
     kubectl get pods -o wide
     kubectl describe pod <POD>
     kubectl get events --sort-by=.lastTimestamp
     kubectl describe nodes
     kubectl get pv,pvc -A


     Important: kubectl top nodes reports actual utilization, not necessarily the scheduler's
     available allocatable capacity. The scheduler uses resource requests and node allocatable
     resources.
     Solution: Inspect scheduler events, requests, taints, affinity, storage and topology
     constraints. Fix the constraint instead of blindly adding nodes.
     Senior-level answer: Scheduling is a constraint-solving problem. I would identify which
     predicate or filter excludes every node, then decide whether to change workload
     requirements or platform capacity.
     112. Explain nodeSelector, node affinity and pod affinity. When would you use
     each?
     Scenario: Payment services must run on dedicated nodes, while application replicas should
     be spread across availability zones.
     Architecture

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 327

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Example node affinity
     spec:
         affinity:
             nodeAffinity:
                    requiredDuringSchedulingIgnoredDuringExecution:
                     nodeSelectorTerms:
                        - matchExpressions:
                                - key: workload
                                   operator: In
                                   values:
                                       - payments


     Commands
     kubectl label nodes <NODE> workload=payments
     kubectl get nodes --show-labels
     kubectl describe pod <POD>


     Difference:
             nodeSelector    : Simple exact node-label matching.
            Node affinity: Advanced node-label scheduling preferences and requirements.
            Pod affinity: Schedule near matching Pods.
            Pod anti-affinity: Avoid scheduling near matching Pods.

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 328

12/15/26, 6:48 PM                                                Interview Preparation Plan



     Senior-level answer: I would use node affinity for hardware or workload placement
     requirements, and pod anti-affinity or topology spread constraints for resilience. Hard
     constraints should be used only when necessary because they reduce scheduling flexibility.
     113. What are taints and tolerations? Explain with a production example.
     Scenario: GPU nodes must only run AI workloads.
     Architecture




     Commands
     kubectl taint nodes <NODE> gpu=true:NoSchedule


     kubectl describe node <NODE>


     Pod configuration
     spec:
         tolerations:
             - key: gpu
                    operator: Equal
                    value: "true"
                    effect: NoSchedule




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 329

12/15/26, 6:48 PM                                                Interview Preparation Plan



     Remove taint
     kubectl taint nodes <NODE> gpu=true:NoSchedule-


     Answer: Taints repel Pods from nodes unless Pods have matching tolerations. Tolerations
     allow scheduling but do not force a Pod onto that node.
     Senior-level answer: Combine taints with node affinity or node selectors when you need
     both isolation and placement.
     114. Your application needs to run one Pod on every Kubernetes node. Which
     workload do you use?
     Scenario: You need Node Exporter, a security agent or a log collector on every worker node.
     Answer: Use a DaemonSet.
     Architecture




     Manifest
     apiVersion: apps/v1
     kind: DaemonSet
     metadata:
         name: node-exporter



https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 330

12/15/26, 6:48 PM                                                   Interview Preparation Plan



     spec:
         selector:
             matchLabels:
                    app: node-exporter
         template:
             metadata:
                    labels:
                     app: node-exporter
             spec:
                    containers:
                     - name: exporter
                        image: prom/node-exporter:latest
                        ports:
                            - containerPort: 9100


     Commands
     kubectl get daemonsets -A
     kubectl describe daemonset node-exporter
     kubectl get pods -o wide


     Senior-level answer: DaemonSets are appropriate for node-level agents. I would use node
     selectors, tolerations and security restrictions to control which nodes receive them.
     115. Explain Deployment, StatefulSet, DaemonSet and Job with production
     scenarios.
     Scenario: You operate microservices, databases, monitoring agents and scheduled batch
     jobs.
     Workload                           Use case
     Deployment                         Stateless APIs
     StatefulSet                        Stateful applications needing stable identity
     DaemonSet                          One agent per node
     Job                                Run-to-completion task
     CronJob                            Scheduled task
     Architecture

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 331

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Commands
     kubectl get deployments
     kubectl get statefulsets
     kubectl get daemonsets
     kubectl get jobs
     kubectl get cronjobs


     Senior-level answer: Choose the controller based on lifecycle and identity requirements. A
     database should not automatically be placed in a StatefulSet without designing storage,
     backup, replication and failover.
     116. A Deployment has 5 replicas, but only 3 Pods are Running. How do you
     troubleshoot?
     kubectl get deployment
     kubectl get replicasets
     kubectl get pods -o wide
     kubectl describe deployment <DEPLOYMENT>
     kubectl get events --sort-by=.lastTimestamp


     Scenario: A rolling deployment is unable to create all replicas.
     Investigate:

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 332

12/15/26, 6:48 PM                                                Interview Preparation Plan



          Scheduling constraints.
          Image pull failures.
          Container startup failures.
          ResourceQuota.
          PVC binding.
          Readiness failures.
     Senior-level answer: I would distinguish desired replicas, available replicas and ready
     replicas. A Deployment can have the requested number of Pods while still failing its
     availability requirement.
     117. How does Kubernetes Horizontal Pod Autoscaler work?
     Scenario: Your API receives a sudden increase in traffic during a sale.
     Architecture




     Example
     apiVersion: autoscaling/v2
     kind: HorizontalPodAutoscaler
     metadata:
         name: api-hpa
     spec:
         scaleTargetRef:
             apiVersion: apps/v1


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 333

12/15/26, 6:48 PM                                                Interview Preparation Plan



             kind: Deployment
             name: api
         minReplicas: 3
         maxReplicas: 20
         metrics:
             - type: Resource
                    resource:
                     name: cpu
                     target:
                        type: Utilization
                        averageUtilization: 70


     Commands
     kubectl get hpa
     kubectl describe hpa api-hpa
     kubectl top pods
     kubectl get deployment api


     Senior-level explanation: HPA changes desired replicas based on metrics. It does not create
     node capacity by itself. If nodes cannot accommodate new Pods, cluster autoscaling may
     also be required.
     118. HPA is not scaling your application even though CPU is high. Why?
     Scenario: CPU reaches 90%, but the replica count remains unchanged.
     kubectl get hpa
     kubectl describe hpa <HPA>
     kubectl top pods
     kubectl get apiservices
     kubectl get deployment <DEPLOYMENT> -o yaml


     Possible causes:
        Metrics Server unavailable.
        CPU requests missing.
        Incorrect scale target.
        HPA maximum replicas reached.
        Metrics API errors.
        HPA scaling behavior or stabilization window.

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 334

12/15/26, 6:48 PM                                                  Interview Preparation Plan



     Senior-level answer: CPU utilization in HPA is generally calculated relative to CPU requests.
     If requests are missing, resource utilization metrics cannot be interpreted as intended.
     119. What is the difference between HPA, VPA and Cluster Autoscaler?
     Scenario: A workload needs more CPU, more replicas and additional worker nodes.
     Architecture




     Component                                  Responsibility
     HPA                                        Changes replica count
     VPA                                        Recommends or changes Pod resource requests
     Cluster Autoscaler                         Changes node count
     Senior-level answer: HPA and VPA can conflict when both control CPU or memory resource
     behavior. I would define ownership of scaling dimensions and test interactions before
     enabling them together.
     120. Pods are Pending because the cluster has no capacity. How does Cluster
     Autoscaler help?
     Scenario: HPA increases replicas, but no node has enough resources.
     Architecture
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 335

12/15/26, 6:48 PM                                                Interview Preparation Plan




     AWS checks
     aws eks describe-nodegroup \
         --cluster-name <CLUSTER> \
         --nodegroup-name <NODEGROUP>


     Kubernetes checks
     kubectl get pods -o wide
     kubectl get nodes
     kubectl describe pod <POD>
     kubectl get events -A --sort-by=.lastTimestamp


     Senior-level answer: Autoscaling is constrained by instance availability, subnet IP capacity,
     quotas, node-group limits and scheduling requirements. I would include those constraints in
     capacity planning.
     121. How do you spread Pods across availability zones?
     Scenario: A production application must survive the loss of one AZ.
     Example


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 336

12/15/26, 6:48 PM                                                Interview Preparation Plan




     topologySpreadConstraints:
         - maxSkew: 1
             topologyKey: topology.kubernetes.io/zone
             whenUnsatisfiable: DoNotSchedule
             labelSelector:
                    matchLabels:
                     app: payments


     Architecture




     Commands
     kubectl get nodes --show-labels
     kubectl get pods -l app=payments -o wide
     kubectl describe pod <POD>


     Senior-level answer: Topology spread constraints distribute replicas across failure domains.
     I would validate that node capacity and storage topology also support the desired
     placement.
     122. What is a PodDisruptionBudget? What happens if you set minAvailable
     incorrectly?
     Scenario: A node upgrade gets stuck because Kubernetes cannot evict application Pods.
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 337

12/15/26, 6:48 PM                                                Interview Preparation Plan




     kubectl get pdb -A
     kubectl describe pdb <PDB>
     kubectl drain <NODE> --ignore-daemonsets


     Example
     apiVersion: policy/v1
     kind: PodDisruptionBudget
     metadata:
         name: api-pdb
     spec:
         minAvailable: 2
         selector:
             matchLabels:
                    app: api


     Answer: PDB limits voluntary disruption. If the policy requires more available replicas than
     the application can provide, node maintenance may be blocked.
     Senior-level answer: PDB design must match replica count, failure tolerance and
     maintenance strategy. It does not protect against all involuntary failures.
     123. Your Pods are restarting during node upgrades. How do you prevent
     customer impact?
     Scenario: Worker nodes are upgraded one at a time, but applications experience request
     failures.
     Solution:
          Use multiple replicas.
          Set suitable PDBs.
          Use readiness and liveness probes correctly.
          Configure termination grace periods.
          Implement graceful shutdown.
          Spread workloads across zones.
          Maintain spare capacity.
     Commands


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 338

12/15/26, 6:48 PM                                                Interview Preparation Plan




     kubectl get pdb -A
     kubectl get pods -o wide
     kubectl describe node <NODE>
     kubectl rollout status deployment/<DEPLOYMENT>


     Senior-level answer: A PDB alone is not enough. Application-level draining, replica
     placement and sufficient remaining capacity determine whether maintenance is genuinely
     disruption-free.
     124. How do you implement a canary deployment in Kubernetes?
     Scenario: You want to release version 2 to 5% of customers before full rollout.
     Architecture




     Implementation options:
         Separate Deployments with weighted routing.
         Gateway API traffic splitting.
         Service mesh traffic policies.
         Progressive delivery tools such as Argo Rollouts.
     Commands


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 339

12/15/26, 6:48 PM                                                Interview Preparation Plan




     kubectl get deployments
     kubectl get services
     kubectl get pods -l app=payments


     Senior-level answer: Canary success should be measured using error rate, latency,
     saturation and business metrics. Merely checking whether Pods are Ready is insufficient.
     125. How do you perform a zero-downtime Kubernetes rolling update?
     Scenario: You have four replicas and want to deploy a new application image.
     kubectl set image deployment/api \
         api=myrepo/api:v2


     kubectl rollout status deployment/api
     kubectl rollout history deployment/api


     Example strategy
     strategy:
         type: RollingUpdate
         rollingUpdate:
             maxSurge: 1
             maxUnavailable: 0


     Senior-level answer: Ensure the new version becomes Ready before old replicas terminate.
     Verify backward-compatible database migrations, graceful termination, capacity headroom
     and health-check behavior.

     B. Kubernetes networking and kube-proxy
     126. Explain Kubernetes networking from Pod to Pod on the same node and
     across nodes.
     Scenario: Two Pods cannot communicate even though they are Running.
     Architecture


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 340

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Commands
     kubectl get pods -o wide
     kubectl get nodes -o wide
     kubectl get pods -n kube-system
     ip addr
     ip route


     Answer: Kubernetes networking provides Pod IP connectivity. A CNI plugin configures Pod
     interfaces, addressing and routing. Depending on the CNI, cross-node traffic may use direct
     routing, overlays or cloud-native networking.
     Senior-level answer: I would first establish whether the failure is same-node or cross-node.
     That distinguishes local veth, bridge or policy issues from inter-node routing, overlay or
     cloud networking issues.
     127. What is kube-proxy, and how does it implement Service load balancing?
     Scenario: A Service has three Pods, but traffic is consistently failing.
     Architecture




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 341

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Working:
      1. kube-proxy watches Service and EndpointSlice changes.
      2. It calculates the required Service forwarding rules.
      3. It programs the node dataplane.
      4. Traffic to the ClusterIP is directed to an eligible endpoint.
      5. Connection tracking supports return traffic.
     Commands
     kubectl get svc -A
     kubectl get endpointslices -A
     kubectl get pods -n kube-system
     iptables-save | grep KUBE-SVC


     Senior-level answer: kube-proxy usually programs kernel rules rather than proxying every
     packet in a user-space process. eBPF-based CNIs may implement Service translation
     without kube-proxy.
     128. A Kubernetes Service is reachable from one node but not another. How do
     you debug?
     Scenario: Pod-to-Service communication works on Node A but fails on Node B.
     kubectl get pods -o wide
     kubectl get svc -A
     kubectl get endpointslices -A
     kubectl get nodes -o wide


     On both nodes:

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 342

12/15/26, 6:48 PM                                                Interview Preparation Plan




     ip route
     ip addr
     iptables-save
     ss -s


     Investigate:
          CNI health.
          Service rules or eBPF dataplane.
          Node routes.
          Firewall rules.
          Conntrack exhaustion.
          Endpoint reachability.
     Senior-level answer: Compare the data plane on a working node and a failing node. Look for
     differences in CNI state, routes, Service rules, kernel version and node-level resource
     pressure.
     129. What is conntrack in Kubernetes networking?
     Scenario: New connections intermittently fail under heavy traffic.
     sysctl net.netfilter.nf_conntrack_count
     sysctl net.netfilter.nf_conntrack_max


     sudo conntrack -S


     Architecture




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 343

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Answer: Conntrack tracks network connection state and is important for stateful firewalling
     and NAT.
     Possible issue: Conntrack table exhaustion can cause new connection failures.
     Senior-level answer: I would inspect connection counts, drops, connection churn and
     timeouts before increasing the table limit. High connection volume may indicate an
     application connection leak.
     130. Your Kubernetes Pods cannot communicate across nodes. How do you
     troubleshoot the CNI?
     Scenario: Pods on the same node communicate, but cross-node communication fails.
     kubectl get pods -n kube-system -o wide
     kubectl describe node <NODE>
     kubectl get pods -o wide


     ip addr
     ip route
     ip -s link


     sudo tcpdump -ni any host <REMOTE_POD_IP>


     Architecture




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 344

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Investigate:
          CNI Pod health.
          IP address allocation.
          Node routes and security rules.
          Overlay tunnel status.
          MTU.
          IPAM exhaustion.
     Senior-level answer: I would inspect the actual packet path rather than assume all CNI
     failures are caused by overlay networking. Some CNIs use native VPC routing.
     131. What is the difference between overlay networking and native routing?
     Scenario: You are selecting a CNI for a large Kubernetes cluster.
     Architecture




     Answer:
        Overlay networks encapsulate packets, often using VXLAN or Geneve.
        Native routing uses the underlying network's routing mechanisms to reach Pod
        addresses.
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 345

12/15/26, 6:48 PM                                                       Interview Preparation Plan




     Trade-offs:
     Overlay                                                     Native routing
     More abstraction                                            More direct routing
     Encapsulation overhead                                      Depends on cloud network capacity
     Flexible address design                                     Requires address planning
     Tunnel MTU considerations                                   Route and IP allocation considerations
     Senior-level answer: I would evaluate scale, IP capacity, network performance, security
     controls and cloud integration rather than choose based on theoretical throughput alone.
     132. Explain AWS VPC CNI. How are Pod IP addresses allocated in EKS?
     Scenario: Pods cannot be scheduled because the cluster has run out of Pod IP addresses.
     Architecture




     Commands
     kubectl get pods -n kube-system -l k8s-app=aws-node
     kubectl logs -n kube-system -l k8s-app=aws-node
     kubectl describe node <NODE>
     kubectl get pods -o wide


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 346

12/15/26, 6:48 PM                                                Interview Preparation Plan




     AWS checks:
     aws ec2 describe-network-interfaces
     aws ec2 describe-subnets
     aws eks describe-cluster --name <CLUSTER>


     Answer: AWS VPC CNI allocates Pod IP addresses from the VPC network, using ENIs and
     secondary IPs or prefix delegation depending on configuration.
     Senior-level answer: EKS Pod density is constrained by instance networking limits, subnet
     address capacity and CNI configuration. Prefix delegation can improve IP allocation
     efficiency, but subnet sizing remains critical.
     133. Your EKS cluster has free CPU, but new Pods cannot start because of IP
     exhaustion. What do you do?
     Scenario: Pods report CNI IP allocation errors.
     kubectl describe pod <POD>
     kubectl get pods -o wide
     kubectl describe node <NODE>


     kubectl logs -n kube-system \
         -l k8s-app=aws-node


     AWS checks
     aws ec2 describe-subnets \
         --subnet-ids <SUBNET_IDS>


     aws ec2 describe-network-interfaces \
         --filters Name=subnet-id,Values=<SUBNET_ID>


     Solution:
         Check subnet free addresses.
         Check ENI limits.
         Review prefix delegation.
         Review custom networking.
         Expand or redistribute subnet capacity where appropriate.
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 347

12/15/26, 6:48 PM                                                Interview Preparation Plan



          Select instance types with appropriate networking limits.
     Senior-level answer: CPU and memory capacity do not determine Pod capacity in EKS. IP
     allocation is a separate resource dimension and must be part of cluster capacity planning.
     134. How does CoreDNS work in Kubernetes?
     Scenario: Pods need to resolve Service names and external domains.
     Architecture




     Commands
     kubectl get pods -n kube-system -l k8s-app=kube-dns
     kubectl get svc kube-dns -n kube-system
     kubectl get configmap coredns -n kube-system -o yaml
     kubectl logs -n kube-system -l k8s-app=kube-dns


     Answer: CoreDNS provides cluster DNS. Its Kubernetes plugin resolves cluster resources,
     while forwarding configuration handles external lookups.
     Senior-level answer: DNS should be treated as a critical shared dependency. I would
     monitor CoreDNS request latency, errors, saturation and upstream availability.


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 348

12/15/26, 6:48 PM                                                Interview Preparation Plan



     135. What is the difference between a headless Service and a normal ClusterIP
     Service?
     Scenario: A StatefulSet needs each database replica to have a stable DNS identity.
     Normal Service
     spec:
         type: ClusterIP
         selector:
             app: database
         ports:
             - port: 5432


     Headless Service
     spec:
         clusterIP: None
         selector:
             app: database
         ports:
             - port: 5432


     Architecture




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 349

12/15/26, 6:48 PM                                                Interview Preparation Plan



     Answer: A normal Service resolves to a virtual ClusterIP. A headless Service resolves to the
     individual endpoint IP addresses.
     Senior-level answer: Headless Services are commonly used with StatefulSets and service
     discovery. The application or client is responsible for choosing and using the appropriate
     endpoints.
     136. Explain Kubernetes NetworkPolicy with a default-deny example.
     Scenario: Tenant A Pods must not access Tenant B Pods.
     Architecture




     Default-deny ingress policy
     apiVersion: networking.k8s.io/v1
     kind: NetworkPolicy
     metadata:
         name: default-deny-ingress
     spec:
         podSelector: {}
         policyTypes:
             - Ingress


     Commands

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 350

12/15/26, 6:48 PM                                                Interview Preparation Plan




     kubectl get networkpolicy -A
     kubectl describe networkpolicy default-deny-ingress


     Answer: NetworkPolicy controls allowed ingress and egress traffic for selected Pods,
     provided the CNI supports NetworkPolicy enforcement.
     Senior-level answer: Policies are additive. A default-deny baseline must be accompanied by
     explicit DNS, application and monitoring allow rules. Creating a NetworkPolicy on an
     unsupported CNI may have no effect.
     137. Pods cannot access external DNS after applying a default-deny egress
     policy. Why?
     Scenario: NetworkPolicy blocks outbound traffic, and application DNS stops working.
     Example DNS allow policy
     apiVersion: networking.k8s.io/v1
     kind: NetworkPolicy
     metadata:
         name: allow-dns
     spec:
         podSelector: {}
         policyTypes:
             - Egress
         egress:
             - to:
                     - namespaceSelector:
                            matchLabels:
                                kubernetes.io/metadata.name: kube-system
                        podSelector:
                            matchLabels:
                                k8s-app: kube-dns
                    ports:
                     - protocol: UDP
                        port: 53
                     - protocol: TCP
                        port: 53


     Commands


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 351

12/15/26, 6:48 PM                                                  Interview Preparation Plan




     kubectl get networkpolicy -A
     kubectl exec -it <POD> -- nslookup kubernetes.default
     kubectl logs -n kube-system -l k8s-app=kube-dns


     Senior-level answer: NetworkPolicy must account for the actual DNS path, which can differ
     when NodeLocal DNSCache or other DNS architectures are used.
     138. What is the difference between hostNetwork , hostPort and
      containerPort ?

     Scenario: A monitoring agent needs to listen on a node-level network port.
     Option                             Meaning
      containerPort                     Documents the container's listening port; does not publish it
      hostPort                          Maps a Pod port to a node port
      hostNetwork                       Pod shares the node network namespace
     Example
     spec:
         hostNetwork: true
         containers:
             - name: exporter
                    image: example/exporter:v1
                    ports:
                     - containerPort: 9100


     Commands
     kubectl get pod <POD> -o yaml
     kubectl describe pod <POD>
     ss -tulnp


     Senior-level answer: hostNetwork and hostPort reduce networking isolation and can
     create port conflicts. Use them only when the workload requires node-level network
     behavior.


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 352

12/15/26, 6:48 PM                                                Interview Preparation Plan



     139. A Pod can reach another Pod by IP but not by Service name. How do you
     troubleshoot?
     Scenario: Pod-to-Pod IP connectivity works, but
     payments.production.svc.cluster.local fails.


     kubectl exec -it <POD> -- cat /etc/resolv.conf
     kubectl exec -it <POD> -- nslookup payments.production.svc.cluster.local
     kubectl get svc -n production
     kubectl get endpointslices -n production
     kubectl logs -n kube-system -l k8s-app=kube-dns


     Investigate:
         DNS configuration.
         CoreDNS health.
         Service name and namespace.
         DNS egress rules.
         Search domains.
         DNS cache.
     Senior-level answer: IP connectivity proves only that the data path can reach that IP.
     Service-name connectivity also depends on DNS and the Service abstraction.
     140. What is NodeLocal DNSCache, and why would you deploy it?
     Scenario: A large Kubernetes cluster has high DNS latency and CoreDNS query load.
     Architecture




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 353

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Answer: NodeLocal DNSCache runs a local DNS caching agent on each node, reducing DNS
     traffic to central CoreDNS instances and reducing DNS latency in suitable environments.
     Senior-level considerations:
          Cache consistency and TTL.
          Node-level agent health.
          UDP/TCP behavior.
          Interaction with NetworkPolicy.
          Metrics and cache hit rates.

     C. Ingress, Gateway API and load balancing
     141. What is Kubernetes Ingress? Explain its architecture.
     Scenario: You have multiple microservices and want to expose them through one external
     entry point.
     Architecture




     Example
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 354

12/15/26, 6:48 PM                                                Interview Preparation Plan




     apiVersion: networking.k8s.io/v1
     kind: Ingress
     metadata:
         name: app-ingress
     spec:
         ingressClassName: nginx
         rules:
             - host: app.example.com
                    http:
                     paths:
                        - path: /payments
                            pathType: Prefix
                            backend:
                                service:
                                   name: payments
                                   port:
                                       number: 80


     Commands
     kubectl get ingress -A
     kubectl describe ingress app-ingress
     kubectl get ingressclass


     Senior-level answer: Ingress is an API resource that describes HTTP routing rules. It needs
     an Ingress controller to implement those rules. Creating an Ingress object alone does not
     expose an application.
     142. What is the difference between Ingress and an Ingress controller?
     Scenario: Your team creates an Ingress manifest, but the application is not accessible.
     Answer:
         Ingress is the Kubernetes API resource containing routing rules.
         Ingress controller watches Ingress resources and implements them through a proxy or
         cloud load balancer.
     Architecture


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 355

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Commands
     kubectl get ingress
     kubectl get ingressclass
     kubectl get pods -A | grep -i ingress
     kubectl logs -n ingress-nginx <CONTROLLER_POD>


     Senior-level answer: I would check controller installation, ingressClass, controller logs, load
     balancer provisioning and backend Service endpoints.
     143. An Ingress resource exists, but its external IP remains Pending. Why?
     Scenario: You deployed NGINX Ingress, but its Service has no external address.
     kubectl get ingress -A
     kubectl get svc -A
     kubectl describe svc <INGRESS_SERVICE>
     kubectl get events -A --sort-by=.lastTimestamp


     Possible causes:
        No cloud integration or load balancer controller.
        Insufficient cloud permissions.
        Subnet discovery problems.
        Unsupported Service type.
        Cloud quota.
        Incorrect network configuration.

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 356

12/15/26, 6:48 PM                                                Interview Preparation Plan



     Senior-level answer: Ingress and external load balancer provisioning are separate concerns.
     I would determine whether the controller is responsible for provisioning a cloud load balancer
     or whether another component must do it.
     144. Explain Gateway API and how it differs from Ingress.
     Scenario: Your platform needs advanced routing, traffic splitting and separation between
     infrastructure and application teams.
     Architecture




     Answer:
         GatewayClass defines a controller implementation.
         Gateway defines a network entry point and listeners.
         HTTPRoute defines HTTP routing behavior.
         Routes attach to Gateways subject to policy.
     Senior-level comparison:
     Ingress                                                              Gateway API
     Simpler HTTP routing model                                           Richer routing model
     Limited standard features                                            More expressive features
     Often controller-specific annotations                                Standardized route resources

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 357

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Usually simpler ownership model                                      Better role separation
     Senior-level answer: Gateway API provides a more expressive model for shared platform
     gateways, multi-team route ownership, traffic splitting and policy attachment. Actual feature
     support depends on the implementation.
     145. Why would you choose Gateway API over Ingress in an enterprise platform?
     Scenario: Ten engineering teams share one gateway, but each team should own its routes
     independently.
     Architecture




     Advantages:
          Better role separation.
          More flexible routing.
          Multiple route types.
          Policy attachment.
          Improved standardization.
     Senior-level answer: I would adopt Gateway API when its supported features solve actual
     platform requirements. Migration should be incremental, with controller compatibility and
     operational ownership validated first.

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 358

12/15/26, 6:48 PM                                                    Interview Preparation Plan



     146. What is the difference between an AWS ALB and NLB for EKS?
     Scenario: You are exposing both an HTTP API and a high-throughput TCP service.
     ALB                                            NLB
     Layer 7 load balancing                         Layer 4 load balancing
     HTTP/HTTPS routing                             TCP, TLS and UDP support depending on configuration
     Host/path-based routing                        Connection-level distribution
     HTTP-aware features                            High-performance network traffic handling
     AWS commands
     aws elbv2 describe-load-balancers
     aws elbv2 describe-target-groups
     aws elbv2 describe-target-health \
         --target-group-arn <TARGET_GROUP_ARN>


     Senior-level answer: Use ALB when HTTP-aware routing, WAF integration and path/host
     rules are needed. Use NLB for TCP/UDP services, static IP requirements or particular
     connection-level workloads. Validate EKS controller support and target mode.
     147. Explain TLS termination at Kubernetes Ingress.
     Scenario: Your application receives HTTPS traffic, but the backend speaks HTTP.
     Architecture




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 359

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Example
     spec:
         tls:
             - hosts:
                     - app.example.com
                    secretName: app-tls


     Commands
     kubectl get secret app-tls
     kubectl describe ingress <INGRESS>
     openssl s_client -connect app.example.com:443 \
         -servername app.example.com


     Senior-level answer: The Ingress controller terminates client TLS using the certificate. If
     backend encryption is required, configure TLS to the backend or use an appropriate
     passthrough design.
     148. Your Ingress returns 404, but the application works through ClusterIP.
     What is wrong?
     Scenario: Internal Service access works, but public URL returns 404.
     kubectl get ingress
     kubectl describe ingress <INGRESS>
     kubectl get ingressclass
     kubectl get svc
     kubectl get endpointslices


     Investigate:
         Host header.
         Path and path type.
         IngressClass.
         Controller rules.
         Rewrite annotations.

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 360

12/15/26, 6:48 PM                                                Interview Preparation Plan



         Service port.
         Backend endpoints.
     Senior-level answer: A 404 can originate from the Ingress controller or application. Check
     response headers and controller logs to identify which component generated it.
     149. What is path-based routing and host-based routing?
     Scenario: One domain serves multiple microservices.
     Architecture




     Example paths:
             api.example.com/users
             app.example.com
             example.com/payments

     Senior-level answer: Host-based routing is useful for domain-level service separation, while
     path-based routing is useful for sharing a domain. Ensure authentication, cookie scope, path
     rewrites and API compatibility are handled correctly.
     150. Design a highly available Ingress architecture for 1,000 microservices.
     Scenario: A large enterprise runs hundreds of APIs across multiple namespaces.
     Architecture
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 361

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Design:
          Multiple gateway replicas.
          Spread gateway Pods across AZs.
          Health checks and graceful draining.
          Central TLS certificate lifecycle.
          Per-team route ownership.
          Authentication and authorization.
          Rate limiting.
          Request and response observability.
          Capacity and connection monitoring.
     Senior-level answer: I would separate gateway infrastructure ownership from application
     route ownership. The gateway should be scalable, resilient and protected from noisy tenants.
     For large platforms, Gateway API provides a useful standardized resource model.

     D. Service mesh and advanced traffic management
     151. What is a service mesh? Why would you introduce Istio?
     Scenario: You have 100 microservices and need mTLS, traffic control, retries and distributed
     observability.
     Architecture
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 362

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Answer: A service mesh provides infrastructure-level service-to-service traffic
     management, security and observability.
     Istio features:
          mTLS.
          Traffic routing.
          Retries and timeouts.
          Circuit breaking.
          Telemetry.
          Authorization policies.
     Senior-level answer: A service mesh can standardize cross-service capabilities but adds
     operational complexity, resource overhead and another failure domain. I would introduce it
     when the benefits justify those costs.
     152. What is Envoy, and how does it work in Istio?
     Scenario: A service request fails even though both application Pods are healthy.
     Architecture




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 363

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Answer: Envoy is a high-performance proxy that handles traffic, TLS, routing, retries, load
     balancing and telemetry.
     Commands
     istioctl proxy-status
     istioctl proxy-config clusters <POD>
     istioctl proxy-config routes <POD>
     istioctl proxy-config listeners <POD>


     Senior-level answer: In sidecar-based Istio, application traffic is intercepted and processed
     by Envoy. The control plane distributes configuration, while Envoy executes data-plane traffic
     handling.
     153. What is the difference between sidecar and ambient service mesh
     architectures?
     Scenario: Your organization wants to reduce the resource overhead of deploying a proxy in
     every application Pod.
     Architecture




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 364

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Answer:
         Sidecar model places a proxy alongside each application workload.
         Ambient model uses node-level components for baseline mesh functionality and
         optional waypoint proxies for richer L7 processing.
     Senior-level answer: Ambient can reduce per-Pod proxy overhead, but requires
     understanding its security and traffic interception model. Evaluate feature support and
     operational maturity before migrating.
     154. How do you enable mTLS between services in Istio?
     Scenario: Security requires authenticated encrypted communication between all workloads
     in production.
     Example
     apiVersion: security.istio.io/v1
     kind: PeerAuthentication
     metadata:
         name: default
         namespace: production
     spec:
         mtls:
             mode: STRICT


     Architecture




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 365

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Commands
     istioctl authn tls-check <POD>.<NAMESPACE>
     istioctl proxy-status
     kubectl get peerauthentication -A


     Senior-level answer: Enabling STRICT mode without ensuring every workload is mesh-
     enabled can break traffic. Roll out gradually, verify identity and certificate distribution, and
     test legacy clients.
     155. What is a VirtualService in Istio? Explain traffic splitting.
     Scenario: You want 90% traffic to version v1 and 10% to v2.
     apiVersion: networking.istio.io/v1
     kind: VirtualService
     metadata:
         name: payments
     spec:
         hosts:
             - payments
         http:
             - route:
                    - destination:
                            host: payments
                            subset: v1
                        weight: 90
                    - destination:
                            host: payments
                            subset: v2
                        weight: 10




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 366

12/15/26, 6:48 PM                                                Interview Preparation Plan



     Architecture




     Commands
     kubectl get virtualservices
     kubectl get destinationrules
     istioctl proxy-config routes <POD>


     Senior-level answer: Traffic splitting allows progressive rollout, but success criteria should
     include latency, error rates and business KPIs. Roll back if the canary violates thresholds.
     156. What is a DestinationRule in Istio?
     Scenario: You need connection pooling, subsets and circuit-breaking behavior for a service.
     apiVersion: networking.istio.io/v1
     kind: DestinationRule
     metadata:
         name: payments
     spec:
         host: payments
         subsets:
             - name: v1
                    labels:
                     version: v1



https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 367

12/15/26, 6:48 PM                                                Interview Preparation Plan



             - name: v2
                    labels:
                     version: v2
         trafficPolicy:
             connectionPool:
                    tcp:
                     maxConnections: 100


     Answer: DestinationRule defines policies applied to traffic after routing, including subsets
     and connection-pool behavior.
     Commands
     kubectl get destinationrules
     istioctl proxy-config clusters <POD>


     Senior-level answer: VirtualService determines where traffic goes; DestinationRule defines
     how traffic to those destinations behaves.
     157. How do you implement retries and timeouts in Istio?
     Scenario: A downstream service occasionally responds slowly.
     apiVersion: networking.istio.io/v1
     kind: VirtualService
     metadata:
         name: payments
     spec:
         hosts:
             - payments
         http:
             - timeout: 3s
                    retries:
                     attempts: 2
                     perTryTimeout: 1s
                    route:
                     - destination:
                            host: payments


     Senior-level answer: Retries can improve transient failure handling but can amplify load.
     Retry only appropriate operations, set bounded attempts and deadlines, and avoid retries at
     multiple layers without a coordinated budget.
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 368

12/15/26, 6:48 PM                                                Interview Preparation Plan




     158. What is circuit breaking in a service mesh?
     Scenario: A downstream service is overloaded and upstream services keep generating more
     requests.
     Architecture




     Answer: Circuit breaking limits requests to an unhealthy dependency to prevent cascading
     failures.
     Senior-level answer: Circuit breaking should be combined with timeouts, bounded retries,
     concurrency limits and fallback behavior. It does not repair the failing dependency.
     159. How do you debug an Istio sidecar injection problem?
     Scenario: One Pod does not receive a sidecar, while other Pods in the namespace do.
     kubectl get namespace production --show-labels
     kubectl get pod <POD> -o jsonpath='{.spec.containers[*].name}'
     kubectl describe pod <POD>
     kubectl get mutatingwebhookconfigurations


     Investigate:
         Namespace injection label.

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 369

12/15/26, 6:48 PM                                                Interview Preparation Plan



         Injection webhook health.
         Pod annotations.
         Admission failures.
         Sidecar injection configuration.
     Senior-level answer: Sidecar injection typically occurs during Pod admission. Existing Pods
     generally need recreation for injection changes to take effect.
     160. Your Istio application returns 503, but the application container is healthy.
     What do you investigate?
     Commands
     istioctl proxy-status
     istioctl proxy-config clusters <POD>
     istioctl proxy-config endpoints <POD>
     istioctl analyze
     kubectl logs <POD> -c istio-proxy


     Possible causes:
         No healthy endpoints.
         DestinationRule mismatch.
         Incorrect subset labels.
         mTLS mismatch.
         Envoy configuration problem.
         Upstream connection failure.
     Senior-level answer: An application can be healthy while its proxy is unable to reach the
     upstream. I would inspect Envoy's cluster health, endpoint configuration, transport socket
     and response flags.

     E. Production Kubernetes networking scenarios
     161. Your Kubernetes cluster experiences intermittent DNS failures after scaling
     from 100 to 1,000 Pods. How do you fix it?
     Scenario: DNS query volume increases sharply and CoreDNS latency rises.
     Architecture

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 370

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Commands
     kubectl top pods -n kube-system
     kubectl get hpa -n kube-system
     kubectl logs -n kube-system -l k8s-app=kube-dns
     kubectl get endpointslices -n kube-system


     Solution:
         Measure DNS QPS and latency.
         Scale CoreDNS appropriately.
         Use NodeLocal DNSCache where suitable.
         Tune caching.
         Investigate excessive DNS queries from applications.
         Validate upstream resolver capacity.
     Senior-level answer: I would measure query volume per workload and cache hit rates before
     simply increasing CoreDNS replicas. Excessive DNS traffic may result from application
     connection churn or incorrect DNS caching behavior.
     162. Your Kubernetes cluster experiences connection failures because of
     conntrack exhaustion. How do you troubleshoot?
     Scenario: New connections fail on heavily loaded worker nodes.

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 371

12/15/26, 6:48 PM                                                Interview Preparation Plan




     sysctl net.netfilter.nf_conntrack_count
     sysctl net.netfilter.nf_conntrack_max
     sudo conntrack -S
     dmesg -T | grep -i conntrack


     Architecture




     Solution:
         Identify high-connection workloads.
         Check connection reuse.
         Inspect timeout settings.
         Investigate connection leaks.
         Increase limits based on memory and kernel capacity if necessary.
         Consider dataplane alternatives where appropriate.
     Senior-level answer: Conntrack exhaustion is frequently an infrastructure symptom of
     connection churn. I would fix the workload behavior before increasing limits.
     163. A Kubernetes Pod can access the internet, but external clients cannot
     reach the application. How do you debug?
     Scenario: Your backend is healthy, but public traffic never arrives.
     Architecture
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 372

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Commands
     kubectl get ingress -A
     kubectl get svc -A
     kubectl get endpointslices -A
     kubectl get pods -o wide
     kubectl logs <INGRESS_POD> -n <NAMESPACE>


     AWS checks
     aws elbv2 describe-load-balancers
     aws elbv2 describe-target-health \
         --target-group-arn <TARGET_GROUP_ARN>


     Solution: Trace inbound traffic through WAF, listener, target group, security groups, Ingress,
     Service and Pod.
     Senior-level answer: Outbound Pod connectivity does not prove inbound exposure. Inbound
     and outbound paths have different routing and security controls.
     164. A Kubernetes application has intermittent latency only during cross-node
     communication. How do you investigate?
     Scenario: Requests to Pods on the same node are fast, but cross-node calls are slow.
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 373

12/15/26, 6:48 PM                                                Interview Preparation Plan




     kubectl get pods -o wide
     kubectl get nodes -o wide


     # Test from a Pod
     kubectl exec -it <POD> -- ping <REMOTE_POD_IP>
     kubectl exec -it <POD> -- nc -vz <REMOTE_POD_IP> <PORT>


     # Node-level inspection
     ip route
     ip -s link
     sudo tcpdump -ni any host <REMOTE_POD_IP>


     Investigate:
          Overlay encapsulation.
          MTU mismatch.
          Cross-zone routing.
          Network interface saturation.
          CNI health.
          Cloud security policies.
          Packet retransmissions.
     Senior-level answer: I would compare same-node and cross-node latency using identical
     payloads, then isolate whether the overhead is from overlay encapsulation, cloud network
     routing, zone boundaries or packet loss.
     165. Design a highly available Kubernetes networking architecture for a large
     enterprise.
     Scenario: Your platform runs 1,000+ microservices across multiple availability zones and
     requires secure east-west and north-south networking.
     Architecture




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 374

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Design decisions:
       1. Deploy worker nodes across multiple AZs.
       2. Use a scalable CNI and plan Pod IP capacity.
       3. Implement controlled ingress through WAF and Gateway.
       4. Use NetworkPolicies for workload isolation.
       5. Apply mTLS where workload identity requires it.
       6. Use DNS caching and resilient CoreDNS deployment.
       7. Monitor packet drops, latency and retransmissions.
       8. Plan subnet capacity and address management.
       9. Define egress controls and NAT capacity.
      10. Test node, AZ and network failure scenarios.
     Principal-level explanation:
     I would treat Kubernetes networking as a platform capability with explicit reliability, security
     and capacity objectives.
     For a large enterprise, I would standardize the CNI, ingress and DNS implementations, while
     providing controlled self-service to engineering teams. The design must account for IP
     exhaustion, cross-AZ traffic costs, connection tracking, load balancer limits, certificate
     rotation and network policy enforcement.
     I would also build network observability into the platform so incidents can be diagnosed
     using flow logs, packet captures, CNI metrics, DNS metrics and distributed traces.

       Batch 3 complete — Questions 111–165
     Total completed: 165 practical questions.
     The next batch continues with Kubernetes security, RBAC, OPA/Gatekeeper, Pod Security
     Standards, capabilities, admission controllers, Secrets encryption, Vault, KMS, supply-chain
     security and production security scenarios.
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

