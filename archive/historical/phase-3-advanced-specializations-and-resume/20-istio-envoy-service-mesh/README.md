# Istio, Envoy, and Service Mesh

**Source:** Interview Preparation Plan.pdf, pages 803-830. Original question numbering, answers, examples, code and order are retained. The supplied edition and its visual links are documented in the companion section below.

**Study companion:** Use the [focused service-mesh guide](../../read.html?path=guides/specializations/service-mesh.md) to discuss mesh ownership, failure modes, and operational trade-offs.

## Visual companion

> These images come from the supplied 775-page PDF. Their physical page numbers are separate from the historical 922-page edition cited in the source note above. See the [complete visual index](../../read.html?path=resources/source-materials/visuals/README.md) and the [editable supplemental flows](../../read.html?path=resources/diagrams/README.md).

### Istio service mesh — supplied PDF page 8

![Istio service mesh, extracted from supplied PDF physical page 8](../../resources/source-materials/visuals/istio-service-mesh-p08.jpg)

**Review:** Separate control-plane configuration from data-plane traffic; review certificate rotation, telemetry, and failure behavior.

### Multi-cluster Kubernetes — supplied PDF page 3

![Multi-cluster Kubernetes, extracted from supplied PDF physical page 3](../../resources/source-materials/visuals/multicluster-kubernetes-p03.jpg)

**Review:** Mark cluster trust boundaries, global routing ownership, cross-cluster identity, and behavior when the global control plane is unavailable.


## Original PDF page 803

12/15/26, 6:48 PM                                                Interview Preparation Plan




     For Rakuten's Coupon Platform, service mesh knowledge is important because a single
     coupon redemption request may travel through multiple microservices:
     API Gateway
           |
     Authentication Service
           |
     Coupon Service
           |
     Customer Service
           |
     Redis / Cassandra / MySQL


     A service mesh provides consistent traffic management, security and observability across
     these service-to-service connections.
     Section 1 – Service mesh architecture
     Q111. What is a service mesh? Why do we need it?
     Answer:
     A service mesh is an infrastructure layer that manages service-to-service communication in
     a distributed microservices environment.
     It provides:
          Service discovery.
          Traffic management.
          Mutual TLS.
          Authentication and authorization.
          Retries and timeouts.
          Circuit breaking and outlier detection.
          Traffic observability.
          Canary and traffic-splitting capabilities.
     Without a service mesh, each application team may implement these capabilities
     independently.
     With a service mesh, common communication policies can be managed centrally.


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 804

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Principal-level answer: I would introduce a service mesh when the benefits of standardized
     security, traffic management and observability justify its operational complexity. A service
     mesh is not automatically necessary for every Kubernetes application.
     Q112. Explain Istio architecture.
     Answer:
     Istio consists primarily of a control plane and a data plane.




     Control plane: Istiod
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 805

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Responsible for:
          Service discovery and configuration.
          Proxy configuration distribution.
          Certificate management.
          Traffic policy configuration.
     Data plane: Envoy
     Responsible for:
          Intercepting traffic.
          Routing requests.
          Enforcing traffic policies.
          Performing mTLS.
          Generating telemetry.
     Istiod configures proxies, but application traffic normally flows directly through the data-
     plane proxies rather than through Istiod.
     Q113. What is Envoy Proxy? Why does Istio use it?
     Answer:
     Envoy is a high-performance L4/L7 proxy used by Istio as its primary data-plane proxy.
     Features:
         HTTP/1.1, HTTP/2 and gRPC proxying.
         Load balancing.
         TLS termination and origination.
         Circuit breaking.
         Retries and timeouts.
         Metrics and distributed tracing integration.
         Dynamic configuration.
     Example:
     Coupon Service
               |
               v
     Envoy Sidecar
               |
               v


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 806

