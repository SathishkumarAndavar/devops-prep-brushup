# Expanded 500-Question Bank

**Source:** Interview Preparation Plan.pdf, pages 105-160. Original question numbering, answers, examples and ordering are retained. The supplied edition and its visual links are documented in the companion section below.

**Study companion:** Use the [curriculum map](../../read.html?path=guides/README.md) to select a topic, then answer a small set aloud before reading further. For Q153–Q163, open the detailed [workload controllers, init containers, sidecars, probes, and OOMKilled guide](../../read.html?path=guides/04-kubernetes.md&anchor=workload-controllers-init-containers-sidecars-probes-and-oomkilled).

## Visual companion

> These images come from the supplied 775-page PDF. Their physical page numbers are separate from the historical 922-page edition cited in the source note above. See the [complete visual index](../../read.html?path=resources/source-materials/visuals/README.md) and the [editable supplemental flows](../../read.html?path=resources/diagrams/README.md).

No directly matched diagram is embedded for this topic in the supplied PDF. Use the visual index to browse adjacent topics; do not treat a general architecture picture as topic-specific evidence.

### Supplemental quick glance: turn the bank into retrieval practice

```mermaid
flowchart TD
    PICK[Pick one question without reading the answer] --> SPEAK[Answer aloud in 2–4 minutes]
    SPEAK --> CHECK[Compare facts, assumptions, and failure cases]
    CHECK --> GAP{A meaningful gap?}
    GAP -- Yes --> NOTE[Write one correction in your own words]
    GAP -- No --> NEXT[Move to a harder follow-up]
    NOTE --> RETEST[Retest after a delay]
    NEXT --> PICK
    RETEST --> PICK
```

For a timed mock and self-review rubric, see the [mock interview plan](../../read.html?path=guides/11-mock-interview.md).


## Original PDF page 105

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

## Original PDF page 106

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

## Original PDF page 107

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
     using modes such as 755.
     15. What is umask?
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

## Original PDF page 108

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

## Original PDF page 109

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

## Original PDF page 110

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

## Original PDF page 111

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

## Original PDF page 112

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
     as 10.0.0.0/8.
     65. What is a subnet mask?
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

## Original PDF page 113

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

## Original PDF page 114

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

## Original PDF page 115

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
     A high-performance RPC framework commonly using Protocol Buffers and HTTP/2.
     98. What is DNS?

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 116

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

## Original PDF page 117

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

## Original PDF page 118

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

## Original PDF page 119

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

## Original PDF page 120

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

## Original PDF page 121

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

## Original PDF page 122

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

## Original PDF page 123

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

## Original PDF page 124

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

## Original PDF page 125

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

## Original PDF page 126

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

## Original PDF page 127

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

## Original PDF page 128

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

## Original PDF page 129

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

## Original PDF page 130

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

## Original PDF page 131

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

## Original PDF page 132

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

## Original PDF page 133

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

## Original PDF page 134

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
     273. What is north-south versus east-west traffic?
     Reconstructed from the answer text retained in the supplied bank; the original wording was unavailable. North-south traffic enters or leaves an environment, while east-west traffic moves between internal workloads and services.
     274. What is the difference between a service-mesh data plane and control plane?
     Reconstructed practice question because the source prompt was unavailable. The data plane handles workload traffic and applies configured routing, identity, and telemetry policy. The control plane discovers services, distributes configuration and certificates, and reports state; it should not sit in the per-request data path.
     275. A service-mesh rollout adds latency and intermittent 503s. How would you troubleshoot it?
     Reconstructed practice question because the source prompt was unavailable. Compare sidecar and application metrics, inspect route/cluster health and mTLS policy, then trace retries, timeouts, connection pools, and endpoint health. Use a canary or rollback to isolate the change, and check whether retries amplify load.

## Original PDF page 135

12/15/26, 6:48 PM                                                Interview Preparation Plan



     North-south traffic enters or leaves the environment; east-west traffic flows between internal
     workloads and services.
     Part 12 – AWS Architecture and Networking
     Questions 276–[REDACTED PHONE]. What is AWS VPC?
     A logically isolated virtual network in AWS.
     277. What is a subnet?
     A range of IP addresses within a VPC associated with a specific Availability Zone.
     278. Public vs private subnet?
     A public subnet has an internet gateway route; a private subnet lacks direct internet gateway
     routing.
     279. What is an Internet Gateway?
     A VPC component providing internet connectivity to appropriately addressed and routed
     resources.
     280. What is a NAT Gateway?
     A managed service enabling private IPv4 resources to initiate outbound internet
     connections.
     281. Security Group vs NACL?
     Security Groups are stateful resource-level controls; NACLs are stateless subnet-level
     controls.
     282. What is VPC Peering?
     Private connectivity between two VPCs; it is not transitive.
     283. What is Transit Gateway?
     A central hub connecting multiple VPCs and on-premises networks.
     284. What is AWS PrivateLink?

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 136

