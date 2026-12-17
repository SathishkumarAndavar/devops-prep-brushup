# Conversation archive — source lines 10001–15000

     Answer: Break total latency into DNS, TCP, TLS, gateway, application processing and
     database time. Use distributed tracing to locate the dominant delay.
     E. Linux network commands and production debugging
     46. How do you identify which process is listening on port 8080?
     sudo ss -tulnp | grep ':8080'
     sudo lsof -i :8080
     sudo fuser -v 8080/tcp


     Scenario: A new application cannot start because the port is already occupied.
     Solution: Identify the process, inspect its service ownership and determine whether the port
     assignment is intentional before changing configuration or stopping anything.
     47. How do you capture network packets to debug a production connection issue?
     Scenario: A backend intermittently fails to respond.
     # Capture traffic on all interfaces
     sudo tcpdump -ni any host <IP>



https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 271 / 922

12/15/26, 6:48 PM                                                Interview Preparation Plan




     # Capture port-specific traffic
     sudo tcpdump -ni any port 443


     # Save capture
     sudo tcpdump -ni any -w /tmp/capture.pcap host <IP>


     # Read capture
     tcpdump -nn -r /tmp/capture.pcap


     Answer: Capture only the relevant traffic, protect sensitive packet data, and inspect
     SYN/SYN-ACK, retransmissions, resets, DNS and TLS records as appropriate.
     Senior-level consideration: Use narrow filters and short capture windows. Packet captures
     can contain sensitive application metadata or credentials in unencrypted protocols.
     48. How do you troubleshoot a firewall rule that blocks application traffic?
     # Linux firewall inspection
     sudo nft list ruleset
     sudo iptables -L -n -v


     # Connection test
     nc -vz <HOST> <PORT>


     # Inspect traffic
     sudo tcpdump -ni any port <PORT>


     Scenario: The application is healthy, but requests are dropped before reaching it.
     Answer: Validate source IP, destination IP, protocol, port, interface, routing and both
     directions of traffic. Compare packet captures before and after the firewall when possible.
     49. How do you identify whether the issue is DNS, TCP, TLS or HTTP?
     Scenario: An application reports a generic connection failed error.
     # DNS
     dig app.example.com


     # TCP
     nc -vz app.example.com 443



https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 272 / 922

12/15/26, 6:48 PM                                                Interview Preparation Plan




     # TLS
     openssl s_client -connect app.example.com:443 \
         -servername app.example.com


     # HTTP
     curl -v https://app.example.com


     Troubleshooting decision tree




     Senior-level answer: This is my standard debugging sequence because it identifies the first
     failing layer and prevents random changes across multiple systems.
     50. How do you troubleshoot high network traffic on a Linux server?
     sar -n DEV 1
     ip -s link
     ss -s
     sudo iftop -i eth0
     sudo nethogs eth0
     sudo tcpdump -ni eth0


     Scenario: A server has high outbound traffic and network costs are increasing.
     Answer:
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 273 / 922

12/15/26, 6:48 PM                                                Interview Preparation Plan



          Identify interfaces and traffic direction.
          Identify top processes and destinations.
          Check traffic volume and connection counts.
          Investigate unexpected data transfers.
          Validate backup, logging and replication workloads.
          Apply egress controls where necessary.
     Senior-level explanation: I would identify whether traffic is legitimate workload growth, data
     replication, misconfiguration or a security incident before applying throttling.
     F. Advanced networking and system design
     51. Design a highly available DNS architecture for a global application.
     Scenario: Users in Singapore, India and Europe must reach healthy regional application
     endpoints.
     Architecture




     Design decisions:
         Geo-based or latency-based routing.
         Health-checked endpoints.
         Appropriate DNS TTL.
         Regional failover capacity.
         Data residency and replication constraints.
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 274 / 922

12/15/26, 6:48 PM                                                Interview Preparation Plan



         Disaster recovery and failback procedures.
     Senior-level answer: DNS failover is not instantaneous for every client because of caching
     and active connections. I would combine DNS traffic management with regional health
     checks, connection draining and tested disaster recovery procedures.
     52. Design a secure egress architecture for 1,000 Kubernetes workloads.
     Scenario: Thousands of Pods need to call external APIs, but security requires centralized
     egress visibility.
     Architecture




     Design:
          Private worker nodes.
          Controlled egress gateways.
          NAT with appropriate capacity.
          FQDN or IP-based policy where supported.
          Egress logging and monitoring.
          Per-workload identity where possible.
     Senior-level answer: I would avoid allowing unrestricted outbound access from every Pod.
     Egress policy should be explicit, observable and resilient. Centralization must also account
     for throughput, availability and source-port capacity.

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 275 / 922

12/15/26, 6:48 PM                                                Interview Preparation Plan



     53. How would you troubleshoot an intermittent network issue across multiple cloud
     regions?
     Scenario: Services in Singapore intermittently fail when calling a service in India.
     Commands and tools
     mtr -rw <DESTINATION>
     traceroute <DESTINATION>
     nc -vz <DESTINATION> <PORT>
     curl -v https://<DESTINATION>


     Cloud checks:
         VPC routes.
         Transit Gateway or cloud interconnect.
         VPN tunnel state.
         Firewall and security rules.
         MTU and encapsulation.
         Regional service health.
         Network flow logs.
     Senior-level answer: I would correlate failure timestamps across both regions and trace the
     forward and return paths. I would also compare packet loss, latency, retransmissions and
     application timeouts to determine whether the issue is in the network or the destination
     service.
     54. How would you design network isolation for a multi-tenant Kubernetes platform?
     Architecture




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 276 / 922

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Design:
         Namespace isolation.
         Default-deny NetworkPolicies.
         Explicit ingress and egress rules.
         RBAC boundaries.
         Resource quotas and limits.
         Separate node pools for stronger workload isolation where needed.
         Dedicated clusters for high-risk tenants.
     Senior-level answer: Namespaces alone do not provide strong security isolation. I would
     combine network policies, identity, admission controls and resource isolation. For highly
     sensitive tenants, separate clusters or accounts may be appropriate.
     55. Design an end-to-end network debugging strategy for a production outage.
     Scenario: A customer-facing application is returning intermittent timeouts. The
     infrastructure, networking and application teams disagree about the root cause.
     Architecture




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 277 / 922

12/15/26, 6:48 PM                                                Interview Preparation Plan



     Investigation checklist
     # DNS
     dig app.example.com


     # Routing
     ip route get <DESTINATION_IP>


     # TCP
     nc -vz app.example.com 443
     ss -s


     # TLS
     openssl s_client -connect app.example.com:443 \
         -servername app.example.com


     # HTTP
     curl -v https://app.example.com


     # Packet-level evidence
     sudo tcpdump -ni any host <DESTINATION_IP>


     # Linux resource checks
     top
     vmstat 1
     iostat -xz 1


     Principal-level answer:
     I would establish the impact, scope and start time first. Then I would trace representative
     failed requests across DNS, transport, TLS, load balancing, application and dependencies.
     I would correlate logs, traces, metrics and packet captures using synchronized timestamps.
     Once the first failing layer is established, I would mitigate the issue, verify recovery from the
     customer perspective, preserve evidence and lead a blameless post-incident review.

       Batch 1 complete — 55 questions
     You said:
                                                                                              Batch 2


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 278 / 922

12/15/26, 6:48 PM                                                Interview Preparation Plan



     ChatGPT said:
     Batch 2 of 10 — Docker, Containers and Kubernetes Architecture
       Questions 56–110
     This batch focuses on practical container and Kubernetes interview scenarios, including
     container internals, Pod creation lifecycle, API server, etcd, scheduler, controllers, kubelet,
     kube-proxy, CNI, containerd, probes and production debugging.
     A. Docker and container internals
     56. Explain what happens internally when you execute docker run nginx .
     Scenario: You execute docker run -d -p 8080:80 nginx . The interviewer asks what
     happens behind the scenes.
     Architecture




     Commands
     docker run -d --name web -p 8080:80 nginx


     docker ps
     docker inspect web
     docker logs web
     docker stats web



https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 279 / 922

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Internal steps:
       1. Docker CLI sends the request to the Docker daemon.
       2. Daemon checks whether the image exists locally.
       3. If absent, it pulls the image from a registry.
       4. It creates the container filesystem from image layers.
       5. It configures namespaces and cgroups.
       6. It configures networking and port publishing.
       7. The runtime starts the container's main process.
     Verification
     curl http://localhost:8080
     docker inspect web


     Senior-level explanation: A container is not a virtual machine. It is an isolated process using
     Linux kernel primitives. The container shares the host kernel but has isolated views of
     resources such as processes, networking and filesystems.
     57. What is the difference between a container and a virtual machine?
     Scenario: Your organization runs 200 microservices and wants to migrate from VMs to
     Kubernetes.




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 280 / 922

12/15/26, 6:48 PM                                                Interview Preparation Plan



     Virtual machine                                                             Container
     Has guest OS                                                                Shares host kernel
     Higher overhead                                                             Generally lower overhead
     Stronger OS-level isolation                                                 Process-level isolation
     Boots a guest OS                                                            Starts application process
     Useful for heterogeneous OS workloads                                       Useful for microservices
     Senior-level answer: Containers improve density and deployment speed, but they are not a
     replacement for every VM security boundary. I would choose based on isolation,
     compatibility, operational cost and workload requirements.
     58. Explain Docker image layers and how Docker optimizes image storage.
     Scenario: Your CI/CD pipeline builds a 2 GB image, slowing deployments.
     Architecture




     Commands
     docker history myapp:latest
     docker image inspect myapp:latest
     docker images
     docker system df


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 281 / 922

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Example Dockerfile
     FROM python:3.12-slim


     WORKDIR /app


     COPY requirements.txt .
     RUN pip install --no-cache-dir -r requirements.txt


     COPY src/ .


     CMD ["python", "app.py"]


     Optimization:
         Use smaller base images.
         Use multi-stage builds.
         Separate dependency layers from frequently changing source.
         Avoid unnecessary packages.
         Use .dockerignore .
         Remove build tools from runtime images.
     Senior-level answer: Docker uses layered, content-addressable image storage. Reusing
     unchanged layers reduces build time and registry transfer, but cache correctness and
     reproducibility matter.
     59. How would you reduce a Docker image from 1 GB to 100 MB?
     Scenario: Kubernetes deployments are slow because images are huge.
     Architecture




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 282 / 922

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Multi-stage example
     FROM golang:1.24 AS builder


     WORKDIR /src
     COPY . .
     RUN CGO_ENABLED=0 go build -o app .


     FROM gcr.io/distroless/static-debian12


     COPY --from=builder /src/app /app


     USER nonroot:nonroot
     ENTRYPOINT ["/app"]


     Commands
     docker build -t myapp:v1 .
     docker images myapp
     docker history myapp:v1


     Solution: Remove build dependencies from the final image, reduce package count, exclude
     unnecessary files and optimize application dependencies.
     Senior-level consideration: Distroless or scratch images reduce attack surface but can
     make debugging harder. Maintain a separate debugging workflow.
     60. What is the difference between CMD and ENTRYPOINT in Docker?
     Scenario: A container exits immediately because the startup command is incorrect.
     FROM ubuntu:24.04


     ENTRYPOINT ["python3"]
     CMD ["app.py"]


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 283 / 922

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Explanation:
         ENTRYPOINT defines the main executable.
         CMD provides default arguments or a default command.
         Docker command-line arguments can override CMD and interact with ENTRYPOINT.
     Commands
     docker run myapp
     docker run myapp script.py
     docker inspect myapp


     Senior-level answer: Prefer exec-form syntax for proper signal handling and predictable PID
     1 behavior. Shell-form commands can introduce an extra shell process and affect signal
     propagation.
     61. Why does a Docker container exit immediately after starting?
     Scenario: docker run -d nginx works, but your custom container exits with status 0.
     docker ps -a
     docker logs <CONTAINER>
     docker inspect <CONTAINER>
     docker events


     Architecture




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 284 / 922

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Common causes:
         Main process completes.
         Application crashes.
         Entrypoint is incorrect.
         Configuration file is missing.
         Application runs in the background and exits.
     Solution: Ensure the container's main application runs in the foreground and properly
     handles termination signals.
     62. Explain Docker networking modes.
     Scenario: Two containers cannot communicate with each other.




     Types:
        Bridge: Default isolated network for containers.
        Host: Shares host network namespace.
        None: No normal network connectivity.
        Overlay: Multi-host container networking in supported platforms.
     Commands

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 285 / 922