12/15/26, 6:48 PM                                                Interview Preparation Plan



     Customer Service Envoy
               |
               v
     Customer Service


     Envoy allows many communication capabilities to be implemented outside application code.
     Q114. What is Istiod?
     Answer:
     Istiod is the main Istio control-plane component.
     It consolidates capabilities that historically existed in separate components.
     It provides:
        1. Configuration distribution.
        2. Service discovery integration.
        3. Certificate authority functionality.
        4. Proxy configuration generation.
        5. Workload identity and certificate management.
     Istiod communicates with Envoy proxies using xDS APIs.
     Q115. What is xDS in Envoy?
     Answer:
     xDS is a family of APIs through which Envoy receives dynamic configuration.
     Important APIs:
     API                     Purpose
     LDS                     Listener Discovery Service
     RDS                     Route Discovery Service
     CDS                     Cluster Discovery Service
     EDS                     Endpoint Discovery Service
     SDS                     Secret Discovery Service
     ADS                     Aggregated Discovery Service

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 807

12/15/26, 6:48 PM                                                Interview Preparation Plan



     Example:
     Istiod
         |
         +---- LDS: Listeners
         |
         +---- RDS: Routes
         |
         +---- CDS: Clusters
         |
         +---- EDS: Endpoints
         |
         +---- SDS: Certificates


     Production example:
     You update a VirtualService to send 20% of traffic to a canary version.
     Istiod processes the configuration and distributes the required routing configuration to the
     relevant Envoy proxies.
     Envoy updates its configuration dynamically without requiring application Pod restarts.
     Q116. What is sidecar injection in Istio?
     Answer:
     Sidecar injection adds an Envoy proxy container to an application Pod.
     Istio supports automatic and manual injection.
     Enable automatic injection:
     kubectl label namespace production \
         istio-injection=enabled


     Deploy an application:
     kubectl apply -f coupon-deployment.yaml


     Verify:

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 808

12/15/26, 6:48 PM                                                Interview Preparation Plan




     kubectl get pods -n production


     A meshed Pod typically contains:
     coupon-api
     istio-proxy


     The injected proxy intercepts application traffic according to Istio's traffic interception
     configuration.
     Q117. How does Istio intercept application traffic?
     Answer:
     In the traditional sidecar architecture, Istio uses traffic redirection mechanisms, commonly
     iptables, to intercept traffic and route it through Envoy.
     Conceptually:




     The interception mechanism can differ depending on the Istio data-plane mode and CNI
     configuration.
     Important considerations:
         Inbound and outbound redirection.
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 809

12/15/26, 6:48 PM                                                Interview Preparation Plan



         Excluded ports and IP ranges.
         Pod network namespace.
         Istio CNI versus init-container configuration.
         NetworkPolicy interactions.
     Production issue: Incorrect redirection rules can cause application connectivity problems or
     unexpected traffic bypass.
     Q118. Explain the difference between control plane and data plane.
     Answer:
     Control plane                                                     Data plane
     Istiod                                                            Envoy
     Generates configuration                                           Executes configuration
     Manages certificates                                              Uses certificates
     Distributes routing policies                                      Routes requests
     Handles service discovery                                         Forwards traffic
     If Istiod temporarily becomes unavailable, already configured Envoy proxies can generally
     continue forwarding traffic using their last accepted configuration.
     However, new configuration, certificate operations and updates may be affected.
     This distinction is important for designing a highly available mesh.

     Section 2 – Istio security and mTLS
     Q119. What is mutual TLS in Istio?
     Answer:
     Mutual TLS authenticates both communicating parties using certificates.
     Traditional TLS:
     Client ---- TLS ----> Server


     mTLS:
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 810

12/15/26, 6:48 PM                                                     Interview Preparation Plan




     Client <--- Mutual TLS ---> Server


     Both workloads prove their identities.
     Benefits:
          Service identity verification.
          Encryption in transit.
          Reduced risk of impersonation.
          Stronger service-to-service security.
     Istio can automatically manage workload certificates and rotate them.
     Q120. What is PeerAuthentication?
     Answer:
     PeerAuthentication configures how Istio accepts incoming connections.
     Example:
     apiVersion: security.istio.io/v1
     kind: PeerAuthentication
     metadata:
         name: default
         namespace: production
     spec:
         mtls:
             mode: STRICT


     Modes:
     Mode                                              Meaning
     STRICT                                            Requires mTLS
     PERMISSIVE                                        Accepts plaintext or mTLS
     DISABLE                                           Disables Istio mTLS
      STRICT        is generally the target for a fully meshed workload environment.


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 811