12/15/26, 6:48 PM                                                Interview Preparation Plan



     Private access to supported services through VPC endpoints without requiring public
     internet connectivity.
     285. What is Direct Connect?
     A dedicated network connection between an organisation's network and AWS.
     286. What is Site-to-Site VPN?
     An encrypted tunnel connecting an on-premises network to an AWS VPC.
     287. What is Route 53?
     AWS's managed DNS and domain registration service with routing and health-check
     features.
     288. What is CloudFront?
     AWS's content delivery network that distributes content from edge locations.
     289. What is EKS?
     Amazon Elastic Kubernetes Service, AWS's managed Kubernetes service.
     290. What is ECS?
     Amazon Elastic Container Service, an AWS-native container orchestration service.
     291. EKS vs ECS?
     EKS is suited to Kubernetes ecosystem and portability needs; ECS often offers simpler AWS-
     native orchestration with less Kubernetes operational overhead.
     292. EC2 vs Fargate?
     EC2 gives control over underlying instances; Fargate provides managed serverless compute
     for supported container workloads.
     293. What is IAM?
     AWS Identity and Access Management controls access to AWS resources using identities
     and policies.
     294. What is an IAM role?

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 137

12/15/26, 6:48 PM                                                Interview Preparation Plan



     An identity with permissions that trusted users or workloads can assume to obtain temporary
     credentials.
     295. What is STS?
     AWS Security Token Service issues temporary security credentials.
     296. What is IRSA?
     IAM Roles for Service Accounts allows EKS workloads to assume IAM roles through OIDC
     federation.
     297. What is EKS Pod Identity?
     A mechanism for associating IAM roles with EKS Pods, providing AWS credentials without
     embedding long-lived keys.
     298. What is the AWS VPC CNI?
     The standard EKS CNI implementation that assigns VPC IP addresses to Pods and configures
     Pod networking.
     299. How do you troubleshoot EKS Pod IP exhaustion?
     Check subnet free addresses, VPC CNI logs, ENI/IP allocation, prefix delegation
     configuration and subnet sizing.
     300. How do you secure EKS?
     Use private API access where appropriate, least-privilege IAM, Pod identity, network policies,
     security groups, encryption, audit logging and workload hardening.

     Part 13 – GCP Architecture and Networking
     Questions 301–[REDACTED PHONE]. What is GCP VPC?
     A global virtual network with regional subnets that provides connectivity and network
     isolation.
     302. What is a Shared VPC?
     A central host project owns the VPC and shares its subnets with service projects.
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 138

12/15/26, 6:48 PM                                                Interview Preparation Plan




     303. What is a GCP subnet?
     A regional IP address range within a VPC network.
     304. AWS VPC vs GCP VPC?
     AWS VPCs are regional; GCP VPC networks are global, while their subnets are regional.
     305. What is Cloud NAT?
     A managed service allowing private resources to initiate outbound internet connections
     without assigning external IP addresses.
     306. What is Cloud Router?
     A managed service exchanging dynamic routes using BGP for supported hybrid connectivity
     configurations.
     307. What is Cloud VPN?
     A managed VPN service connecting networks over encrypted tunnels.
     308. What is Cloud Interconnect?
     A dedicated or partner-provided network connection between on-premises environments
     and Google Cloud.
     309. What is VPC Peering?
     Private connectivity between VPC networks. It is non-transitive.
     310. What is Private Service Connect?
     A private connectivity mechanism for accessing Google APIs and supported producer
     services.
     311. What is GKE?
     Google Kubernetes Engine, Google's managed Kubernetes service.
     312. GKE Autopilot vs Standard?
     Autopilot manages more infrastructure and workload scheduling constraints; Standard
     provides greater control over nodes and cluster configuration.

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 139