12/15/26, 6:48 PM                                                Interview Preparation Plan




     docker network ls
     docker network inspect bridge
     docker network create app-network
     docker network connect app-network <CONTAINER>


     Senior-level answer: Use user-defined bridge networks for container-to-container
     communication on a single Docker host. For Kubernetes, use the cluster's CNI networking
     model instead.
     63. A container cannot access the internet. How do you troubleshoot?
     docker exec -it <CONTAINER> sh


     # Inside container
     cat /etc/resolv.conf
     ip route
     nslookup google.com
     wget -S https://google.com


     On the Docker host:
     docker network inspect bridge
     ip addr
     ip route
     sudo iptables -t nat -L -n -v


     Scenario: The container can communicate with the host but cannot reach external services.
     Investigate:
          DNS configuration.
          Docker bridge.
          NAT and masquerading.
          Host firewall.
          Default route.
          Proxy configuration.
     Senior-level answer: I would distinguish DNS failure from outbound routing failure and host
     firewall restrictions. A working host connection does not guarantee the container has a
     working NAT path.
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 286 / 922

12/15/26, 6:48 PM                                                Interview Preparation Plan




     64. Explain Linux namespaces and cgroups. How do they provide container
     isolation?
     Architecture




     Commands
     # Namespace information
     lsns


     # Process namespaces
     ls -l /proc/<PID>/ns/


     # Cgroup membership
     cat /proc/<PID>/cgroup


     # Cgroup configuration
     mount | grep cgroup


     Answer:
         Namespaces isolate resource views.
         Cgroups control and account for resource usage.
     Senior-level explanation: Containers rely on kernel features, not a separate guest kernel.
     Namespaces provide isolation; cgroups provide resource accounting and constraints.
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 287 / 922

12/15/26, 6:48 PM                                                Interview Preparation Plan




     65. A container consumes all host CPU. How do you restrict it?
     Scenario: One application affects every other workload on the Docker host.
     docker update --cpus=2 --memory=2g <CONTAINER>


     docker stats
     docker inspect <CONTAINER>


     Run with limits:
     docker run -d \
         --name app \
         --cpus=2 \
         --memory=2g \
         nginx


     Answer: CPU quota and memory limits help prevent noisy-neighbor behavior.
     Senior-level consideration: CPU throttling can increase latency. Set limits based on
     observed workload characteristics rather than arbitrary values.
     66. What happens when a container exceeds its memory limit?
     Scenario: Your container unexpectedly exits with exit code 137.
     docker inspect <CONTAINER>
     docker stats
     dmesg -T | grep -i oom


     Architecture




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 288 / 922

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Answer: The kernel may invoke OOM handling within the memory cgroup, killing one or more
     processes.
     Solution: Check memory usage, application leaks, heap sizing and workload demand.
     Increase the limit only after understanding the reason.
     67. How do you debug a Docker container in production when it has no shell?
     Scenario: A distroless container is running, but the application is failing.
     docker inspect <CONTAINER>
     docker logs <CONTAINER>
     docker top <CONTAINER>
     docker stats <CONTAINER>


     Solution:
         Inspect application logs.
         Check process arguments and environment safely.
         Use host-side tools for network and process inspection.
         Use a temporary debug container where supported.
         Avoid modifying production images just to add debugging utilities.
     Senior-level answer: Minimal production images reduce attack surface. Debugging should
     be designed separately using ephemeral diagnostic tools, logs, metrics and tracing.
     68. Explain Docker volumes, bind mounts and tmpfs mounts.
     Scenario: A database container loses data after it is deleted.




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 289 / 922

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Commands
     docker volume create db-data


     docker run -d \
         --name mysql \
         -v db-data:/var/lib/mysql \
         mysql:8


     docker volume inspect db-data


     Answer:
         Container writable layer is tied to container lifecycle.
         Named volume is Docker-managed persistent storage.
         Bind mount maps a host path.
         tmpfs provides temporary memory-backed storage.
     Senior-level answer: Database persistence should use reliable storage, backups and tested
     recovery. A Docker volume alone does not provide high availability or disaster recovery.
     69. How do you troubleshoot Docker image pull failures?
     Scenario: CI/CD fails with unauthorized , manifest unknown or registry rate-limit errors.
     docker pull nginx:latest
     docker login <REGISTRY>
     docker manifest inspect nginx:latest
     docker image ls


     Investigate:
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 290 / 922

12/15/26, 6:48 PM                                                Interview Preparation Plan




         Registry credentials.
         Image name and tag.
         Architecture compatibility.
         Network and proxy.
         Rate limits.
         Registry availability.
     Senior-level answer: Use immutable image digests in production, authenticate securely, and
     consider registry mirrors and caching for large fleets.
     70. How would you secure Docker containers?
     Scenario: Security audit finds containers running as root with unnecessary Linux
     capabilities.
     Example
     FROM python:3.12-slim


     WORKDIR /app
     COPY . .
     RUN useradd -r appuser


     USER appuser
     CMD ["python", "app.py"]


     Run with restricted privileges:
     docker run -d \
         --read-only \
         --cap-drop=ALL \
         --security-opt=no-new-privileges \
         --memory=512m \
         myapp:v1


     Security checklist:
        Non-root execution.
        Drop unnecessary capabilities.
        Read-only root filesystem.
        No privileged containers unless justified.
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 291 / 922

12/15/26, 6:48 PM                                                Interview Preparation Plan



         Scan images.
         Use secrets management.
         Patch base images.
     Senior-level answer: Security must cover the image supply chain, runtime privileges, host
     kernel and network access—not just the Dockerfile.
     71. What is a multi-stage Docker build, and how does it improve security?
     Scenario: A Java application image includes compilers, source code and build tools.
     FROM maven:3.9-eclipse-temurin-21 AS builder


     WORKDIR /src
     COPY pom.xml .
     COPY src ./src
     RUN mvn package -DskipTests


     FROM eclipse-temurin:21-jre


     WORKDIR /app
     COPY --from=builder /src/target/app.jar app.jar


     USER 10001
     ENTRYPOINT ["java", "-jar", "app.jar"]


     Answer: The build stage contains compilation tools; the runtime stage contains only what is
     required to run the application.
     Senior-level consideration: Use reproducible dependencies, image scanning, trusted base
     images and signed artifacts.
     72. How do you debug a Docker container that cannot connect to another
     container?
     docker network ls
     docker network inspect app-network


     docker inspect <CONTAINER>


     docker exec -it <CONTAINER> sh




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 292 / 922

12/15/26, 6:48 PM                                                Interview Preparation Plan



     Scenario: Frontend cannot reach backend by container name.
     Investigate:
         Are both containers on the same user-defined network?
         Is the backend listening on the expected port?
         Does container DNS resolve the backend name?
         Is the backend bound to the correct interface?
     Senior-level answer: On user-defined bridge networks, Docker provides name-based
     service discovery. Containers on the default bridge have different behavior.
     73. What is PID 1 inside a container, and why does it matter?
     Scenario: Containers fail to terminate gracefully during deployments.
     Answer: The first process in the container PID namespace has PID 1. It is responsible for
     process lifecycle and signal handling.
     Commands
     docker exec <CONTAINER> ps -ef
     docker inspect <CONTAINER>


     Solution:
         Use exec-form ENTRYPOINT.
         Ensure the main process handles SIGTERM.
         Reap child processes.
         Use a suitable init process such as tini when necessary.
     Senior-level answer: Kubernetes and Docker send termination signals to the container's
     main process. Incorrect PID 1 behavior can prevent graceful shutdown and cause forced
     termination.
     74. Your container has the correct image but fails with exec format error .
     What is wrong?
     Scenario: An image built on ARM runs on an AMD64 Kubernetes node.
     docker image inspect myapp:latest \
         --format '{{.Architecture}}/{{.Os}}'



https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 293 / 922

12/15/26, 6:48 PM                                                Interview Preparation Plan




     uname -m


     Build multi-platform images:
     docker buildx build \
         --platform linux/amd64,linux/arm64 \
         -t myapp:v1 \
         --push .


     Answer: The image architecture is incompatible with the execution environment, or the
     entrypoint binary has an incompatible format.
     Senior-level consideration: Build and test platform-specific artifacts and use manifest lists
     for multi-architecture deployments.
     75. How would you design a secure Docker-based microservices deployment?
     Architecture




     Design:
         Use minimal images.
         Pin image digests.
         Scan dependencies and container layers.
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 294 / 922

12/15/26, 6:48 PM                                                       Interview Preparation Plan



         Sign and verify artifacts.
         Run non-root.
         Restrict capabilities.
         Apply resource limits.
         Centralize observability.
         Manage secrets outside the image.
     Senior-level answer: I would implement supply-chain security and runtime security as one
     continuous lifecycle rather than considering container security a deployment-time activity.

     B. Kubernetes architecture and control plane
     76. Explain the complete Kubernetes architecture.
     Scenario: You are asked to design a Kubernetes platform supporting 1,000 clusters and
     multiple engineering teams.
     Architecture




     Components
     Component                                              Responsibility
     kube-apiserver                                         Kubernetes API entry point

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 295 / 922