12/15/26, 6:48 PM                                                Interview Preparation Plan



      PERMISSIVE  can be useful during migration, when both meshed and non-meshed
     workloads exist.
     Q121. What is DestinationRule? How is it related to mTLS?
     Answer:
     DestinationRule configures traffic policies applied after routing to a destination.
     Example:
     apiVersion: networking.istio.io/v1
     kind: DestinationRule
     metadata:
         name: customer-service
         namespace: production
     spec:
         host: customer-service
         trafficPolicy:
             tls:
                    mode: ISTIO_MUTUAL


      ISTIO_MUTUAL    configures Istio-managed mutual TLS for the upstream connection.
     Important distinction:
         PeerAuthentication controls how the destination accepts incoming traffic.
         DestinationRule controls client-side policies for outgoing traffic.
     Mismatched configurations can cause connection failures.
     Q122. What is AuthorizationPolicy?
     Answer:
     AuthorizationPolicy controls which workloads or users are allowed to access a service.
     Example:
     apiVersion: security.istio.io/v1
     kind: AuthorizationPolicy
     metadata:
         name: coupon-policy
         namespace: production



https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 812

12/15/26, 6:48 PM                                                Interview Preparation Plan



     spec:
         selector:
             matchLabels:
                    app: coupon-service
         action: ALLOW
         rules:
             - from:
                     - source:
                            principals:
                                - cluster.local/ns/production/sa/coupon-api
                    to:
                     - operation:
                            methods: ["POST"]
                            paths: ["/api/coupons/redeem"]


     This allows the specified workload identity to access the redemption endpoint.
     AuthorizationPolicy supports ALLOW, DENY, CUSTOM and AUDIT actions, subject to the
     configured policy semantics.
     Q123. What is RequestAuthentication?
     Answer:
     RequestAuthentication configures JWT authentication for incoming requests.
     Example:
     apiVersion: security.istio.io/v1
     kind: RequestAuthentication
     metadata:
         name: coupon-jwt
         namespace: production
     spec:
         selector:
             matchLabels:
                    app: coupon-service
         jwtRules:
             - issuer: "https://auth.example.com"
                    jwksUri: "https://auth.example.com/.well-known/jwks.json"


     It validates JWT tokens against the configured issuer and signing keys.
     Important distinction:
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 813

12/15/26, 6:48 PM                                                Interview Preparation Plan



         RequestAuthentication validates JWT credentials.
         AuthorizationPolicy decides whether the authenticated identity is allowed to perform an
         operation.
     Authentication does not automatically grant access.
     Q124. How does Istio certificate rotation work?
     Answer:
     Istio manages workload identity certificates through its control plane and certificate authority
     mechanisms.
     Conceptually:
       1. Workload receives an identity.
       2. Envoy obtains workload certificates.
       3. Certificates are used for mTLS.
       4. Certificates are renewed before expiration.
       5. Envoy receives updated secrets through SDS.
     Monitor:
          Certificate expiration.
          Certificate issuance failures.
          Istiod health.
          SDS synchronization.
          Workload identity configuration.
     Useful command:
     istioctl proxy-config secret \
         <pod-name> -n production


     Principal-level consideration: Certificate rotation should be tested under production-like
     load. A certificate management failure can affect service-to-service communication across
     many workloads simultaneously.




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 814