12/15/26, 6:48 PM                                                Interview Preparation Plan



     313. What is a private GKE cluster?
     A cluster architecture where nodes use internal IP addresses and API access can be
     restricted through supported private control-plane networking.
     314. What is Workload Identity Federation for GKE?
     A mechanism allowing Kubernetes workloads to access Google Cloud services through
     federated identities instead of long-lived service account keys.
     315. What is Cloud Armor?
     Google Cloud's network and application protection service providing DDoS defence and WAF
     capabilities.
     316. What is Cloud Load Balancing?
     A family of managed load balancing services for distributing traffic across applications and
     regions.
     317. What is Cloud DNS?
     Google Cloud's managed DNS service.
     318. What is Cloud Logging?
     A managed service for collecting, storing and analysing logs.
     319. What is Cloud Monitoring?
     A service for collecting metrics, creating dashboards and configuring alerts.
     320. What is Artifact Registry?
     Google Cloud's managed repository for container images and other software artifacts.
     321. How do you secure GCP service accounts?
     Use least privilege, Workload Identity, restricted key creation, IAM Conditions and audit
     logging.
     322. How do you connect GCP and AWS privately?
     Use redundant VPN or suitable dedicated/interconnect provider connectivity, BGP where
     appropriate, CIDR planning, route controls and firewall policies.

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 140

12/15/26, 6:48 PM                                                Interview Preparation Plan



     323. What is a GCP firewall rule?
     A network-level policy controlling ingress or egress traffic using priorities, targets, protocols
     and source/destination filters.
     324. What is hierarchical firewall policy?
     An organisation/folder-level firewall policy that applies centrally across relevant projects and
     networks.
     325. How would you design a multi-project GCP landing zone?
     Use organisation/folder hierarchy, separate projects, Shared VPC, centralised IAM, private
     GKE, centralised logging, policy enforcement, billing controls and environment isolation.
     Part 14 – Terraform and Infrastructure as Code
     Questions 326–[REDACTED PHONE]. What is Infrastructure as Code?
     Managing infrastructure through version-controlled, machine-readable configuration instead
     of manual provisioning.
     327. What is Terraform?
     A declarative Infrastructure as Code tool that provisions and manages resources through
     providers.
     328. What is a Terraform provider?
     A plugin that communicates with an external platform or API to manage resources.
     329. What is Terraform state?
     A mapping between Terraform configuration and actual managed resources.
     330. What is terraform init ?
     Initialises the working directory, downloads providers and modules, and configures the
     backend.
     331. What is terraform plan ?
     Calculates proposed infrastructure changes without applying them.
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 141

12/15/26, 6:48 PM                                                Interview Preparation Plan



     332. What is terraform apply ?
     Executes the approved Terraform changes.
     333. What is terraform destroy ?
     Destroys managed infrastructure according to the configuration and dependency graph.
     334. What is a remote backend?
     A backend that stores Terraform state remotely to support collaboration and centralised
     state management.
     335. Why is state locking important?
     It prevents concurrent Terraform operations from modifying the same state.
     336. What is Terraform drift?
     A difference between the declared configuration/state and the real infrastructure.
     337. What is terraform refresh ?
     Historically used to refresh state from remote objects; modern workflows generally use plan
     and refresh-only planning/applying.
     338. What is for_each ?
     Creates resource instances identified by keys from a map or elements from a set.
     339. What is count ?
     Creates a specified number of resource instances indexed numerically.
     340. What is a Terraform module?
     A reusable collection of Terraform configuration that groups related infrastructure resources.
     341. What is depends_on ?
     An explicit dependency declaration controlling resource operation ordering.
     342. What is a Terraform data source?
     Reads information about an existing external resource.

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 142

12/15/26, 6:48 PM                                                Interview Preparation Plan



     343. What are Terraform workspaces?
     Named state instances using the same configuration, often useful for certain environment
     separation needs but not a complete substitute for independent environment architecture.
     344. How do you manage Terraform secrets?
     Use external secret managers, restrict state access, encrypt backends, avoid logging secrets
     and understand that sensitive values may still be stored in state.
     345. What is prevent_destroy ?
     A lifecycle setting that rejects plans attempting to destroy a protected resource.
     346. What is create_before_destroy ?
     A lifecycle setting that creates a replacement before destroying the old resource where
     possible.
     347. What is ignore_changes ?
     A lifecycle setting that ignores changes to selected resource attributes during planning.
     348. What is Terraform import?
     Brings an existing infrastructure resource under Terraform management by associating it
     with a resource address.
     349. What is Terragrunt?
     A wrapper around Terraform/OpenTofu that helps manage reusable configurations,
     dependencies and multi-environment infrastructure.
     350. How would you design a Terraform CI/CD pipeline?
     Run formatting, validation, linting, security scanning and plan; require review and approval;
     apply the approved change using controlled identity and remote state locking.
     Part 15 – CI/CD, GitOps and Release Engineering
     Questions 351–[REDACTED PHONE]. What is CI?
     Continuous Integration automatically builds and tests code changes frequently.
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 143