12/15/26, 6:48 PM                                                       Interview Preparation Plan




     etcd                                                   Cluster state storage
     kube-scheduler                                         Assigns unscheduled Pods to nodes
     controller-manager                                     Runs reconciliation controllers
     kubelet                                                Ensures Pods run on assigned node
     container runtime                                      Creates and manages containers
     kube-proxy / dataplane                                 Implements Service networking behavior
     Commands
     kubectl cluster-info
     kubectl get nodes -o wide
     kubectl get componentstatuses
     kubectl get pods -n kube-system


     Senior-level answer: Kubernetes is a declarative control system. Users submit desired state
     through the API server, controllers reconcile actual state toward desired state, and kubelets
     ensure assigned workloads run on nodes.
     Note: kube-proxy may be replaced by an alternative dataplane, and managed services
     abstract away parts of the control plane.
     77. What happens internally when you execute kubectl create deployment
     nginx --image=nginx ?

     Scenario: The interviewer asks you to explain everything that happens after running the
     command.
     Architecture




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 296 / 922

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Commands
     kubectl create deployment nginx --image=nginx
     kubectl get deployment
     kubectl get rs
     kubectl get pods -o wide
     kubectl describe pod <POD>
     kubectl get events --sort-by=.lastTimestamp


     Step-by-step explanation:
       1. kubectl sends an API request.
       2. API server authenticates and authorizes the request.
       3. Admission controls and validation run.
       4. Deployment object is persisted in etcd.
       5. Deployment controller creates a ReplicaSet.
       6. ReplicaSet controller creates Pods.
       7. Scheduler selects a suitable node.
       8. Kubelet observes the assigned Pod.
       9. Container runtime pulls images and creates containers.
     10. CNI configures Pod networking.
     11. Kubelet reports Pod status.
     12. Readiness determines when the Pod can receive Service traffic.
     Senior-level answer: A Pod is not created directly by the scheduler. The controllers create it;
     the scheduler assigns a node; the kubelet on that node starts it.
     78. What happens internally when you execute kubectl apply -f pod.yaml ?
     Scenario: A Pod manifest is submitted, but the Pod remains Pending.
     Example manifest
     apiVersion: v1
     kind: Pod


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 297 / 922

12/15/26, 6:48 PM                                                Interview Preparation Plan



     metadata:
         name: nginx
     spec:
         containers:
             - name: nginx
                    image: nginx:1.27
                    ports:
                     - containerPort: 80


     Commands
     kubectl apply -f pod.yaml
     kubectl get pod nginx -o wide
     kubectl describe pod nginx
     kubectl get events --sort-by=.lastTimestamp


     Explanation:
         Client reads and submits the manifest.
         API server validates the request.
         Authentication and authorization are evaluated.
         Admission policies may mutate or reject it.
         API server persists the object.
         Scheduler assigns a node.
         Kubelet starts the Pod.
         Status is continuously updated.
     Senior-level consideration: A successful kubectl apply only means the API request     succeeded. It does not mean the workload is running or ready.
     79. What is etcd? Why is it critical to Kubernetes?
     Scenario: Your Kubernetes control plane is unavailable because etcd has lost quorum.
     Architecture




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 298 / 922

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Answer: etcd is a distributed, consistent key-value store that stores Kubernetes cluster
     state.
     Commands
     ETCDCTL_API=3 etcdctl endpoint health
     ETCDCTL_API=3 etcdctl endpoint status --write-out=table
     ETCDCTL_API=3 etcdctl member list


     Backup example
     ETCDCTL_API=3 etcdctl snapshot save snapshot.db
     ETCDCTL_API=3 etcdctl snapshot status snapshot.db


     Senior-level answer: etcd availability directly affects the ability to read and update cluster
     state. I would deploy an odd number of members across failure domains, monitor quorum
     and latency, encrypt backups, and regularly test restores.
     80. What happens if etcd becomes unavailable?
     Scenario: Existing applications continue running, but you cannot create new Pods.
     Answer:
        Existing containers may continue running on worker nodes.
        API operations that require etcd access fail or become unavailable.
        Controllers cannot reliably reconcile state.
        Scheduling and new workload changes are affected.
        Recovery requires restoring etcd availability or recovering from a valid snapshot.
     Commands

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 299 / 922

12/15/26, 6:48 PM                                                Interview Preparation Plan




     kubectl get nodes
     kubectl get pods -A


     ETCDCTL_API=3 etcdctl endpoint health
     ETCDCTL_API=3 etcdctl endpoint status --write-out=table


     Senior-level explanation: A Kubernetes cluster can have a functioning data plane while its
     control plane is degraded. I would protect etcd quorum and validate backup restoration
     before an incident.
     81. What is the difference between kube-apiserver and kube-controller-
     manager?
     Scenario: Pods are created, but replica counts are not being maintained.
     Architecture




     Answer:
        API server exposes the Kubernetes API and handles requests.
        Controller manager runs control loops that reconcile desired and actual state.
     Commands


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 300 / 922

12/15/26, 6:48 PM                                                Interview Preparation Plan




     kubectl get deployments
     kubectl get replicasets
     kubectl get pods
     kubectl describe deployment <DEPLOYMENT>


     Senior-level answer: The API server is the central interface and enforcement point.
     Controllers continuously observe API state and create or update resources to meet declared
     requirements.
     82. What does the Kubernetes scheduler do?
     Scenario: A Pod remains Pending because no node is selected.
     kubectl get pods -o wide
     kubectl describe pod <POD>
     kubectl get nodes --show-labels
     kubectl describe node <NODE>


     Architecture




     Answer: The scheduler filters unsuitable nodes, scores eligible nodes and binds the Pod to a
     selected node.


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 301 / 922

12/15/26, 6:48 PM                                                Interview Preparation Plan



     Senior-level explanation: The scheduler does not start containers. It selects the node; the
     node's kubelet and container runtime perform execution.
     83. A Pod remains Pending. How do you troubleshoot?
     Scenario: A production deployment has no available replicas.
     kubectl get pods -o wide
     kubectl describe pod <POD>
     kubectl get events --sort-by=.lastTimestamp
     kubectl describe nodes
     kubectl get resourcequota -A


     Possible reasons:
         Insufficient CPU or memory.
         Node selectors do not match.
         Untolerated taints.
         PVC not bound.
         ResourceQuota exceeded.
         Affinity rules cannot be satisfied.
     Senior-level answer: I would start with Pod events because scheduler messages often
     identify the exact constraint. I would then check whether the requested resources and
     scheduling policies are realistic.
     84. What are Kubernetes controllers? Explain reconciliation with a real example.
     Scenario: Someone manually deletes a Pod managed by a Deployment. Why does another
     Pod appear?
     Architecture




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 302 / 922

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Commands
     kubectl get deployment
     kubectl get replicasets
     kubectl get pods


     kubectl delete pod <POD>
     kubectl get pods -w


     Answer: A controller continuously compares desired state with observed state and makes
     corrective changes.
     Senior-level explanation: Kubernetes is based on reconciliation, not imperative command
     execution. The control loop is eventually consistent and may take time to converge.
     85. Explain Deployment, ReplicaSet and Pod relationships.
     Scenario: You deploy a new application version with three replicas.




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 303 / 922

12/15/26, 6:48 PM                                                Interview Preparation Plan



     Commands
     kubectl get deployment
     kubectl get rs
     kubectl get pods --show-labels
     kubectl rollout history deployment/<NAME>


     Answer:
          Deployment manages rollout strategy.
          ReplicaSet maintains the desired Pod count.
          Pod is the smallest deployable Kubernetes unit.
     Senior-level explanation: Deployments create new ReplicaSets during rolling updates and
     retain old ReplicaSets for rollback according to revision history settings.
     86. What is kubelet, and what happens if kubelet stops working?
     Scenario: A node shows NotReady, but existing application processes still appear to be
     running.
     Architecture




     Commands


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 304 / 922

12/15/26, 6:48 PM                                                Interview Preparation Plan




     systemctl status kubelet
     journalctl -u kubelet -n 100
     crictl ps
     crictl pods


     Answer: Kubelet manages Pod lifecycle on a node, communicates with the API server and
     coordinates with the container runtime.
     Senior-level answer: A kubelet outage can prevent new Pod management and status
     updates. Existing containers may continue running. I would investigate kubelet logs, runtime
     health, node resources and API connectivity.
     87. What is kube-proxy, and how does it work?
     Scenario: A Kubernetes Service has healthy Pods, but traffic is not reaching them.
     Architecture




     Answer: kube-proxy implements Kubernetes Service networking rules on nodes in common
     deployments.
     It watches Services and EndpointSlices and programs the data plane, commonly using:
          iptables mode.
          IPVS mode.
          nftables mode in supported versions.
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 305 / 922

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Some CNIs, such as eBPF-based implementations, can replace kube-proxy.
     Commands
     kubectl get svc -A
     kubectl get endpointslices -A
     kubectl get pods -n kube-system
     iptables-save | grep <SERVICE_IP>
     ipvsadm -Ln


     Senior-level explanation: kube-proxy is not normally a user-space proxy that forwards every
     request. It configures kernel networking rules so traffic to a Service VIP is directed to
     backend endpoints.
     88. What is the difference between iptables and IPVS mode in kube-proxy?
     Scenario: A cluster has thousands of Services and endpoint rules.
     Answer:
        iptables uses Linux packet filtering and NAT rules.
        IPVS uses kernel virtual server functionality and supports multiple load-balancing
        algorithms.
        Performance characteristics depend on cluster size, kernel and implementation.
        Newer implementations may also use nftables or eBPF alternatives.
     Commands
     kubectl get configmap kube-proxy -n kube-system -o yaml


     iptables-save | grep KUBE-SVC


     ipvsadm -Ln


     Senior-level answer: I would benchmark the actual cluster rather than assume one mode is
     universally superior. The chosen dataplane must be supported and understood by the
     platform team.
     89. What is a CNI plugin? What happens when a Pod is created?
     Scenario: Pods are running, but they cannot communicate across nodes.

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 306 / 922

12/15/26, 6:48 PM                                                Interview Preparation Plan



     Architecture




     Answer: CNI is the Container Network Interface specification used by container runtimes to
     configure network connectivity.
     Examples: AWS VPC CNI, Calico, Cilium and Flannel.
     Commands
     kubectl get pods -n kube-system -o wide
     kubectl get nodes -o wide
     ls /etc/cni/net.d/
     ip route
     ip addr


     Senior-level answer: CNI handles Pod network setup. Depending on the plugin, it may
     allocate IPs, configure interfaces, routing, policy and overlay networking.
     90. What happens when you create a Kubernetes Service?
     Scenario: You expose an application using a ClusterIP Service.
     apiVersion: v1
     kind: Service
     metadata:



https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 307 / 922