12/15/26, 6:48 PM                                                Interview Preparation Plan



     Section 3 – Traffic management and resilience
     Q125. What is a VirtualService in Istio?
     Answer:
     VirtualService defines routing rules for traffic.
     Example:
     apiVersion: networking.istio.io/v1
     kind: VirtualService
     metadata:
         name: coupon-routing
         namespace: production
     spec:
         hosts:
             - coupon-service
         http:
             - route:
                    - destination:
                            host: coupon-service
                            subset: stable
                        weight: 90
                    - destination:
                            host: coupon-service
                            subset: canary
                        weight: 10


     This sends:
         90% traffic to stable.
         10% traffic to canary.
     The corresponding subsets must be defined in a DestinationRule.
     Q126. What is DestinationRule and how do subsets work?
     Answer:
     DestinationRule defines destination-level traffic policies and subsets.
     Example:


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 815

12/15/26, 6:48 PM                                                Interview Preparation Plan




     apiVersion: networking.istio.io/v1
     kind: DestinationRule
     metadata:
         name: coupon-service
         namespace: production
     spec:
         host: coupon-service
         subsets:
             - name: stable
                    labels:
                     version: v1
             - name: canary
                    labels:
                     version: v2


     The Kubernetes Pods must have matching labels.
     VirtualService chooses the subset, while DestinationRule defines what that subset
     represents.
     Q127. How would you implement canary deployment using Istio?
     Answer:
     Suppose the current production version is v1 and the new version is v2.




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 816

12/15/26, 6:48 PM                                                Interview Preparation Plan



     Deployment stages:
     1% -> 5% -> 10% -> 25% -> 50% -> 100%


     At each stage, evaluate:
          Error rate.
          p95/p99 latency.
          CPU and memory.
          Business transaction success.
          Downstream dependency health.
     Istio handles routing, but an automated rollout controller or deployment pipeline should
     evaluate metrics and manage progression.
     Q128. What is traffic mirroring in Istio?
     Answer:
     Traffic mirroring copies requests to another destination without using the mirrored response
     for the original client response.
     Example:
     apiVersion: networking.istio.io/v1
     kind: VirtualService
     metadata:
         name: coupon-mirror
         namespace: production
     spec:
         hosts:
             - coupon-service
         http:
             - route:
                     - destination:
                            host: coupon-service
                            subset: stable
                    mirror:
                     host: coupon-service
                     subset: canary
                    mirrorPercentage:
                     value: 10




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 817

12/15/26, 6:48 PM                                                Interview Preparation Plan



     Use cases:
         Testing new application versions.
         Comparing backend behaviour.
         Validating performance.
     Important: Mirrored traffic can still create side effects if the target service writes to a
     database or triggers external actions. Use isolated data and safe test environments.
     Q129. How do retries work in Istio?
     Answer:
     Istio can retry failed requests according to configured rules.
     Example:
     apiVersion: networking.istio.io/v1
     kind: VirtualService
     metadata:
         name: coupon-retry
         namespace: production
     spec:
         hosts:
             - coupon-service
         http:
             - route:
                     - destination:
                            host: coupon-service
                    retries:
                     attempts: 2
                     perTryTimeout: 1s
                     retryOn: connect-failure,reset,5xx


     Retries can improve resilience against transient failures.
     However, they can cause retry storms if every service retries independently.
     For coupon redemption, retry safety requires application-level idempotency.
     Q130. Explain circuit breaking in Istio.
     Answer:

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 818

12/15/26, 6:48 PM                                                Interview Preparation Plan



     Istio uses DestinationRule connection-pool settings and outlier detection to control traffic to
     unhealthy endpoints.
     Example:
     apiVersion: networking.istio.io/v1
     kind: DestinationRule
     metadata:
         name: coupon-resilience
         namespace: production
     spec:
         host: coupon-service
         trafficPolicy:
               connectionPool:
                    tcp:
                     maxConnections: 100
                    http:
                     http1MaxPendingRequests: 50
                     maxRequestsPerConnection: 10
               outlierDetection:
                    consecutive5xxErrors: 5
                    interval: 10s
                    baseEjectionTime: 30s


     This configures connection limits and removes repeatedly failing endpoints from load
     balancing temporarily.
     It is not a global application-level circuit breaker. Ejection is performed independently by
     proxies and is not a substitute for application resilience.
     Q131. What is the difference between Ingress Gateway and Egress Gateway?
     Answer:
     Ingress Gateway:
     Controls incoming traffic entering the service mesh.
     Internet
           |
     Load Balancer
           |
     Istio Ingress Gateway