12/15/26, 6:48 PM                                                Interview Preparation Plan



     352. What is CD?
     Continuous Delivery or Continuous Deployment automates the process of preparing or
     deploying software releases.
     353. What is the difference between Continuous Delivery and Continuous Deployment?
     Continuous Delivery keeps software ready for release, often with manual approval;
     Continuous Deployment automatically releases qualifying changes.
     354. What is Jenkins?
     An automation server used to build CI/CD pipelines and integrate with development and
     deployment tools.
     355. What is a Jenkinsfile?
     A version-controlled definition of a Jenkins pipeline.
     356. What is a Jenkins agent?
     A worker that executes pipeline steps.
     357. What is a Jenkins shared library?
     Reusable pipeline code shared across multiple Jenkins jobs.
     358. What is GitOps?
     An operational model where Git stores desired system state and automation reconciles
     actual infrastructure with it.
     359. What is ArgoCD?
     A declarative GitOps continuous delivery tool for Kubernetes.
     360. How does ArgoCD detect drift?
     It compares desired state from Git with live Kubernetes resources and reports differences.
     361. What is ArgoCD self-heal?
     An option that automatically reconciles certain live resource changes back to the desired Git
     state.
     362. What is FluxCD?
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 144

12/15/26, 6:48 PM                                                Interview Preparation Plan




     A GitOps toolkit that continuously reconciles Kubernetes clusters with declared configuration
     sources.
     363. What is Helm?
     A Kubernetes package manager using charts, templates and values.
     364. What is a Helm release?
     An installed instance of a Helm chart, with its associated release metadata and revision
     history.
     365. How do you manage Helm environments?
     Use reusable charts with separate environment values and controlled promotion of
     immutable artifacts.
     366. What is Kustomize?
     A Kubernetes configuration customisation tool that applies overlays and patches without
     using template substitution.
     367. What is a canary release?
     A release where a small portion of traffic is sent to a new version before wider rollout.
     368. What is a blue-green release?
     A deployment strategy maintaining separate old and new environments and switching traffic
     after validation.
     369. What is rollback?
     Returning a deployment or configuration to a previously known-good state.
     370. What is an artifact repository?
     A system storing versioned build outputs such as container images, packages and binaries.
     371. What is immutable artifact promotion?
     Deploying the same tested artifact through environments instead of rebuilding different
     artifacts for each environment.
     372. What is SBOM?
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 145

12/15/26, 6:48 PM                                                Interview Preparation Plan



     Software Bill of Materials: an inventory of software components and dependencies included
     in an artifact.
     373. What is SLSA?
     Supply-chain Levels for Software Artifacts, a framework for improving software build
     integrity and provenance.
     374. What is OIDC in CI/CD?
     OpenID Connect federation can provide short-lived cloud credentials to CI/CD workloads
     without storing long-lived access keys.
     375. How do you secure a CI/CD pipeline?
     Use least privilege, isolated runners, protected branches, signed artifacts, dependency
     scanning, secret scanning, OIDC credentials and deployment approvals.
     Part 16 – Observability and SRE
     Questions 376–[REDACTED PHONE]. What is observability?
     The ability to infer the internal state of a system from its external outputs, especially metrics,
     logs and traces.
     377. What are the three pillars of observability?
     Metrics, logs and distributed traces.
     378. What is OpenTelemetry?
     An open-source observability framework for generating, collecting, processing and exporting
     telemetry.
     379. What is an OpenTelemetry Collector?
     A vendor-neutral service that receives, processes and exports telemetry data.
     380. What are OTLP receivers and exporters?
     Receivers accept telemetry data; exporters send processed telemetry to supported
     destinations.

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 146

12/15/26, 6:48 PM                                                Interview Preparation Plan



     381. What is OTLP?
     OpenTelemetry Protocol for transporting telemetry over gRPC or HTTP.
     382. What is Prometheus?
     An open-source monitoring system that collects time-series metrics and supports PromQL
     queries.
     383. Pull vs push monitoring?
     Pull monitoring scrapes targets; push monitoring sends metrics to a receiving service or
     gateway.
     384. What is PromQL?
     Prometheus Query Language used to select and calculate time-series metrics.
     385. What is Alertmanager?
     A Prometheus component that groups, routes, deduplicates and manages alerts.
     386. What is Grafana?
     An observability platform for visualising metrics, logs and traces from connected data
     sources.
     387. What is OpenSearch?
     A distributed search and analytics engine commonly used for logs and observability
     workloads.
     388. What is Fluent Bit?
     A lightweight telemetry agent for collecting, processing and forwarding logs and other
     supported data.
     389. What is a distributed trace?
     A record of a request's execution across multiple services, represented by connected spans.
     390. What is trace context propagation?
     Passing trace and span context across service boundaries so distributed requests can be
     correlated.

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 147