12/15/26, 6:48 PM                                                Interview Preparation Plan



         name: nginx
     spec:
         selector:
             app: nginx
         ports:
             - port: 80
                    targetPort: 8080
         type: ClusterIP


     Architecture




     Commands
     kubectl apply -f service.yaml
     kubectl get svc nginx
     kubectl get endpointslices
     kubectl describe svc nginx


     Answer: The API server stores the Service. EndpointSlice controllers identify matching ready
     endpoints. The service dataplane routes traffic to those endpoints.
     Senior-level explanation: A Service provides a stable virtual address for changing Pod IPs. A
     Service selector must match the intended Pod labels.


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 308 / 922

12/15/26, 6:48 PM                                                  Interview Preparation Plan



     91. What is the difference between ClusterIP, NodePort and LoadBalancer?
     Scenario: You need to expose an application to internal services and external customers.




     Type                             Purpose
     ClusterIP                        Internal cluster access
     NodePort                         Exposes service through node ports
     LoadBalancer                     Integrates with external load-balancing infrastructure
     Commands
     kubectl get svc -A
     kubectl describe svc <SERVICE>
     kubectl get endpointslices


     Senior-level answer: ClusterIP is the normal internal service abstraction. NodePort is useful
     in certain exposure models but is not generally the preferred public entry point when a cloud
     load balancer or Gateway is available.
     92. What is the difference between port , targetPort and nodePort ?
     Scenario: Service is reachable on the node, but traffic never reaches the application.

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 309 / 922

12/15/26, 6:48 PM                                                Interview Preparation Plan




     ports:
         - port: 80
             targetPort: 8080
             nodePort: 30080


     Explanation:
         port : Service port.
         targetPort : Backend Pod port.
         nodePort : Node-level port used by NodePort services.

     Commands
     kubectl get svc <SERVICE> -o yaml
     kubectl get endpointslices
     kubectl exec -it <POD> -- ss -tulnp


     Senior-level answer: The targetPort must match the application's actual listening port. A
     declared containerPort alone does not make an application listen on that port.
     93. A Kubernetes Service has no endpoints. How do you troubleshoot?
     Scenario: Service exists, but kubectl get endpoints returns none.
     kubectl describe svc <SERVICE>
     kubectl get pods --show-labels
     kubectl get endpointslices
     kubectl get pods -o wide


     Common causes:
         Selector mismatch.
         Pods not ready.
         Pods in wrong namespace.
         Incorrect labels.
         Readiness probes failing.
     Solution: Fix labels or readiness, then verify EndpointSlices contain the expected Pod IPs.
     Senior-level explanation: The Service does not directly create Pods. It selects eligible
     endpoints based on its selector and endpoint discovery mechanisms.
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 310 / 922

12/15/26, 6:48 PM                                                Interview Preparation Plan




     94. What is the difference between liveness, readiness and startup probes?
     Scenario: Your application takes 90 seconds to start and Kubernetes keeps restarting it.
     Manifest
     startupProbe:
         httpGet:
             path: /health/startup
             port: 8080
         periodSeconds: 5
         failureThreshold: 30


     livenessProbe:
         httpGet:
             path: /health/live
             port: 8080
         periodSeconds: 10


     readinessProbe:
         httpGet:
             path: /health/ready
             port: 8080
         periodSeconds: 5


     Answer:
           Startup: Has the application finished starting?
           Liveness: Is the process healthy enough to continue running?
           Readiness: Can the application receive traffic?
     Senior-level explanation: A failed readiness probe removes the Pod from Service endpoints;
     a failed liveness probe causes container restart. Poor probe design can create cascading
     outages.
     95. Your Pod keeps restarting with CrashLoopBackOff. How do you
     troubleshoot?
     Commands
     kubectl get pods
     kubectl describe pod <POD>
     kubectl logs <POD>


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 311 / 922

12/15/26, 6:48 PM                                                Interview Preparation Plan



     kubectl logs <POD> --previous
     kubectl get events --sort-by=.lastTimestamp


     Scenario: New application deployment repeatedly crashes.
     Investigation:
          Application exceptions.
          Wrong command or arguments.
          Missing configuration.
          Failed dependency initialization.
          OOMKilled.
          Incorrect permissions.
          Liveness probe failures.
     Senior-level answer: CrashLoopBackOff is a restart backoff state, not the root cause. I
     would inspect previous container logs and termination reasons before changing restart
     policies.
     96. What is the difference between OOMKilled and CrashLoopBackOff?
     Scenario: A Pod repeatedly restarts and its status shows OOMKilled.
     kubectl describe pod <POD>
     kubectl get pod <POD> -o jsonpath='{.status.containerStatuses[*].lastState}'
     kubectl top pod <POD>


     Answer:
         OOMKilled is a termination reason caused by memory pressure or memory-limit
         enforcement.
         CrashLoopBackOff indicates repeated restarts with increasing backoff.
     A Pod can be in CrashLoopBackOff because its container repeatedly gets OOMKilled.
     Senior-level answer: I would compare memory usage with container limits, investigate leaks
     and validate JVM or application heap configuration.
     97. What happens when a Kubernetes node becomes NotReady?
     Scenario: A worker node loses network connectivity to the control plane.
     Architecture
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 312 / 922

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Commands
     kubectl get nodes
     kubectl describe node <NODE>
     kubectl get pods -A -o wide
     kubectl get events -A --sort-by=.lastTimestamp


     On the node:
     systemctl status kubelet
     journalctl -u kubelet -n 100
     systemctl status containerd


     Senior-level answer: Existing processes may continue running on an unreachable node.
     Kubernetes cannot assume they have stopped immediately. Eviction timing and replacement
     must account for this uncertainty and possible duplicate activity, especially with stateful
     workloads.
     98. How do you safely drain a Kubernetes node for maintenance?
     Scenario: You need to upgrade a worker node without disrupting production applications.


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 313 / 922

12/15/26, 6:48 PM                                                Interview Preparation Plan




     kubectl cordon <NODE>


     kubectl drain <NODE> \
         --ignore-daemonsets \
         --timeout=10m


     # Perform maintenance


     kubectl uncordon <NODE>


     Architecture




     Senior-level explanation: PodDisruptionBudgets protect availability during voluntary
     disruptions, but they can block draining. Check replicas, stateful workloads, DaemonSets,
     local storage and disruption budgets before proceeding.
     99. What is a PodDisruptionBudget, and why is it important?
     Scenario: You operate a service with five replicas and must maintain at least four available
     during maintenance.
     apiVersion: policy/v1
     kind: PodDisruptionBudget
     metadata:
         name: payments-pdb


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 314 / 922

12/15/26, 6:48 PM                                                Interview Preparation Plan



     spec:
         minAvailable: 4
         selector:
             matchLabels:
                    app: payments


     Commands
     kubectl get pdb -A
     kubectl describe pdb payments-pdb


     Answer: A PDB limits voluntary disruptions to a workload.
     Senior-level explanation: PDBs do not prevent every kind of failure. They primarily govern
     voluntary disruptions through the eviction API. They cannot guarantee availability during an
     unexpected node or zone failure.
     100. How do you implement zero-downtime Kubernetes deployments?
     Scenario: A new version of a customer-facing application must be deployed without
     interrupting requests.
     Architecture




     Deployment configuration
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 315 / 922

12/15/26, 6:48 PM                                                Interview Preparation Plan




     apiVersion: apps/v1
     kind: Deployment
     metadata:
         name: payments
     spec:
         replicas: 4
         strategy:
             type: RollingUpdate
             rollingUpdate:
                    maxSurge: 1
                    maxUnavailable: 0
         selector:
             matchLabels:
                    app: payments
         template:
             metadata:
                    labels:
                     app: payments
             spec:
                    terminationGracePeriodSeconds: 60
                    containers:
                     - name: payments
                        image: payments:v2
                        ports:
                            - containerPort: 8080
                        readinessProbe:
                            httpGet:
                                path: /ready
                                port: 8080


     Commands
     kubectl apply -f deployment.yaml
     kubectl rollout status deployment/payments
     kubectl rollout history deployment/payments
     kubectl rollout undo deployment/payments


     Senior-level answer: Zero downtime requires more than maxUnavailable: 0 . The
     application must handle SIGTERM, stop receiving new traffic, finish in-flight requests,
     maintain backward-compatible database changes and provide enough spare capacity during
     rollout.

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 316 / 922

12/15/26, 6:48 PM                                                Interview Preparation Plan




     C. Kubernetes configuration and workload design
     101. What is the difference between a ConfigMap and a Secret?
     Scenario: Your application needs database configuration and credentials.
     Architecture




     Commands
     kubectl create configmap app-config \
         --from-literal=ENV=production


     kubectl create secret generic db-secret \
         --from-literal=username=appuser \
         --from-literal=password='example-password'


     kubectl get configmap
     kubectl get secret


     Answer: ConfigMaps store non-confidential configuration. Secrets are intended for
     confidential data, but are not automatically encrypted at rest in every Kubernetes
     deployment.

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 317 / 922

12/15/26, 6:48 PM                                                Interview Preparation Plan



     Senior-level answer: Use external secret management or encryption at rest, restrict RBAC,
     avoid secret values in source control and audit access.
     102. How are Kubernetes Secrets encrypted?
     Scenario: A security audit finds that anyone with access to etcd backups may be able to
     read stored Secrets.
     Architecture




     Important points:
        Kubernetes Secret data is Base64-encoded in the API representation; Base64 is not
        encryption.
        Encryption at rest can protect persisted Secret data.
        Envelope encryption can use a key encryption key backed by a KMS.
        RBAC determines which identities can read Secrets.
        Secret rotation and audit logging remain necessary.
     Example encryption configuration concept
     apiVersion: apiserver.config.k8s.io/v1
     kind: EncryptionConfiguration
     resources:
         - resources:
                    - secrets


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 318 / 922

12/15/26, 6:48 PM                                                Interview Preparation Plan



             providers:
                    - kms:
                        apiVersion: v2
                        name: my-kms-provider
                        endpoint: unix:///var/run/kmsplugin/socket.sock
                    - identity: {}


     Verification
     kubectl get secret db-secret -o yaml


     The API representation is not proof of encryption at rest. For self-managed clusters, inspect
     the API server encryption configuration and validate KMS health. Managed Kubernetes
     providers may configure this through their platform controls.
     Senior-level answer: I would combine KMS-backed envelope encryption, least-privilege
     RBAC, external secret synchronization, auditing and rotation. Encryption at rest does not
     prevent an authorized but compromised Pod from reading a mounted Secret.
     103. How do you mount a Kubernetes Secret as an environment variable and as
     a volume?
     Scenario: Your application requires database credentials.
     Environment variable
     env:
         - name: DB_PASSWORD
             valueFrom:
                    secretKeyRef:
                     name: db-secret
                     key: password


     Volume
     volumes:
         - name: credentials
             secret:
                    secretName: db-secret


     containers:


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 319 / 922