https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 819

12/15/26, 6:48 PM                                                Interview Preparation Plan



           |
     Internal Service


     Egress Gateway:
     Controls outbound traffic leaving the mesh.
     Internal Service
           |
     Envoy
           |
     Istio Egress Gateway
           |

## Original PDF page 820

12/15/26, 6:48 PM                                                Interview Preparation Plan



                    protocol: HTTPS
         location: MESH_EXTERNAL
         resolution: DNS


     It allows mesh workloads to interact with external services under defined policies.
     This is useful when coupon services depend on external payment or partner APIs.

     Section 4 – Advanced mesh architecture
     Q133. Explain Istio sidecar mode versus ambient mode.
     Answer:
     Traditional Istio uses an Envoy sidecar in each application Pod.
     Ambient mode separates the data plane into:
         ztunnel: Handles secure L4 connectivity and identity.
         Waypoint proxy: Provides L7 capabilities where needed.




     Sidecar                                                         Ambient
     Proxy per application Pod                                       Shared node-level L4 proxy
     Strong per-Pod proxy isolation                                  Reduced sidecar overhead

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 821

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Mature deployment pattern                                       Different operational model
     L7 policy via sidecar                                           L7 via waypoint proxy
     Ambient mode can reduce resource overhead in large clusters, but migration requires
     validating networking, policy and observability behaviour.
     Q134. How would you design a multi-cluster Istio service mesh?
     Answer:
     I would first decide whether the clusters are in the same network or connected through
     separate networks.
     Possible architecture:




     Important considerations:
         Primary-remote versus multi-primary topology.
         Shared or separate trust domains.
         East-west gateways.
         DNS and service discovery.
         Network connectivity.
         Certificate authority and identity.
         Cross-region latency.
         Failover behaviour.
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 822

12/15/26, 6:48 PM                                                Interview Preparation Plan



         Configuration synchronization.
     For a multi-region coupon platform, I would avoid making every request depend on a remote-
     region service unless business requirements explicitly require it.
     Q135. How do you troubleshoot Istio 503 errors?
     Answer:
     First inspect the Envoy response flags and response details.
     Useful commands:
     kubectl logs <pod> -c istio-proxy -n production



     istioctl proxy-status



     istioctl proxy-config clusters \
         <pod-name> -n production



     istioctl proxy-config endpoints \
         <pod-name> -n production


     Common Envoy response flags:
     Flag                  Meaning
     UF                    Upstream connection failure
     NR                    No route configured
     UC                    Upstream connection termination
     UH                    No healthy upstream
     UO                    Upstream overflow
     UT                    Upstream request timeout
     Example troubleshooting:
     503 UH – No healthy upstream
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 823

12/15/26, 6:48 PM                                                         Interview Preparation Plan



     Check:
     kubectl get endpoints coupon-service -n production
     kubectl get pods -l app=coupon-service -n production
     kubectl describe svc coupon-service -n production


     Possible causes:
         No healthy Pods.
         Incorrect Service selectors.
         Failed readiness probes.
         Incorrect DestinationRule subsets.
         Missing endpoints in Envoy.
     Principal-level approach: Trace the request through the gateway, source proxy, destination
     proxy and application. Don't assume every 503 is an Istio problem.
     Q136. What is istioctl proxy-status? How do you use it?
     Answer:
     istioctl proxy-status shows synchronization status between Envoy proxies and Istiod.

     Example:
     istioctl proxy-status


     Typical output:
     NAME                                      CDS               LDS      EDS            RDS
     coupon-api-abc                            SYNCED            SYNCED   SYNCED         SYNCED
     customer-api-xyz                          SYNCED            SYNCED   STALE          SYNCED


     A stale status can indicate that a proxy has not accepted or received the latest configuration
     for a resource type.
     Further investigation:
     istioctl proxy-config listener \
         coupon-api-abc -n production




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 824