12/15/26, 6:48 PM                                                Interview Preparation Plan



     391. What is cardinality in Prometheus?
     The number of distinct time series generated by metric label combinations.
     392. What are the four Golden Signals?
     Latency, traffic, errors and saturation.
     393. What is RED?
     Rate, Errors and Duration, a framework for monitoring request-driven services.
     394. What is USE?
     Utilisation, Saturation and Errors, a framework for monitoring resources.
     395. What is SLI?
     A Service Level Indicator is a measurement of service behaviour, such as successful request
     ratio.
     396. What is SLO?
     A Service Level Objective is the target value for an SLI over a defined period.
     397. What is SLA?
     A Service Level Agreement is a contractual or business commitment regarding service levels.
     398. What is an error budget?
     The permitted amount of unreliability implied by an SLO.
     399. What is MTTR?
     Mean Time to Recovery or Repair, depending on the organisation's definition, measures
     average time to restore service after failures.
     400. What is a blameless postmortem?
     An incident review focused on understanding systemic causes and preventing recurrence
     rather than assigning personal blame.



https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 148

12/15/26, 6:48 PM                                                Interview Preparation Plan



     Part 17 – Python, Shell and Automation
     Questions 401–[REDACTED PHONE]. Why is Python popular in DevOps?
     It has readable syntax and extensive libraries for cloud APIs, Kubernetes, automation,
     monitoring and infrastructure operations.
     402. What is the difference between a list and tuple?
     Lists are mutable; tuples are immutable.
     403. What is a dictionary?
     A key-value data structure providing efficient average-case lookup by key.
     404. What is a set?
     An unordered collection of unique elements, useful for membership tests and deduplication.
     405. What is a Python generator?
     An iterator-producing function using yield , allowing lazy evaluation and memory-efficient
     processing.
     406. What is exception handling?
     Using try , except , else and finally to handle errors and guarantee required cleanup.
     407. What is multithreading?
     Running multiple threads in a process, often useful for I/O-bound work.
     408. What is multiprocessing?
     Running separate processes, useful for CPU-bound parallel work.
     409. What is the GIL?
     The Global Interpreter Lock in conventional CPython builds restricts simultaneous execution
     of Python bytecode by multiple threads within one interpreter; free-threaded builds are also
     available in modern Python.
     410. What is asyncio?

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 149

12/15/26, 6:48 PM                                                Interview Preparation Plan



     Python's asynchronous programming framework, useful for concurrent I/O operations.
     411. How do you call a Linux command from Python?
     Use subprocess.run() with an argument list, timeout and captured output.
     412. Why avoid shell=True ?
     It can introduce shell injection vulnerabilities if untrusted data is interpolated into commands.
     413. How do you call Kubernetes APIs from Python?
     Use the official Kubernetes Python client and authenticate through kubeconfig or workload
     identity.
     414. How do you call AWS APIs from Python?
     Use boto3 with an IAM role or another approved credential provider.
     415. How do you handle API pagination?
     Use the API's pagination token or continuation mechanism until all result pages have been
     retrieved.
     416. How do you implement retries?
     Use bounded retries, exponential backoff, jitter and retry only transient errors.
     417. What is idempotent automation?
     An automation script is idempotent when repeating it produces the same desired final state
     without unintended duplicate effects.
     418. How do you monitor Kubernetes CPU using Python?
     Read Metrics API data using the Kubernetes client or query Prometheus, compare usage
     against configured thresholds and emit structured alerts.
     419. How do you monitor node CPU?
     Query node metrics through Prometheus or Metrics API, calculate CPU usage and compare it
     with capacity and thresholds.
     420. How do you automate unhealthy Pod detection?

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 150