12/15/26, 6:48 PM                                                Interview Preparation Plan



         - name: app
             image: app:v1
             volumeMounts:
                    - name: credentials
                     mountPath: /etc/credentials
                     readOnly: true


     Commands
     kubectl describe pod <POD>
     kubectl exec <POD> -- ls /etc/credentials


     Senior-level answer: Secret volumes can update eventually when the underlying Secret
     changes, but environment variables do not update inside an existing process. The
     application may require a restart or reload mechanism.
     104. How do you prevent developers from reading production Secrets?
     Scenario: Developers need to deploy applications but must not access production
     credentials.
     Design




     Commands

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 320 / 922

12/15/26, 6:48 PM                                                Interview Preparation Plan




     kubectl auth can-i get secrets \
         --namespace production \
         --as=system:serviceaccount:production:developer


     kubectl get role,rolebinding -n production
     kubectl get clusterrole,clusterrolebinding


     Solution: Separate deployment permissions from Secret-reading permissions, use workload
     identities and tightly scoped service accounts.
     Senior-level answer: A user who can create arbitrary Pods in a namespace may potentially
     create a Pod that mounts a Secret, even without direct Secret-read permissions. Restrict
     workload creation and enforce admission policies as well as RBAC.
     105. What are Linux capabilities in Kubernetes Pods?
     Scenario: A container requires network diagnostics, but your security team does not allow
     privileged containers.
     Answer: Linux capabilities split traditionally broad root privileges into smaller permission
     units.
     Example
     securityContext:
         runAsNonRoot: true
         runAsUser: 10001
         allowPrivilegeEscalation: false
         capabilities:
             drop:
                    - ALL
             add:
                    - NET_BIND_SERVICE


     Architecture




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 321 / 922

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Commands
     kubectl exec <POD> -- id
     kubectl exec <POD> -- capsh --print
     kubectl get pod <POD> -o yaml


     Senior-level answer: Do not run privileged containers merely to solve permission issues.
     Identify the exact kernel operation required and grant only the corresponding capability.
     106. Explain privileged containers and why they are risky.
     Scenario: A monitoring agent needs access to host-level information.
     securityContext:
         privileged: true


     Answer: A privileged container receives broad access to host kernel capabilities and
     devices, substantially weakening isolation.
     Safer alternatives:
         Drop all capabilities and add specific ones.
         Use a narrowly scoped hostPath if justified.
         Use a dedicated DaemonSet.
         Apply node restrictions and Pod Security Admission.
         Isolate sensitive workloads onto separate nodes.
     Senior-level answer: Privileged access should be an explicit security exception with a
     documented requirement, limited scope and monitoring.


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 322 / 922

12/15/26, 6:48 PM                                                Interview Preparation Plan



     107. What is a ServiceAccount? How does a Pod authenticate to the Kubernetes
     API?
     Scenario: A Pod needs to read ConfigMaps from its namespace.
     Architecture




     Manifest
     apiVersion: v1
     kind: ServiceAccount
     metadata:
         name: app-reader
         namespace: production


     Commands
     kubectl get serviceaccounts -n production
     kubectl describe serviceaccount app-reader -n production
     kubectl auth can-i get configmaps \
         --as=system:serviceaccount:production:app-reader


     Senior-level answer: Use dedicated ServiceAccounts per workload, short-lived projected
     tokens and least-privilege RBAC. Disable automatic token mounting where the Pod does not
     need Kubernetes API access.
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 323 / 922

12/15/26, 6:48 PM                                                Interview Preparation Plan




     108. How do you troubleshoot ImagePullBackOff?
     Scenario: A new deployment fails because Kubernetes cannot pull an image from a private
     registry.
     kubectl describe pod <POD>
     kubectl get events --sort-by=.lastTimestamp
     kubectl get secret -n production


     Common causes:
          Incorrect image tag.
          Registry authentication failure.
          Image absent.
          Network or DNS issue.
          Architecture mismatch.
          Rate limiting.
     Solution: Verify image reference, registry access and imagePullSecrets ; then validate
     that the image is available for the node architecture.
     109. How do you troubleshoot CreateContainerConfigError ?
     Scenario: Pod is scheduled, but the container is never created.
     kubectl describe pod <POD>
     kubectl get configmap -n production
     kubectl get secret -n production
     kubectl get events --sort-by=.lastTimestamp


     Possible causes:
          Missing Secret.
          Missing ConfigMap.
          Incorrect environment variable reference.
          Invalid volume mount reference.
          Invalid container configuration.
     Senior-level answer: This error often occurs before application startup. I would inspect Pod
     events and referenced resources rather than troubleshooting application logs that do not yet
     exist.
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 324 / 922

12/15/26, 6:48 PM                                                Interview Preparation Plan




     110. How would you design a production Kubernetes platform for multiple teams?
     Scenario: Your company operates 50 microservices across development, staging and
     production.
     Architecture




     Production design:
      1. Separate environments and trust boundaries.
      2. Use namespace isolation for teams.
      3. Use RBAC and workload identities.
      4. Enforce Pod security and admission policies.
      5. Use NetworkPolicies and controlled egress.
      6. Use GitOps for deployment consistency.
      7. Apply resource quotas and limits.
      8. Use HPA and cluster autoscaling.
      9. Use Prometheus, Grafana and OpenTelemetry.
     10. Define backup, restore and disaster recovery.
     11. Maintain upgrade and patching processes.
     12. Use canary or progressive delivery.
     Senior/Principal-level explanation:


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 325 / 922

12/15/26, 6:48 PM                                                Interview Preparation Plan



     I would design the platform around standardization and self-service, with guardrails built into
     the deployment process. Teams should be able to deploy independently without receiving
     unrestricted cluster-admin permissions.
     I would also define platform SLOs, cluster capacity models, security policies, upgrade
     strategies, incident ownership and cost allocation. At this scale, the biggest challenge is not
     merely keeping Pods running; it is ensuring safe, consistent and economical operation across
     many teams.

       Batch 2 complete — Questions 56–110
     Progress: 110 practical questions completed across the first two batches. The next batch
     continues with Kubernetes scheduling, advanced networking, Services, Ingress, Gateway
     API, CNI, service mesh and production network debugging.
     You said:
                                                                                              Batch 3

     ChatGPT said:
     Batch 3 of 10 — Advanced Kubernetes, Scheduling, Networking, Ingress
     and Service Mesh
       Questions 111–165
     This batch focuses on real production scenarios: Pods stuck Pending, node affinity, taints
     and tolerations, autoscaling, kube-proxy, CNI, CoreDNS, NetworkPolicy, Ingress, Gateway
     API, Istio, Envoy, TLS and Kubernetes network debugging.
     A. Kubernetes scheduling and workload management
     111. A Pod is Pending even though your cluster has sufficient CPU and memory.
     How do you troubleshoot?
     Scenario: A new production deployment cannot schedule, but kubectl top nodes shows
     plenty of available resources.
     Architecture

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 326 / 922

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

## PDF page 327 / 922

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

## PDF page 328 / 922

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

## PDF page 329 / 922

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

## PDF page 330 / 922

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

## PDF page 331 / 922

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

## PDF page 332 / 922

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

## PDF page 333 / 922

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

## PDF page 334 / 922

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

## PDF page 335 / 922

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

## PDF page 336 / 922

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

## PDF page 337 / 922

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

## PDF page 338 / 922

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

## PDF page 339 / 922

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

## PDF page 340 / 922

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

## PDF page 341 / 922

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

## PDF page 342 / 922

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

## PDF page 343 / 922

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

## PDF page 344 / 922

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

## PDF page 345 / 922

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

## PDF page 346 / 922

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

## PDF page 347 / 922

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

## PDF page 348 / 922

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

## PDF page 349 / 922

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

## PDF page 350 / 922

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

## PDF page 351 / 922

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

## PDF page 352 / 922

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

## PDF page 353 / 922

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

## PDF page 354 / 922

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

## PDF page 355 / 922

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

## PDF page 356 / 922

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

## PDF page 357 / 922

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

## PDF page 358 / 922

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

## PDF page 359 / 922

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

## PDF page 360 / 922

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

## PDF page 361 / 922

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

## PDF page 362 / 922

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

## PDF page 363 / 922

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

## PDF page 364 / 922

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

## PDF page 365 / 922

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

## PDF page 366 / 922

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

## PDF page 367 / 922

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

## PDF page 368 / 922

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

## PDF page 369 / 922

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

## PDF page 370 / 922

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

## PDF page 371 / 922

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

## PDF page 372 / 922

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

## PDF page 373 / 922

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

## PDF page 374 / 922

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

## PDF page 375 / 922

12/15/26, 6:48 PM                                                Interview Preparation Plan




     You said:
                                                                                              Batch4

     ChatGPT said:
     Batch 4 of 10 — Kubernetes Security, RBAC, OPA, Secrets, Encryption
     and Supply-Chain Security
       Questions 166–220
     This batch focuses on practical security scenarios expected in Senior, Lead, Staff and
     Principal DevOps/SRE interviews. Each answer includes architecture, implementation
     examples, commands, troubleshooting and design trade-offs.
     A. Kubernetes RBAC and identity management
     166. Explain Kubernetes RBAC architecture. How does a user get permission to
     access a Pod?
     Scenario: A developer needs permission to view Pods in the production namespace but
     must not delete or modify them.
     Architecture




     Implementation
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 376 / 922

12/15/26, 6:48 PM                                                Interview Preparation Plan




     apiVersion: rbac.authorization.k8s.io/v1
     kind: Role
     metadata:
         name: pod-reader
         namespace: production
     rules:
         - apiGroups: [""]
             resources: ["pods"]
             verbs: ["get", "list", "watch"]
     ---
     apiVersion: rbac.authorization.k8s.io/v1
     kind: RoleBinding
     metadata:
         name: pod-reader-binding
         namespace: production
     subjects:
         - kind: User
             name: [REDACTED EMAIL]
             apiGroup: rbac.authorization.k8s.io
     roleRef:
         kind: Role
         name: pod-reader
         apiGroup: rbac.authorization.k8s.io


     Commands
     kubectl apply -f pod-reader.yaml


     kubectl auth can-i list pods \
         --namespace production \
         --as [REDACTED EMAIL]


     kubectl auth can-i delete pods \
         --namespace production \
         --as [REDACTED EMAIL]


     kubectl get role,rolebinding -n production


     Expected result:
         list pods : yes
         delete pods : no



https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 377 / 922

12/15/26, 6:48 PM                                                     Interview Preparation Plan



     Senior-level answer: Authentication establishes who the user is; authorization determines
     what that identity can do. RBAC is evaluated for each API request. I would grant namespace-
     scoped permissions by default and reserve cluster-wide privileges for platform
     administration.
     167. What is the difference between Role, ClusterRole, RoleBinding and
     ClusterRoleBinding?
     Scenario: A developer should access resources in one namespace, while the monitoring
     team needs to discover nodes across the cluster.
     Object                                       Scope / purpose
     Role                                         Permissions within a namespace
     ClusterRole                                  Cluster-wide or reusable permission definition
     RoleBinding                                  Grants permissions within a namespace
     ClusterRoleBinding                           Grants ClusterRole permissions cluster-wide
     Architecture




     Commands
     kubectl get roles -A
     kubectl get rolebindings -A


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 378 / 922