12/15/26, 6:48 PM                                                Interview Preparation Plan



     istioctl proxy-config route \
         coupon-api-abc -n production


     istioctl proxy-config cluster \
         coupon-api-abc -n production



     Q137. How do you troubleshoot an mTLS handshake failure?
     Answer:
     Possible causes:
         PeerAuthentication set to STRICT while the caller is not meshed.
         Incorrect DestinationRule TLS mode.
         Certificate expiration.
         Trust-domain mismatch.
         SDS synchronization failure.
         Incorrect workload identity.
         TLS configuration conflict.
     Commands:
     istioctl proxy-config secret \
         <pod-name> -n production



     istioctl proxy-status



     kubectl logs <pod-name> \
         -c istio-proxy -n production


     Also inspect:
     kubectl get peerauthentication -A
     kubectl get destinationrule -A


     Principal-level answer: Validate both sides of the connection. A successful source-side
     configuration does not guarantee that the destination accepts the same security mode.


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 825

12/15/26, 6:48 PM                                                Interview Preparation Plan



     Q138. How do you optimize Istio performance for thousands of microservices?
     Answer:
     I would optimize at both proxy and control-plane levels.
     Data-plane optimization:
         Tune proxy CPU and memory requests.
         Avoid unnecessary L7 filters.
         Reduce telemetry cardinality.
         Avoid excessive access logging.
         Use appropriate connection pools.
         Evaluate sidecar versus ambient mode.
     Control-plane optimization:
         Scale Istiod according to proxy and configuration load.
         Reduce unnecessary configuration scope.
         Monitor xDS synchronization.
         Avoid overly broad configuration distribution.
         Plan upgrades carefully.
     Observability:
     Track:
         Proxy CPU and memory.
         Request latency.
         Connection count.
         xDS push duration.
         Configuration synchronization errors.
         503 response flags.
         Control-plane availability.
     A mesh rollout should be tested incrementally, beginning with a small number of services.
     Q139. What is the difference between Istio, Linkerd and Consul service mesh?
     Answer:
     Linkerd and Consul are alternatives to Istio for service networking.
     Feature                        Istio                         Linkerd                     Consul

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 826

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Main focus                     Rich traffic management and Simplicity and                Service networking
                                    security                    lightweight operation         and discovery
     Data plane                     Envoy by default in         Linkerd proxy                 Envoy integration
                                    traditional sidecar mode
     Kubernetes                     Strong                      Strong                        Strong
     support
     Traffic                        Extensive                     More focused                Extensive capabilities
     management
     Multi-platform                 Supported                     More Kubernetes-            Broad service
     networking                                                   focused                     networking
     Operational                    Relatively high               Generally simpler           Depends on
     complexity                                                                               deployment
     For a large Kubernetes-based platform, Istio offers rich policy and traffic-management
     capabilities.
     However, I would select based on operational complexity, performance, security
     requirements, team expertise and ecosystem integration.
     Q140. How would you implement GitOps for Istio configuration across 1,000+
     Kubernetes clusters?
     Answer:
     I would use Argo CD or another GitOps controller to manage mesh configuration through
     version-controlled repositories.
     Architecture:




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 827

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Repository structure:
     istio-platform/
     ├── base/
     │       ├── peerauthentication/
     │       ├── authorization/
     │       └── destination-rules/
     ├── environments/
     │       ├── development/
     │       ├── staging/
     │       └── production/
     └── clusters/
             ├── singapore/
             ├── japan/
             └── europe/


     Implementation strategy:
       1. Maintain reusable base configurations.
       2. Use environment-specific overlays.
       3. Validate CRDs and schemas in CI.
       4. Run security-policy checks.
       5. Deploy to development first.
       6. Progress through staging and canary clusters.
       7. Roll out to production in controlled waves.
       8. Monitor xDS synchronization and service health.
       9. Roll back faulty configuration.
     Principal-level consideration: A bad mesh configuration can affect thousands of services
     simultaneously. GitOps should include blast-radius controls, staged rollout, policy validation
     and tested rollback procedures.

     Production scenario exercises
     These are the scenarios I would expect a Lead/Principal SRE candidate to reason through.

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 828