12/15/26, 6:48 PM                                                Interview Preparation Plan



     Watch Pod status and Kubernetes events, inspect restart counts and readiness, correlate
     metrics, and trigger controlled runbooks.
     421. Write a command to monitor Pod CPU.
     watch -n 5 kubectl top pods -A


     422. How do you check node CPU using Prometheus?
     100 * (
         1 - avg by (instance) (
             rate(node_cpu_seconds_total{mode="idle"}[5m])
         )
     )


     423. How do you check Pod CPU consumption?
     sum by (namespace, pod) (
         rate(container_cpu_usage_seconds_total{
             container!="",
             image!=""
         }[5m])
     )


     424. What makes an automation production-ready?
     Structured logs, timeouts, retries, idempotency, validation, least privilege, monitoring, testing
     and auditability.
     425. How would you build a self-healing Kubernetes automation system?
     Prometheus detects an issue, Alertmanager triggers an automation service, the service
     validates the incident, checks approved runbooks, performs a restricted remediation and
     verifies recovery.
     Part 18 – Database and Distributed Storage
     Questions 426–[REDACTED PHONE]. What is database high availability?

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 151

12/15/26, 6:48 PM                                                Interview Preparation Plan



     Designing database infrastructure to maintain service through failures using replication,
     failover, redundancy and recovery mechanisms.
     427. Synchronous vs asynchronous replication?
     Synchronous replication waits for defined replica acknowledgement before commit
     completion; asynchronous replication does not, creating a possible replication lag and
     failover data-loss window.
     428. What is a primary-replica architecture?
     A primary accepts writes and replicas receive replicated changes, often serving reads.
     429. What is automatic database failover?
     Automatically promoting an eligible replica or alternate node when the primary becomes
     unavailable.
     430. What is RPO?
     Recovery Point Objective: the maximum acceptable amount of data loss measured in time.
     431. What is RTO?
     Recovery Time Objective: the maximum acceptable time to restore a service.
     432. What is MySQL binary logging?
     A record of database changes used for replication and point-in-time recovery.
     433. What is MySQL replication lag?
     The delay between a source database committing changes and replicas applying them.
     434. What is MySQL Group Replication?
     A group-based replication technology supporting coordinated database membership and
     single-primary or multi-primary configurations.
     435. What is Redis Sentinel?
     A system for monitoring Redis primary/replica deployments and managing automatic failover.
     436. What is Redis Cluster?

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 152

12/15/26, 6:48 PM                                                Interview Preparation Plan



     A distributed Redis architecture that shards keys across multiple primary nodes and
     supports replica-based failover.
     437. What is Redis persistence?
     Mechanisms such as RDB snapshots and AOF logs that preserve data across restarts.
     438. What is cache stampede?
     Many requests simultaneously attempt to rebuild the same expired cache entry, overloading
     the backing service.
     439. How do you prevent cache stampede?
     Use request coalescing, TTL jitter, stale-while-revalidate, controlled refresh and distributed
     locking where justified.
     440. What is Cassandra?
     A distributed wide-column database designed for high availability, horizontal scalability and
     high-throughput workloads.
     441. What is a Cassandra partition key?
     A key determining how data is distributed across the cluster. Poor choices can create
     hotspots.
     442. What is Cassandra replication factor?
     The number of replicas storing each partition's data.
     443. What is Cassandra QUORUM?
     A consistency level requiring acknowledgements from a majority of replicas in the relevant
     replica set.
     444. What is a database index?
     A data structure that speeds up lookups and filtering but adds storage and write overhead.
     445. What is a database deadlock?
     A cycle of transactions waiting for locks held by one another, requiring at least one
     transaction to be aborted.

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 153

12/15/26, 6:48 PM                                                Interview Preparation Plan



     446. What is connection pooling?
     Reusing established database connections to reduce connection overhead and control
     concurrency.
     447. What is database sharding?
     Partitioning data across multiple database instances to distribute storage and workload.
     448. What is read-after-write consistency?
     A guarantee that a client can observe its own completed writes when reading, according to
     the system's consistency model.
     449. How do you prevent duplicate coupon redemption?
     Use database transactions, unique constraints or atomic conditional updates, idempotency
     keys and carefully designed concurrency control.
     450. How do you design a highly available database across regions?
     Define consistency and RPO requirements, choose a replication model, implement controlled
     failover, secure replication and continuously test recovery.
     Part 19 – System Design and Distributed Systems
     Questions 451–[REDACTED PHONE]. Design a highly available e-commerce platform.
     Use global traffic routing, regional load balancers, stateless microservices, caching,
     messaging, replicated databases and multi-layer monitoring.
     452. Design a coupon redemption system.
     Use API gateway, authentication, rate limiting, Redis for read-heavy metadata, transactional
     redemption, idempotency and atomic quota enforcement.
     453. Design a rate limiter.
     Use token bucket or sliding-window logic with shared state where rate limits must apply
     across multiple application instances.
     454. Design a distributed cache.

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 154

