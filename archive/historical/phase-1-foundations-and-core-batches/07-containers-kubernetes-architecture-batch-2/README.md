# Containers and Kubernetes Architecture — Batch 2

**Source:** Interview Preparation Plan.pdf, pages 278-325. Original question numbering, answers, examples and ordering are retained. The supplied edition and its visual links are documented in the companion section below.

**Study companion:** Use the [Kubernetes request-to-ready guide](../../read.html?path=guides/04-kubernetes.md), then practice the [node selection and cloud hardware follow-ups](../../read.html?path=guides/13-node-selection-storage-cache.md).

## Visual companion

> These images come from the supplied 775-page PDF. Their physical page numbers are separate from the historical 922-page edition cited in the source note above. See the [complete visual index](../../read.html?path=resources/source-materials/visuals/README.md), the [editable supplemental flows](../../read.html?path=resources/diagrams/README.md), and the [node selection and GKE/EKS hardware guide](../../read.html?path=guides/13-node-selection-storage-cache.md).

### Kubernetes control plane — supplied PDF page 5

![Kubernetes control plane, extracted from supplied PDF physical page 5](../../resources/source-materials/visuals/kubernetes-control-plane-p05.jpg)

**Review:** Separate API persistence, scheduling, reconciliation, node management, and runtime responsibilities.

### Kubernetes Pod lifecycle — supplied PDF page 32

![Kubernetes Pod lifecycle, extracted from supplied PDF physical page 32](../../resources/source-materials/visuals/kubernetes-pod-lifecycle-p32.jpg)

**Review:** Follow manifest admission, scheduling, sandbox and container startup, readiness, and graceful termination.

### Kubernetes production architecture — supplied PDF page 81

![Kubernetes production architecture, extracted from supplied PDF physical page 81](../../resources/source-materials/visuals/kubernetes-production-architecture-p81.jpg)

**Review:** Identify cluster boundaries, ingress, workload placement, and how delivery tooling reaches environments.


## Original PDF page 278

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

## Original PDF page 279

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

## Original PDF page 280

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

## Original PDF page 281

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

## Original PDF page 282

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

## Original PDF page 283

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

## Original PDF page 284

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

## Original PDF page 285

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

## Original PDF page 286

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

## Original PDF page 287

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

## Original PDF page 288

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

## Original PDF page 289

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

## Original PDF page 290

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

## Original PDF page 291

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

## Original PDF page 292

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

## Original PDF page 293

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

## Original PDF page 294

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

## Original PDF page 295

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

## Original PDF page 296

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

## Original PDF page 297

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

## Original PDF page 298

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

## Original PDF page 299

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

## Original PDF page 300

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

## Original PDF page 301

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

## Original PDF page 302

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

## Original PDF page 303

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

## Original PDF page 304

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

## Original PDF page 305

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

## Original PDF page 306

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

## Original PDF page 307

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

## Original PDF page 308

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

## Original PDF page 309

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

## Original PDF page 310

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

## Original PDF page 311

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

## Original PDF page 312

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

## Original PDF page 313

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

## Original PDF page 314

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

## Original PDF page 315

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

## Original PDF page 316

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

## Original PDF page 317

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

## Original PDF page 318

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

## Original PDF page 319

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

## Original PDF page 320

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

## Original PDF page 321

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

## Original PDF page 322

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

## Original PDF page 323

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

## Original PDF page 324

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

## Original PDF page 325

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