12/15/26, 6:48 PM                                                Interview Preparation Plan



        Scenario 1 – Istio upgrade causes 503 errors
        After upgrading Istio, multiple microservices start returning 503.
        Expected investigation:
             Compare proxy and control-plane versions.
             Inspect xDS synchronization.
             Validate DestinationRule and PeerAuthentication.
             Check Envoy response flags.
             Inspect endpoints and sidecar logs.
             Roll back the affected rollout if required.
        Principal decision: Upgrade the mesh through canary clusters and compatibility
        validation, not all production clusters at once.

        Scenario 2 – Strict mTLS migration breaks legacy workloads
        You enable STRICT mode, and non-meshed applications can no longer communicate.
        Expected investigation:
            Identify non-meshed workloads.
            Check injection and proxy status.
            Validate identity and certificate distribution.
            Migrate namespace by namespace.
            Verify service dependencies before enforcing STRICT.
        Principal decision: Establish a workload inventory and migration plan before enforcing
        mesh-wide security.

        Scenario 3 – Envoy CPU increases during a coupon campaign
        Application CPU is normal, but Envoy consumes significant CPU.
        Expected investigation:
            Request and connection rates.
            Access logging volume.
            Telemetry filters.
            Retry behaviour.
            Proxy connection pools.
            L7 filter configuration.
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 829

12/15/26, 6:48 PM                                                Interview Preparation Plan



        Principal decision: Separate useful security and observability features from unnecessary
        per-request processing overhead.

        Scenario 4 – Cross-region service calls become slow
        Singapore coupon services call Japan customer services. p99 latency increases.
        Expected investigation:
            Cross-region network RTT.
            DNS and endpoint discovery.
            East-west gateway health.
            Connection reuse.
            Retry amplification.
            Application dependency design.
        Principal decision: Evaluate data locality and regional service ownership rather than
        attempting to solve every cross-region dependency with proxy tuning.

     Essential Istio troubleshooting commands
     Command                                                               Purpose
      istioctl version                                                     Control-plane and client versions
      istioctl proxy-status                                                Proxy synchronization
      istioctl analyze                                                     Configuration analysis
      istioctl proxy-config cluster                                        Inspect Envoy clusters
      istioctl proxy-config endpoint                                       Inspect endpoints
      istioctl proxy-config route                                          Inspect routes
      istioctl proxy-config listener                                       Inspect listeners
      istioctl proxy-config secret                                         Inspect certificates
      kubectl get peerauthentication -A                                    Inspect mTLS policies
      kubectl get authorizationpolicy -A                                   Inspect authorization
      kubectl get virtualservice -A                                        Inspect traffic routing
      kubectl get destinationrule -A                                       Inspect destination policies
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 830

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Batch 14 – Revision checklist
        Revision progress                                                                     0/20
               Service mesh architecture and use cases
               Istio control plane and data plane
               Envoy proxy internals
               Istiod architecture
               xDS APIs: LDS, RDS, CDS, EDS, SDS, ADS
               Sidecar injection and traffic interception
               PeerAuthentication and DestinationRule
               AuthorizationPolicy and RequestAuthentication
               mTLS and certificate rotation
               VirtualService and DestinationRule subsets
               Canary and traffic mirroring
               Retries, timeouts and circuit breaking
               Ingress and egress gateways
               ServiceEntry
               Sidecar vs ambient mode
               Multi-cluster Istio
               503 response flags and troubleshooting
               istioctl proxy-status and proxy-config
               mTLS handshake debugging
               Istio performance and GitOps at scale
       Batch 14 completed



https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