12/15/26, 6:48 PM                                                Interview Preparation Plan



     Use consistent key distribution, replicas, eviction policies, TTLs, cache invalidation and
     protection against hotspots.
     455. Design a multi-region Kubernetes platform.
     Use independent regional clusters, global routing, centralised policy, GitOps, regional
     observability and tested data replication/failover.
     456. Design a centralised observability platform.
     Collect telemetry using OpenTelemetry agents and collectors, route data into
     metrics/logs/traces backends and expose dashboards and alerting.
     457. Design an enterprise CI/CD platform.
     Use source control, automated testing, artifact creation, security scanning, immutable
     promotion, GitOps deployment and progressive delivery.
     458. Design a secrets management platform.
     Use KMS-backed encryption, Vault or cloud secret managers, workload identity, automated
     rotation, least privilege and audit logs.
     459. Design a multi-tenant Kubernetes platform.
     Use isolation boundaries, namespaces or dedicated clusters as appropriate, RBAC, network
     policy, resource quotas, admission controls and central observability.
     460. What is the CAP theorem?
     During a network partition, a distributed system must trade off consistency and availability.
     461. What is the PACELC theorem?
     It extends CAP by considering that even without partitions, distributed systems trade off
     latency and consistency.
     462. What is the difference between availability and durability?
     Availability is the ability to serve requests; durability is the ability to preserve committed data.
     463. What is quorum?
     A majority or configured minimum number of members required to make a distributed
     decision or commit an operation.
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 155

12/15/26, 6:48 PM                                                Interview Preparation Plan



     464. What is split-brain?
     Two or more nodes incorrectly believe they are authoritative leaders, potentially accepting
     conflicting writes.
     465. What is leader election?
     A coordination process selecting one node to perform leader responsibilities.
     466. What is distributed locking?
     A coordination mechanism allowing only one participant at a time to access a protected
     resource, ideally using fencing tokens to prevent stale lock holders.
     467. What is eventual consistency?
     Replicas may temporarily differ but converge after updates propagate.
     468. What is backpressure?
     A mechanism that slows producers or rejects work when consumers cannot process
     incoming requests fast enough.
     469. What is load shedding?
     Deliberately rejecting lower-priority work to protect critical services from overload.
     470. What is graceful degradation?
     Maintaining core functionality while reducing optional features during partial failures or
     overload.
     471. What is bulkheading?
     Separating resources so failures in one component do not exhaust capacity across the entire
     system.
     472. What is a saga pattern?
     A distributed transaction approach using a sequence of local transactions and compensating
     actions.
     473. What is the outbox pattern?


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 156

12/15/26, 6:48 PM                                                Interview Preparation Plan



     Persisting business changes and corresponding events in the same database transaction,
     then publishing events asynchronously.
     474. What is exactly-once processing?
     A system-level guarantee that a logical operation takes effect once despite retries; it
     generally requires coordinated deduplication or transactional semantics rather than simply
     using a message broker setting.
     475. How do you design for a sudden 10x traffic spike?
     Use load testing, CDN, caching, autoscaling, queues, backpressure, rate limiting, database
     protection and capacity headroom.

     Part 20 – AI/ML, Leadership and Production Scenarios
     Questions 476–[REDACTED PHONE]. What is Artificial Intelligence?
     A field focused on building systems that perform tasks involving capabilities such as
     reasoning, language processing, perception and prediction.
     477. What is Machine Learning?
     A subset of AI where models learn patterns from data to make predictions or decisions.
     478. What is supervised learning?
     Training a model on labelled examples.
     479. What is unsupervised learning?
     Finding patterns and structures in data without explicit labels.
     480. What is deep learning?
     Machine learning based on multi-layer neural networks.
     481. What is an LLM?
     A Large Language Model is trained on large datasets to process and generate language.
     482. What is a Transformer?
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 157

12/15/26, 6:48 PM                                                Interview Preparation Plan



     A neural network architecture using attention mechanisms to model relationships between
     tokens.
     483. What is an embedding?
     A numerical vector representing learned semantic or other data characteristics.
     484. What is a vector database?
     A system designed to store and retrieve vectors using similarity search.
     485. What is RAG?
     Retrieval-Augmented Generation retrieves relevant external context and provides it to an
     LLM before generating an answer.
     486. Fine-tuning vs RAG?
     Fine-tuning changes model parameters using additional training; RAG supplies relevant
     external information at inference time.
     487. What is quantization?
     Reducing model numerical precision to lower memory usage and potentially improve
     inference performance.
     488. What is vLLM?
     An LLM inference serving framework using techniques such as PagedAttention and
     continuous batching to improve throughput.
     489. What is KV cache?
     A cache of attention keys and values from previous tokens, avoiding repeated computation
     during generation.
     490. How do you deploy an LLM on Kubernetes?
     Use GPU-enabled node pools, NVIDIA device plugins, model-serving software, GPU
     resource requests, model storage, autoscaling, observability and controlled rollout.
     491. How do you monitor GPU workloads?
     Track GPU utilisation, GPU memory, temperature, power, errors, queue depth, throughput
     and model latency.
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 158