12/15/26, 6:48 PM                                                Interview Preparation Plan



     kubectl get clusterroles
     kubectl get clusterrolebindings
     kubectl describe clusterrole view


     Important interview trap: A ClusterRole can be referenced by a RoleBinding. In that case, its
     permissions are granted only within the RoleBinding's namespace for namespaced
     resources.
     Senior-level answer: I use ClusterRoles for reusable permission definitions, but bind them
     with RoleBindings whenever the required scope is namespace-specific.
     168. How do you troubleshoot Forbidden: User cannot list pods ?
     Scenario: A CI/CD deployment pipeline gets a 403 Forbidden response from Kubernetes.
     Commands
     kubectl auth can-i list pods \
         -n production \
         --as=system:serviceaccount:production:deployer


     kubectl get rolebindings -n production
     kubectl get clusterrolebindings
     kubectl describe rolebinding deployer-binding -n production


     Troubleshooting flow




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 379 / 922

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Common causes:
         Wrong ServiceAccount.
         RoleBinding references wrong Role.
         Incorrect namespace.
         Missing verb such as list or watch .
         Wrong API group.
         CI/CD uses an unexpected Kubernetes context.
     Senior-level answer: I would inspect the actual identity and exact denied API operation first.
     I would not solve a namespace permission issue by granting cluster-admin .
     169. How do you design RBAC for 50 engineering teams?
     Scenario: Fifty teams share a Kubernetes platform. Each team must manage its own
     workloads but cannot access other teams' Secrets or deployments.
     Architecture




     Design:
         Namespace per team or application trust boundary.
         Group-based user access through the identity provider.
         Namespace-specific RoleBindings.
         Dedicated ServiceAccounts for workloads.
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 380 / 922

12/15/26, 6:48 PM                                                Interview Preparation Plan



        Separate deployment and Secret access permissions.
        Auditing for privileged operations.
        Controlled cluster-admin access.
     Commands
     kubectl get namespaces
     kubectl get rolebindings -A
     kubectl get clusterrolebindings
     kubectl auth can-i --list -n team-a


     Senior-level answer: I would manage access declaratively through GitOps or infrastructure
     as code, integrate with enterprise identity, and periodically review permissions. Namespace
     separation alone is not a complete security boundary; admission, networking and workload
     controls are also required.
     170. What is a Kubernetes ServiceAccount? How is it different from a human
     user?
     Scenario: A payment Pod needs to access the Kubernetes API, but developers should not
     share its credentials.
     Answer:
         A human user is generally authenticated through an external identity mechanism.
         A ServiceAccount is a Kubernetes identity intended for workloads.
         ServiceAccount tokens can be projected into Pods and used for API authentication.
     Architecture




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 381 / 922

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Implementation
     apiVersion: v1
     kind: ServiceAccount
     metadata:
         name: payments-api
         namespace: production
     automountServiceAccountToken: false


     Use automountServiceAccountToken: false if the workload does not need Kubernetes
     API access.
     Commands
     kubectl get serviceaccounts -n production
     kubectl describe serviceaccount payments-api -n production
     kubectl get pod <POD> -o yaml


     Senior-level answer: Every workload should have an appropriate identity. I would avoid
     sharing the default ServiceAccount and use short-lived projected tokens rather than
     distributing long-lived credentials.
     171. How does a Pod authenticate to the Kubernetes API using a ServiceAccount
     token?
     Scenario: An application running inside Kubernetes needs to read a ConfigMap.
     Architecture




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 382 / 922

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Commands
     kubectl exec <POD> -- \
         ls /var/run/secrets/kubernetes.io/serviceaccount/


     kubectl auth can-i get configmaps \
         --as=system:serviceaccount:production:payments-api \
         -n production


     Answer: The application presents its token over HTTPS. The API server validates the
     identity, then applies authorization rules.
     Senior-level answer: Authentication does not imply authorization. A valid ServiceAccount
     token does not grant access unless the identity has the required RBAC permissions.
     172. What is the difference between authentication, authorization and
     admission control?
     Scenario: A developer has permission to create Pods, but a policy rejects a privileged Pod.
     Architecture




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 383 / 922

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Answer:
          Authentication: Who are you?
          Authorization: Are you allowed to perform this action?
          Admission: Is this object allowed, and should it be mutated before persistence?
     Examples:
          Authentication: OIDC or ServiceAccount token.
          Authorization: RBAC.
          Admission: Pod Security Admission, ValidatingAdmissionPolicy, OPA Gatekeeper or
          Kyverno.
     Senior-level answer: RBAC determines whether an identity can create a Pod. Admission
     policies can additionally restrict what kind of Pod that identity may create.
     173. A developer has permission to create Pods but must not create privileged
     containers. How do you enforce it?
     Scenario: You allow developer self-service but prohibit host access, privileged containers
     and privilege escalation.
     Solution: Use Pod Security Admission or an admission policy engine.
     Namespace configuration
     kubectl label namespace production \
         pod-security.kubernetes.io/enforce=restricted \
         pod-security.kubernetes.io/audit=restricted \
         pod-security.kubernetes.io/warn=restricted


     Test
     apiVersion: v1
     kind: Pod
     metadata:
         name: privileged-test
         namespace: production
     spec:


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 384 / 922

12/15/26, 6:48 PM                                                Interview Preparation Plan



         containers:
             - name: test
                    image: nginx
                    securityContext:
                     privileged: true



     kubectl apply -f privileged-test.yaml


     Expected: Admission rejects the Pod under the Restricted Pod Security Standard.
     Senior-level answer: I would implement preventive controls at admission rather than relying
     only on developers to follow security documentation.
     174. What is the principle of least privilege in Kubernetes?
     Scenario: A microservice only needs to read one ConfigMap but has cluster-admin
     permission.
     Bad design
     rules:
         - apiGroups: ["*"]
             resources: ["*"]
             verbs: ["*"]


     Better design
     rules:
         - apiGroups: [""]
             resources: ["configmaps"]
             resourceNames: ["app-config"]
             verbs: ["get"]

     Commands
     kubectl auth can-i --list \
         --as=system:serviceaccount:production:app \
         -n production




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 385 / 922