12/15/26, 6:48 PM                                                Interview Preparation Plan




     492. What is TTFT?
     Time to First Token: the time from an inference request to the first generated token.
     493. What is AIOps?
     Applying AI and machine learning to operational tasks such as anomaly detection, alert
     correlation, incident summarisation and root cause assistance.
     494. How would you implement AI-powered incident remediation?
     Collect telemetry, correlate incidents, use RAG to retrieve historical runbooks, recommend a
     fix, validate it against policy and require approval for high-impact actions.
     495. How do you lead a major production incident?
     Establish an incident commander, assess impact, assign technical owners, prioritise
     mitigation, communicate clearly and coordinate recovery.
     496. How do you resolve disagreements about architecture?
     Use requirements, evidence, measurable trade-offs, prototypes and documented
     architecture decisions rather than personal preferences.
     497. How do you measure the success of a platform engineering team?
     Measure platform adoption, developer productivity, reliability, deployment lead time, change
     failure rate, toil reduction and infrastructure cost.
     498. How do you handle technical debt?
     Measure its operational impact, prioritise risk, allocate engineering capacity, define a
     roadmap and prevent repeated debt accumulation through standards.
     499. How would you establish an SRE organisation?
     Establish service ownership, SLIs/SLOs, error budgets, incident management, automation,
     observability, capacity planning and blameless postmortems.
     500. Why should Rakuten hire you for a Principal DevOps/SRE position?
     A strong answer:


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 159

12/15/26, 6:48 PM                                                Interview Preparation Plan



     "I bring 11.5 years of experience in DevOps, SRE and platform engineering, with significant
     hands-on experience operating large-scale Kubernetes infrastructure, cloud platforms,
     infrastructure automation and observability. My focus is not just keeping infrastructure
     running, but designing platforms that are scalable, secure, cost-efficient and resilient. I can
     combine deep technical troubleshooting with architecture ownership, cross-team
     collaboration and mentoring. I would bring that experience to improve Rakuten's platform
     reliability, engineering efficiency and operational maturity."


     21. Public resources to study alongside these 500 questions
     These are useful for going deeper into topics rather than memorising answers.
            1. DevOps Interview Questions – GitHub
        2,200+ questions across Kubernetes, AWS, Terraform, Linux, networking, CI/CD and SRE.
        Open the GitHub question bank

            2. Kubernetes documentation
        Authoritative reference for architecture, workloads, networking, storage and security.
        Kubernetes official documentation

             3. Google SRE books
        Reliability engineering, incident response, capacity planning and error budgets.
        Google SRE books

            4. AWS architecture and networking
        EKS, VPC, IAM, load balancing and cloud architecture.
        AWS EKS documentation

           5. GCP architecture
        GKE, Shared VPC, Cloud NAT and Workload Identity.
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 160

12/15/26, 6:48 PM                                                   Interview Preparation Plan



        GKE documentation

            6. OpenTelemetry
        Collectors, traces, metrics, exporters and production observability.
        OpenTelemetry documentation

            7. Terraform
        State, modules, providers, remote backends and advanced IaC.
        Terraform documentation

     22. My suggested interview strategy
     Don't try to memorise 500 answers word for word.
     For each question, practise this five-part structure:
       1. Definition: What is it?
       2. Internals: How does it work?
       3. Implementation: How have you used it?
       4. Failure: What happens when it breaks?
       5. Trade-off: Why would you choose it over an alternative?
     For example, if asked about kube-proxy, don't stop at "it handles Service networking."
     Explain iptables/IPVS/nftables, EndpointSlices, connection tracking, traffic forwarding, failure
     behaviour and alternatives such as Cilium.
     My priority for your Rakuten interview: Questions 126–300, 376–400, 426–500. These are
     especially relevant to a Lead/Principal SRE position.
     One final recommendation: use the 500 questions as your revision bank, but spend your
     mock interview time explaining real production incidents and architecture decisions. That is
     what will distinguish an 11.5-year Principal-level candidate from someone who has simply
     memorised interview answers.
     You said:
                                                    Give me the commands where ever needed for exam zombie
                                                    process how to identify

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