12/15/26, 6:48 PM                                                Interview Preparation Plan



     Senior-level answer: Scope access by identity, namespace, API group, resource, verb and,
     where supported, resource name. Reassess permissions when application responsibilities
     change.
     175. How do you audit Kubernetes RBAC permissions across the cluster?
     Scenario: Security wants to identify all users and ServiceAccounts with excessive privileges.
     Commands
     kubectl get clusterrolebindings -o wide
     kubectl get rolebindings -A
     kubectl get clusterroles
     kubectl get serviceaccounts -A


     kubectl get clusterrolebindings -o yaml


     Find bindings to cluster-admin :
     kubectl get clusterrolebindings -o json |
     jq -r '
     .items[]
     | select(.roleRef.name == "cluster-admin")
     | [.metadata.name, (.subjects // [] | tostring)]
     | @tsv
     '


     Design:
         Inventory all privileged identities.
         Identify unused permissions.
         Separate human and workload identities.
         Review wildcard permissions.
         Audit access logs.
         Establish periodic access reviews.
     Senior-level answer: I would automate RBAC inventory and policy checks in CI, then
     compare declared access with actual audit-log usage before removing permissions.



https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 386 / 922

12/15/26, 6:48 PM                                                Interview Preparation Plan



     B. OPA, Gatekeeper and admission policies
     176. What is OPA, and why would you use it in Kubernetes?
     Scenario: Your organization wants to prevent containers from running as root across 100
     clusters.
     Architecture




     Answer: Open Policy Agent (OPA) is a general-purpose policy engine. It evaluates structured
     input against policies written in Rego.
     Example policy concept:
     package kubernetes.security


     deny contains msg if {
         input.review.object.spec.containers[_].securityContext.privileged == true
         msg := "Privileged containers are not allowed"
     }


     Senior-level answer: OPA separates policy decisions from application logic. In Kubernetes,
     Gatekeeper integrates policy evaluation into admission. I would use it for guardrails such as
     image registries, labels, security context and resource requirements.

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 387 / 922

12/15/26, 6:48 PM                                                     Interview Preparation Plan



     177. What is the difference between OPA and OPA Gatekeeper?
     Scenario: You want to enforce policies directly when Kubernetes resources are created.
     Answer:
     OPA                                                         OPA Gatekeeper
     General policy engine                                       Kubernetes policy framework built on OPA
     Evaluates input against Rego policies                       Integrates with Kubernetes admission
     Can be used in many systems                                 Provides ConstraintTemplates and Constraints
     Policy engine                                               Kubernetes policy management and enforcement
     Architecture




     Commands
     kubectl get pods -n gatekeeper-system
     kubectl get constrainttemplates
     kubectl get constraints


     Senior-level answer: OPA is the underlying policy engine; Gatekeeper provides Kubernetes-
     specific policy lifecycle, admission integration and audit capabilities.

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 388 / 922

12/15/26, 6:48 PM                                                Interview Preparation Plan



     178. How do you prevent images from untrusted registries using OPA
     Gatekeeper?
     Scenario: Developers should only deploy images from your approved private registry.
     Policy concept
     package k8sallowedregistry


     violation[{"msg": msg}] {
         container := input.review.object.spec.containers[_]
         not startswith(container.image, "registry.example.com/")
         msg := sprintf("Image %v is not from an approved registry", [container.imag
     }


     Architecture




     Senior-level answer: Apply the policy to all relevant container types, including init containers
     and ephemeral containers where appropriate. Also enforce image digest pinning and
     signature verification.
     179. How do you enforce mandatory labels on every Kubernetes Deployment?
     Scenario: Every production workload must have team , environment and cost-center
     labels.

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 389 / 922

12/15/26, 6:48 PM                                                Interview Preparation Plan



     Example Rego concept
     package deploymentlabels


     required := {"team", "environment", "cost-center"}


     violation[{"msg": msg}] {
         input.review.object.kind == "Deployment"
         labels := object.get(
             input.review.object.metadata,
             "labels",
             {}
         )
         missing := required - object.keys(labels)
         count(missing) > 0
         msg := sprintf("Missing required labels: %v", [missing])
     }


     Commands
     kubectl get deployments -A --show-labels
     kubectl get constraints
     kubectl describe constraint <CONSTRAINT>


     Senior-level answer: I would combine admission enforcement with audit reports to identify
     existing non-compliant workloads. For new workloads, rejection should give developers a
     clear remediation message.
     180. A policy blocks a legitimate deployment. How do you troubleshoot
     Gatekeeper?
     Scenario: A production deployment fails admission with a policy violation.
     Commands
     kubectl get constraints
     kubectl describe constraint <CONSTRAINT>
     kubectl get constrainttemplates


     kubectl logs -n gatekeeper-system \
         -l control-plane=controller-manager



https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 390 / 922

12/15/26, 6:48 PM                                                Interview Preparation Plan



     Troubleshooting:
       1. Identify the violated constraint.
       2. Inspect the ConstraintTemplate.
       3. Check the resource fields evaluated.
       4. Verify namespace exclusions and selectors.
       5. Reproduce the policy input.
       6. Correct the manifest or policy.
       7. Re-test before promoting the policy.
     Senior-level answer: I would not disable the entire admission webhook to bypass one
     blocked deployment. Use a controlled exception mechanism with ownership, expiry and
     audit history.
     181. What is the difference between validating and mutating admission
     webhooks?
     Scenario: Your platform must automatically add security labels and reject privileged
     containers.
     Architecture




     Answer:
        Mutating webhook changes an object, for example by injecting defaults.
        Validating webhook checks an object and allows or rejects it.
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 391 / 922

12/15/26, 6:48 PM                                                          Interview Preparation Plan




     Examples:
         Mutating: Inject sidecars or labels.
         Validating: Reject privileged containers or unapproved images.
     Senior-level answer: Mutating webhooks should be deterministic and safe to invoke
     according to the webhook's reinvocation behavior. Validating controls should make clear why
     an object was rejected.
     182. What happens if an admission webhook becomes unavailable?
     Scenario: Gatekeeper is down during a production deployment.
     Answer: Behavior depends on the webhook's failurePolicy .
         Fail : API requests requiring the webhook fail closed.
         Ignore : API requests continue if the webhook cannot be reached.

     Commands
     kubectl get validatingwebhookconfigurations
     kubectl get mutatingwebhookconfigurations
     kubectl describe validatingwebhookconfiguration <NAME>
     kubectl get pods -n gatekeeper-system


     Senior-level answer: Security-critical policies often favor fail-closed behavior, but webhook
     availability must be designed carefully. I would run multiple replicas, spread them across
     zones, configure appropriate timeouts and test failure behavior.
     183. What is the difference between OPA Gatekeeper and Kyverno?
     Scenario: Your platform team is selecting a Kubernetes policy engine.
     Feature                                                     Gatekeeper            Kyverno
     Policy language                                             Rego                  Kubernetes-style YAML policies
     Admission validation                                        Yes                   Yes
     Mutation                                                    Supported             Supported
     Generation                                                  Supported             Supported
     Kubernetes-native authoring                                 Less direct           More direct

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 392 / 922

12/15/26, 6:48 PM                                                Interview Preparation Plan



     Senior-level answer: Gatekeeper is attractive when teams already understand Rego or need
     OPA policy consistency across multiple systems. Kyverno can be easier for Kubernetes
     administrators who prefer declarative YAML policies. I would evaluate policy complexity,
     performance, ecosystem and operational ownership.
     184. How would you implement policy-as-code in a CI/CD pipeline?
     Scenario: Developers must detect insecure Kubernetes manifests before deployment.
     Architecture




     Example checks
     # Kubernetes schema validation
     kubeconform -strict manifests/


     # Policy checks
     conftest test manifests/ -p policy/


     # Kubernetes security scanning
     trivy config manifests/


     Senior-level answer: Policy-as-code should be enforced at multiple layers: developer
     feedback, CI validation and Kubernetes admission. CI improves developer experience, while
     admission protects against deployments that bypass CI.
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 393 / 922

12/15/26, 6:48 PM                                                Interview Preparation Plan




     C. Kubernetes Secrets and encryption
     185. Are Kubernetes Secrets encrypted by default?
     Scenario: An auditor asks whether Base64-encoded Secrets are safe in etcd.
     Answer: Kubernetes Secret values are Base64-encoded in the API representation. Base64 is
     encoding, not encryption. Encryption at rest must be configured or provided by the managed
     Kubernetes platform.
     Architecture




     Commands
     kubectl get secret db-secret -o yaml
     kubectl describe secret db-secret


     Senior-level answer: I would never treat Base64 as a security control. I would enable
     encryption at rest, restrict Secret API permissions, audit access and consider an external
     secrets manager.



https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 394 / 922

12/15/26, 6:48 PM                                                Interview Preparation Plan



     186. Explain Kubernetes envelope encryption using AWS KMS or GCP Cloud
     KMS.
     Scenario: You operate EKS or GKE and need to protect sensitive Kubernetes resources at
     rest.
     Architecture




     Answer: Envelope encryption uses a data encryption key (DEK) to encrypt the Secret data
     and a key encryption key (KEK) in KMS to protect the DEK.
     AWS checks
     aws kms describe-key --key-id <KMS_KEY_ID>
     aws kms get-key-rotation-status --key-id <KMS_KEY_ID>


     GCP checks
     gcloud kms keys describe <KEY> \
         --keyring=<KEYRING> \
         --location=<LOCATION>


     gcloud kms keys versions list \
         --key=<KEY> \




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 395 / 922

12/15/26, 6:48 PM                                                Interview Preparation Plan



         --keyring=<KEYRING> \
         --location=<LOCATION>


     Senior-level answer: I would plan KMS permissions, key rotation, audit logging, availability
     and recovery. Key rotation must not make existing encrypted data inaccessible.
     187. How do you configure Kubernetes encryption at rest for Secrets?
     Scenario: You operate a self-managed Kubernetes control plane and need encrypted Secret
     storage.
     Conceptual configuration
     apiVersion: apiserver.config.k8s.io/v1
     kind: EncryptionConfiguration
     resources:
         - resources:
                    - secrets
             providers:
                    - aescbc:
                        keys:
                            - name: key1
                                secret: <BASE64_ENCODED_32_BYTE_KEY>
                    - identity: {}


     Important: This is a configuration example for an API server encryption provider. The API
     server must be started with the corresponding encryption configuration file. Protect the key
     file and plan key rotation.
     Verification concept
     kubectl get secret test-secret -o yaml


     The output alone cannot prove storage encryption. Verify the actual stored etcd value using
     a controlled administrative procedure.
     Senior-level answer: I would enable encryption, verify existing data is re-encrypted where
     necessary, protect encryption keys separately from etcd backups, and test restoration.



https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 396 / 922

12/15/26, 6:48 PM                                                Interview Preparation Plan



     188. How do you rotate Kubernetes Secrets without downtime?
     Scenario: A database password must be changed without disrupting hundreds of application
     Pods.
     Architecture




     Commands
     kubectl create secret generic db-secret \
         --from-literal=username=appuser \
         --from-literal=password='<NEW_PASSWORD>' \
         -n production \
         --dry-run=client -o yaml | kubectl apply -f -


     kubectl rollout restart deployment/payments -n production
     kubectl rollout status deployment/payments -n production


     Senior-level answer: For zero downtime, the database must temporarily accept both old and
     new credentials or support a controlled credential overlap. Update consumers, verify new
     connections and only then revoke the old credential.
     189. What is HashiCorp Vault, and how do you integrate it with Kubernetes?
     Scenario: Your applications need dynamic database credentials rather than static passwords
     stored in Kubernetes.
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 397 / 922

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Architecture




     Answer: Vault is a secrets management system that can issue, store, rotate and revoke
     credentials. Kubernetes workloads can authenticate to Vault using their ServiceAccount
     identity.
     Commands
     vault status
     vault auth list
     vault policy list
     vault secrets list
     vault read auth/kubernetes/config


     Senior-level answer: I would prefer short-lived dynamic credentials where supported. The
     design must include Vault availability, token renewal, lease expiry, authorization boundaries
     and application behavior when credential renewal fails.
     190. What is External Secrets Operator (ESO)?
     Scenario: Your organization stores production credentials in AWS Secrets Manager but
     applications consume Kubernetes Secrets.
     Architecture

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 398 / 922

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Example
     apiVersion: external-secrets.io/v1
     kind: ExternalSecret
     metadata:
         name: payments-db
         namespace: production
     spec:
         refreshInterval: 1h
         secretStoreRef:
             name: aws-secrets
             kind: SecretStore
         target:
             name: payments-db
         data:
             - secretKey: password
                    remoteRef:
                     key: production/payments
                     property: password


     Commands
     kubectl get externalsecrets -A
     kubectl describe externalsecret payments-db -n production
     kubectl get secret payments-db -n production




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 399 / 922

12/15/26, 6:48 PM                                                Interview Preparation Plan



     Senior-level answer: ESO synchronizes external values into Kubernetes Secrets. It does not
     eliminate the need for RBAC, encryption at rest, rotation handling or protection against
     unauthorized Pod creation.
     191. What is the difference between Secrets Store CSI Driver and External
     Secrets Operator?
     Scenario: Your team wants to avoid storing credentials as native Kubernetes Secrets.
     Comparison
     Feature                       Secrets Store CSI Driver                      External Secrets Operator
     Primary purpose               Mount external secrets into Pods              Sync external secrets into
                                                                                 Kubernetes Secrets
     Delivery                      Files through CSI volume                      Kubernetes Secret resources
     Rotation                      Provider and configuration dependent          Refresh synchronization
     Environment                   Usually requires application/file handling or Can be consumed through
     variables                     sync feature                                  secretKeyRef

     External store                Supported provider plugins                    Supported secret-store providers
     Architecture




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 400 / 922

12/15/26, 6:48 PM                                                Interview Preparation Plan



     Senior-level answer: If the workload can read files and we want to avoid creating native
     Kubernetes Secret objects, CSI mounting may be appropriate. If existing applications expect
     Kubernetes Secret resources, ESO may be simpler.
     192. How do you prevent Secrets from being exposed in Git repositories?
     Scenario: A developer commits a production database password to GitHub.
     Solution:
         Never commit plaintext credentials.
         Use a secret manager.
         Scan repositories.
         Use pre-commit hooks.
         Rotate exposed credentials immediately.
         Audit access and use history.
         Use encrypted secret workflows only when necessary.
     Commands
     # Detect secrets in a repository
     gitleaks detect --source . --verbose


     # Scan current working tree
     trufflehog filesystem .


     Incident response:
     1. Revoke or rotate the exposed credential.
     2. Identify affected systems and access logs.
     3. Remove the secret from active files.
     4. Review repository history and clones.
     5. Notify security and application owners.
     6. Add prevention checks to CI.


     Senior-level answer: Removing a secret from the latest commit does not make it safe.
     Assume it has been compromised and rotate it first.




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 401 / 922

12/15/26, 6:48 PM                                                Interview Preparation Plan



     193. A Secret was updated, but the application still uses the old password.
     Why?
     Scenario: You updated a Kubernetes Secret, but the application continues failing
     authentication.
     Answer:
         Environment variables are populated when a container starts.
         They do not automatically change inside a running process.
         Secret volume updates are eventually propagated, but applications must reread the files.
         Some mount patterns or applications do not reload automatically.
     Commands
     kubectl get secret db-secret -n production
     kubectl describe pod <POD>
     kubectl rollout restart deployment/payments -n production


     Senior-level answer: I would verify whether the application consumes environment variables
     or mounted files, and whether it supports dynamic reload. Then I would perform a controlled
     rollout or reload.
     194. How do you restrict access to Kubernetes Secrets using RBAC?
     Scenario: An application team can deploy workloads but should not list every Secret in the
     namespace.
     Example Role
     apiVersion: rbac.authorization.k8s.io/v1
     kind: Role
     metadata:
         name: specific-secret-reader
         namespace: production
     rules:
         - apiGroups: [""]
             resources: ["secrets"]
             resourceNames: ["payments-db"]
             verbs: ["get"]


     Commands
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 402 / 922

12/15/26, 6:48 PM                                                Interview Preparation Plan




     kubectl auth can-i get secrets \
         --resource-name=payments-db \
         -n production \
         --as=system:serviceaccount:production:app


     kubectl auth can-i list secrets \
         -n production \
         --as=system:serviceaccount:production:app


     Senior-level answer: I would also restrict who can create Pods, Jobs and Deployments.
     Permission to create arbitrary workloads can become an indirect route to consuming
     Secrets.
     195. Explain secret zero. How do you bootstrap credentials securely?
     Scenario: An application needs credentials to authenticate to Vault, but how does it obtain
     the initial Vault credential?
     Architecture




     Answer: Secret zero is the initial credential or trust mechanism needed to retrieve other
     secrets.
     Approaches:
         Kubernetes ServiceAccount authentication.
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 403 / 922

12/15/26, 6:48 PM                                                    Interview Preparation Plan



          AWS IAM Roles for Service Accounts or EKS Pod Identity.
          GCP Workload Identity Federation for GKE.
          Short-lived workload identity tokens.
          Hardware-backed or platform-managed identity where appropriate.
     Senior-level answer: I would avoid bootstrapping applications with static Vault tokens stored
     in Kubernetes Secrets. Workload identity reduces long-lived credential distribution and
     simplifies rotation.
     D. Pod security, Linux capabilities and runtime protection
     196. What are Linux capabilities in Kubernetes? Explain NET_ADMIN , NET_RAW
     and NET_BIND_SERVICE .
     Scenario: A network monitoring container needs packet inspection, but your security team
     prohibits privileged containers.
     Answer: Linux capabilities divide traditional root privileges into smaller permissions.
     Capability                             Purpose
      NET_ADMIN                             Configure network interfaces, routes and firewall settings
      NET_RAW                               Use raw and packet sockets
      NET_BIND_SERVICE                      Bind to privileged ports below 1024
      SYS_ADMIN                             Broad collection of administrative operations; highly sensitive
      SYS_PTRACE                            Trace and inspect other processes
     Example
     apiVersion: v1
     kind: Pod
     metadata:
         name: network-agent
     spec:
         containers:
             - name: agent
                    image: example/network-agent:v1
                    securityContext:
                     allowPrivilegeEscalation: false
                     capabilities:



https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 404 / 922

12/15/26, 6:48 PM                                                Interview Preparation Plan



                        drop:
                            - ALL
                        add:
                            - NET_RAW


     Commands
     kubectl exec network-agent -- id
     kubectl exec network-agent -- capsh --print
     kubectl get pod network-agent -o yaml


     Senior-level answer: I would identify the exact kernel operation the application needs and
     grant only that capability. Adding SYS_ADMIN or enabling privileged mode to fix an isolated
     permission problem is poor security practice.
     197. What is the difference between runAsUser , runAsGroup , fsGroup and
      runAsNonRoot ?

     Scenario: Your container runs as root and security requires non-root execution, but the
     application needs to write to a mounted volume.
     Example
     apiVersion: v1
     kind: Pod
     metadata:
         name: secure-app
     spec:
         securityContext:
             runAsNonRoot: true
             runAsUser: 10001
             runAsGroup: 10001
             fsGroup: 20001
         containers:
             - name: app
                    image: example/app:v1
                    securityContext:
                     allowPrivilegeEscalation: false
                     readOnlyRootFilesystem: true
                     capabilities:
                        drop:
                            - ALL



https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 405 / 922

12/15/26, 6:48 PM                                                Interview Preparation Plan



                    volumeMounts:
                     - name: data
                        mountPath: /data
         volumes:
             - name: data
                    emptyDir: {}


     Explanation:
                   : Process user ID.
             runAsUser
        runAsGroup : Primary process group.
        fsGroup : Supplemental group used for supported volume ownership and access
        behavior.
        runAsNonRoot : Requires the container process to run as a non-root user.

     Commands
     kubectl exec secure-app -- id
     kubectl exec secure-app -- sh -c 'touch /data/test'
     kubectl describe pod secure-app


     Senior-level answer: I would validate volume permissions, image user configuration and CSI
     driver behavior. fsGroup does not guarantee that every volume type or driver will change
     ownership in the same way.
     198. What is allowPrivilegeEscalation: false , and why is it important?
     Scenario: A container runs as a non-root user, but the security scanner reports privilege
     escalation is possible.
     Example
     securityContext:
         runAsNonRoot: true
         runAsUser: 10001
         allowPrivilegeEscalation: false
         capabilities:
             drop:
                    - ALL




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 406 / 922

12/15/26, 6:48 PM                                                Interview Preparation Plan



     Answer: It prevents the process from gaining additional privileges through mechanisms such
     as setuid binaries, subject to Linux security semantics.
     Commands
     kubectl get pod <POD> -o yaml
     kubectl describe pod <POD>


     Senior-level answer: Non-root execution and disabling privilege escalation are
     complementary controls. I would also drop unnecessary capabilities, enforce seccomp and
     use read-only filesystems where possible.
     199. What is seccomp, and how do you use it to secure containers?
     Scenario: A container only needs a limited set of Linux system calls, and security wants to
     reduce kernel attack surface.
     Answer: Seccomp filters restrict which system calls a process can execute.
     Example
     apiVersion: v1
     kind: Pod
     metadata:
         name: seccomp-app
     spec:
         securityContext:
             seccompProfile:
                    type: RuntimeDefault
         containers:
             - name: app
                    image: nginx


     Commands
     kubectl get pod seccomp-app -o yaml
     kubectl describe pod seccomp-app


     Senior-level answer: I would start with the runtime's default seccomp profile, observe
     application behavior and only create custom profiles when justified. Overly restrictive profiles
     can break applications in difficult-to-diagnose ways.
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 407 / 922

12/15/26, 6:48 PM                                                Interview Preparation Plan




     200. What is AppArmor, and how is it different from seccomp?
     Scenario: Your application must not write to sensitive host paths or execute unexpected
     operations.
     Answer:
         Seccomp restricts system calls.
         AppArmor applies mandatory access controls to programs, including file and capability
         access.
         SELinux provides another mandatory access-control framework based on labels and
         policy.
     Architecture




     Commands
     aa-status
     cat /proc/<PID>/attr/current
     dmesg -T | grep -i apparmor


     Senior-level answer: These controls operate at different layers and can complement each
     other. I would use the mechanisms supported by the node operating system and container
     runtime rather than assume every cluster supports identical profiles.

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 408 / 922

12/15/26, 6:48 PM                                                 Interview Preparation Plan



     201. What is Pod Security Admission? Explain Privileged, Baseline and
     Restricted policies.
     Scenario: Your company wants to enforce different security requirements for development
     and production namespaces.
     Answer:
     Profile                            Meaning
     Privileged                         Unrestricted policy
     Baseline                           Prevents known privilege escalations
     Restricted                         Stronger hardening requirements
     Architecture




     Commands
     kubectl label namespace production \
         pod-security.kubernetes.io/enforce=restricted \
         --overwrite


     kubectl label namespace development \
         pod-security.kubernetes.io/enforce=baseline \
         --overwrite



https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 409 / 922

12/15/26, 6:48 PM                                                Interview Preparation Plan




     kubectl get namespaces --show-labels


     Senior-level answer: I would roll out audit and warning modes before enforcement, identify
     incompatible workloads, then enforce gradually with controlled exceptions.
     202. A security scanner reports that a container runs as root. How do you fix it
     without breaking the application?
     Scenario: A legacy application writes files to /var/log/app and fails after you set
      runAsNonRoot .

     Investigation
     docker inspect <IMAGE>
     kubectl logs <POD>
     kubectl describe pod <POD>
     kubectl exec <POD> -- id
     kubectl exec <POD> -- ls -ld /var/log/app


     Dockerfile
     FROM python:3.12-slim


     WORKDIR /app


     RUN groupadd -g 10001 appgroup && \
             useradd -u 10001 -g appgroup appuser && \
             mkdir -p /var/log/app && \
             chown -R appuser:appgroup /app /var/log/app


     COPY . .


     USER 10001:10001


     CMD ["python", "app.py"]


     Solution:
      1. Identify files requiring write access.
      2. Assign ownership during image build or through supported volume permissions.
      3. Run with a non-root UID.
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 410 / 922

12/15/26, 6:48 PM                                                Interview Preparation Plan



       4. Test startup, logs and file writes.
       5. Apply restricted capabilities.
     Senior-level answer: I would fix the application's filesystem assumptions rather than simply
     disabling the non-root security policy.
     203. How do you prevent a container from accessing the host filesystem?
     Scenario: A security audit finds a Pod mounting /var/run/docker.sock and host
     directories.
     Risky configuration
     volumes:
         - name: host
             hostPath:
                    path: /


     Investigation
     kubectl get pods -A -o yaml | grep -A10 hostPath
     kubectl get pods -A -o yaml | grep -n docker.sock
     kubectl describe pod <POD>


     Controls:
          Avoid unnecessary hostPath .
          Restrict privileged workloads.
          Use Pod Security Admission.
          Restrict host namespaces.
          Use admission policies.
          Isolate workloads requiring host access.
     Senior-level answer: Host filesystem access can undermine container isolation. Node-level
     agents may need carefully scoped host mounts, but ordinary application workloads should
     not receive them.
     204. What is a Kubernetes security context? Explain Pod-level and container-
     level security contexts.
     Scenario: You need different security settings for a whole Pod and one container.

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## PDF page 411 / 922

12/15/26, 6:48 PM                                                   Interview Preparation Plan



     Example
     apiVersion: v1
     kind: Pod
     metadata:
         name: security-context-demo
     spec:
         securityContext:
             runAsNonRoot: true
             runAsUser: 10001
             seccompProfile:
                    type: RuntimeDefault
         containers:
             - name: app
                    image: nginx
                    securityContext:
                     allowPrivilegeEscalation: false
                     readOnlyRootFilesystem: true
                     capabilities:
                        drop:
                            - ALL

