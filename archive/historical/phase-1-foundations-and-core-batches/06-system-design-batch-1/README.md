# System Design — Batch 1

**Source:** Interview Preparation Plan.pdf, pages 170-277. Original question numbering, answers, examples and ordering are retained. The supplied edition and its visual links are documented in the companion section below.

**Study companion:** Work through the [commerce system-design guide](../../read.html?path=guides/03-system-design.md), then use the [capacity practice set](../../read.html?path=archive/supplemental-practice/16-capacity-reliability-leadership/README.md) for sizing follow-ups.

## Visual companion

> These images come from the supplied 775-page PDF. Their physical page numbers are separate from the historical 922-page edition cited in the source note above. See the [complete visual index](../../read.html?path=resources/source-materials/visuals/README.md) and the [editable supplemental flows](../../read.html?path=resources/diagrams/README.md).

### E-commerce request architecture — supplied PDF page 3

![E-commerce request architecture, extracted from supplied PDF physical page 3](../../resources/source-materials/visuals/ecommerce-request-architecture-p03.jpg)

**Review:** Trace the synchronous request path separately from queued background work; identify payment idempotency and data ownership.

### Multi-region disaster recovery — supplied PDF page 3

![Multi-region disaster recovery, extracted from supplied PDF physical page 3](../../resources/source-materials/visuals/multiregion-disaster-recovery-p03.jpg)

**Review:** Identify write ownership, replication lag, failover authority, split-brain prevention, and tested recovery objectives.

### Highly available database architecture — supplied PDF page 82

![Highly available database architecture, extracted from supplied PDF physical page 82](../../resources/source-materials/visuals/ha-database-p82.jpg)

**Review:** Review zone placement, read/write paths, health detection, failover authority, and replica lag.


## Original PDF page 170

12/15/26, 6:48 PM                                                  Interview Preparation Plan




     You said:
                                                                       Add architecture diagrams wherever needed

     ChatGPT said:
     You're right. The earlier 500-question bank was mainly theory and definitions. For a Lead /
     Principal DevOps / SRE interview at Rakuten Singapore, you need to demonstrate how you
     investigate incidents, run commands, design systems, debug failures, and explain trade-offs
     —not just define Kubernetes or networking concepts.
     I'll restructure it as a 500-question practical interview workbook, with architecture
     diagrams wherever they genuinely help.
     Each question will follow this format:
        1. Real-world scenario – what the interviewer asks.
        2. Investigation – commands, configurations, logs, and metrics to inspect.
        3. Solution – step-by-step remediation or implementation.
        4. Expected result – how to verify the fix.
        5. Senior-level explanation – trade-offs, failure modes, and prevention.
     I'll retain the original 20 subject areas and 500-question count, but convert the questions
     into practical, scenario-driven exercises. I'll use architecture diagrams for system flows,
     Kubernetes internals, networking, CI/CD, observability, databases, and AI infrastructure.
     Revised 500-question structure
     Section                                                      Practical Focus
                                                                 questions
     1. Linux administration and internals                              25 Processes, memory, filesystems,
                                                                            systemd
     2. Linux troubleshooting                                           25 CPU, memory, disk, performance
                                                                            incidents
     3. Networking                                                      25 DNS, TCP, routing, packet debugging
     4. TLS and protocols                                               25 Certificates, HTTPS, mTLS, WebSockets
     5. Docker and containers                                           25 Image failures, runtime, namespaces
     6. Kubernetes architecture                                         25 API server, scheduler, controllers, etcd

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 171

12/15/26, 6:48 PM                                                Interview Preparation Plan




     7. Kubernetes workloads                                           25 Deployments, scheduling, probes,
                                                                          autoscaling
     8. Kubernetes networking                                          25 Services, kube-proxy, CNI, CoreDNS
     9. Kubernetes operations and storage                              25 PV/PVC, upgrades, node failures
     10. Kubernetes security                                           25 RBAC, Secrets, capabilities, OPA
     11. Ingress and service mesh                                      25 Gateway API, ALB, Istio, Envoy
     12. AWS architecture                                              25 VPC, EKS, IAM, load balancing
     13. GCP architecture                                              25 VPC, GKE, IAM, Cloud NAT
     14. Terraform and IaC                                             25 State, modules, drift, automation
     15. CI/CD and GitOps                                              25 Jenkins, GitHub Actions, Argo CD
     16. Observability and SRE                                         25 Prometheus, Grafana, OTel, SLOs
     17. Python and Shell automation                                   25 Scripts, APIs, monitoring, remediation
     18. Databases and distributed storage                             25 HA, replication, failover, recovery
     19. System design                                                 25 Production architecture and scalability
     20. AI, leadership and production                                 25 RAG, LLM infrastructure, incident
     scenarios                                                            leadership
     Total                                                            500

     Part 1 — Linux administration and internals
       25 practical questions Commands included

     1. How do you identify a zombie process on a production Linux server?
     Scenario: Your monitoring system reports an increasing number of processes, but CPU
     utilization is normal.
     Investigation:
     # List zombie processes
     ps -eo pid,ppid,stat,cmd | awk '$3 ~ /^Z/ {print}'


     # Count zombie processes
     ps -eo stat | awk '$1 ~ /^Z/ {count++} END {print count+0}'



https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 172

12/15/26, 6:48 PM                                                Interview Preparation Plan



     # Identify the parent process
     ps -o pid,ppid,stat,cmd -p <ZOMBIE_PID>


     # Inspect the parent
     ps -fp <PPID>


     # View process hierarchy
     pstree -aps <ZOMBIE_PID>


     Expected output:
     PID            PPID           STAT           CMD
     [REDACTED PHONE]          Z              [python] <defunct>


     Solution:
          A zombie has already exited, but its parent has not collected its exit status.
          You cannot remove it by sending kill -9 to the zombie.
          Fix the parent application to call wait() or waitpid() .
          If appropriate, restart the parent process after assessing the impact.
     Senior-level point: Zombies consume process table entries, not meaningful CPU resources.
     A large number can indicate a broken parent process or process-management logic.
     2. A server has 100% CPU utilization. How do you investigate?
     Scenario: Production API latency has increased, and CPU utilization is at 100%.
     # Overall CPU usage
     top


     # Highest CPU-consuming processes
     ps aux --sort=-%cpu | head -20


     # Per-process CPU monitoring
     pidstat -u 1


     # Threads inside a process
     top -H -p <PID>


     # Process details
     ps -p <PID> -o pid,ppid,stat,%cpu,%mem,cmd



https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 173

12/15/26, 6:48 PM                                                Interview Preparation Plan



     # CPU core information
     mpstat -P ALL 1


     Investigation flow:




     Possible remediation:
         Identify runaway loops or excessive concurrency.
         Check traffic spikes and request volume.
         Profile the application.
         Scale horizontally if load is legitimate.
         Optimize inefficient queries or code.
     Verification:
     uptime
     mpstat -P ALL 1
     pidstat -u [REDACTED PHONE]. A Linux server is running out of memory. How do you troubleshoot it?
     # Available memory
     free -h




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 174

12/15/26, 6:48 PM                                                Interview Preparation Plan



     # Memory usage by process
     ps aux --sort=-%mem | head -20


     # Detailed memory statistics
     cat /proc/meminfo


     # Memory pressure and swap
     vmstat 1


     # Check OOM killer activity
     dmesg -T | grep -i -E 'oom|killed process'


     # Check system logs
     journalctl -k | grep -i oom


     Scenario: A Java application is repeatedly killed.
     Check:
     ps -p <PID> -o pid,%mem,rss,vsz,cmd
     cat /proc/<PID>/status


     Solution:
       1. Determine whether the host or a container is under memory pressure.
       2. Check application heap and native memory.
       3. Check for memory leaks.
       4. Review container memory limits.
       5. Increase capacity or optimize memory usage.
     Important: free -h showing low free memory does not necessarily mean memory
     exhaustion. Look at available , swap activity, and memory pressure.
     4. Disk usage is 100%, but du does not show where the space went. What do
     you do?
     # Filesystem usage
     df -h


     # Directory usage
     du -sh /* 2>/dev/null




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 175

12/15/26, 6:48 PM                                                Interview Preparation Plan



     # Find large files
     find /var -type f -size +500M -exec ls -lh {} \;


     # Deleted files still held open
     lsof +L1


     # Check inode usage
     df -i


     Common cause: An application deleted a large log file, but its process still has the file open.
     Solution:
         Identify the process using lsof +L1 .
         Arrange a safe log reopen or application restart.
         Avoid blindly killing production processes.
     5. A filesystem has free disk space but cannot create new files. Why?
     Scenario: Applications report No space left on device , although df -h shows
     available capacity.
     df -h
     df -i


     Likely cause: Inode exhaustion.
     Find directories containing large numbers of files:
     find /var -xdev -type f | awk -F/ '{print "/"$2"/"$3}' | sort | uniq -c |
     sort -nr | head


     Solution: Identify excessive small-file creation, clean up safely, and fix the application
     responsible.
     6. A process is stuck in D state. How do you troubleshoot it?
     ps -eo pid,ppid,stat,wchan:32,cmd | awk '$3 ~ /^D/'


     Inspect the process:

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 176

12/15/26, 6:48 PM                                                Interview Preparation Plan




     cat /proc/<PID>/wchan
     cat /proc/<PID>/stack


     Check storage:
     iostat -xz 1
     dmesg -T | tail -100


     Explanation: D state usually indicates uninterruptible sleep, commonly while waiting for I/O.
     Solution: Investigate storage, NFS, block-device latency, and kernel logs. Sending SIGKILL
     usually will not immediately resolve a process stuck in uninterruptible sleep.
     7. A service is running, but the application is not responding. How do you debug
     it?
     systemctl status nginx
     journalctl -u nginx -n 100 --no-pager


     # Listening ports
     ss -tulnp


     # Test locally
     curl -v http://127.0.0.1:8080/health


     # Check application process
     ps aux | grep nginx


     Check whether the problem is the process, listening socket, application dependency, or
     network path.
     8. How do you identify which process is listening on port 8080?
     ss -tulnp | grep ':8080'


     Alternative:
     lsof -i :8080



https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 177

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Check whether the application is listening on 127.0.0.1 or 0.0.0.0 . That distinction
     often explains why local requests work but remote requests fail.
     9. A service fails to start after a server reboot. How do you investigate?
     systemctl status <service>
     journalctl -u <service> -b
     systemctl is-enabled <service>
     systemctl cat <service>


     Check:
        Startup ordering and dependencies.
        Missing environment variables.
        Incorrect permissions.
        Mount availability.
        Port conflicts.
     10. How do you identify which process is consuming the most file descriptors?
     # File descriptors for one process
     ls /proc/<PID>/fd | wc -l


     # System-wide file descriptor limits
     cat /proc/sys/fs/file-nr


     # Process limits
     cat /proc/<PID>/limits


     # Open file summary
     lsof -p <PID> | wc -l


     Scenario: An application reports Too many open files .
     Investigate descriptor leaks, unclosed sockets, and file handles. Fix the application before
     increasing limits as a workaround.




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 178

12/15/26, 6:48 PM                                                Interview Preparation Plan



     11. How do you troubleshoot a process that keeps restarting?
     systemctl status <service>
     journalctl -u <service> --since "30 minutes ago"
     systemctl show <service> -p Restart -p NRestarts


     Inspect its exit code:
     systemctl show <service> -p ExecMainStatus -p ExecMainCode


     Check application crashes, dependency failures, OOM kills, and systemd restart policies.
     12. How do you identify a process consuming excessive threads?
     ps -eLf | wc -l
     ps -T -p <PID>
     top -H -p <PID>


     Check the application thread dump or profiler. Excessive thread creation can lead to memory
     pressure and scheduler overhead.
     13. How do you investigate high load average when CPU usage is low?
     uptime
     top
     vmstat 1
     iostat -xz 1
     ps -eo state,pid,ppid,wchan:32,cmd | awk '$1 ~ /^[DR]/'


     Senior-level explanation: Load average includes runnable tasks and tasks in uninterruptible
     sleep. High load with low CPU can indicate I/O bottlenecks.
     14. How do you find which user owns a process?
     ps -eo user,pid,ppid,stat,cmd
     ps -o user,pid,cmd -p <PID>




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 179

12/15/26, 6:48 PM                                                Interview Preparation Plan



     Use this to investigate permission issues, unexpected processes, and service-account
     behavior.
     15. How do you check whether a process is leaking memory?
     watch -n 2 'ps -p <PID> -o pid,%mem,rss,vsz,etime,cmd'


     Inspect memory mappings:
     pmap -x <PID>
     cat /proc/<PID>/smaps_rollup


     Track memory over time. A growing RSS trend under stable workload may indicate a leak, but
     distinguish heap, native memory, memory mappings, and caching.
     16. How do you identify which directory consumes the most space?
     du -xhd1 /var 2>/dev/null | sort -hr


     Find large files:
     find /var -xdev -type f -printf '%s %p\n' | sort -nr | head -20


     Use -x to avoid traversing other mounted filesystems.
     17. How do you monitor CPU, memory, disk and network in real time?
     top
     vmstat 1
     iostat -xz 1
     sar -n DEV 1


     For longer-term monitoring, use Prometheus Node Exporter and Grafana.




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 180

12/15/26, 6:48 PM                                                Interview Preparation Plan



     18. How do you identify failed SSH login attempts?
     # Ubuntu/Debian
     grep "Failed password" /var/log/auth.log


     # RHEL/Amazon Linux variants
     grep "Failed password" /var/log/secure


     # systemd journal
     journalctl -u sshd


     Look for repeated failures, unexpected source addresses, and unusual authentication
     patterns.
     19. How do you identify which process is making outbound connections?
     ss -antp
     lsof -i -n -P


     Inspect a particular process:
     lsof -Pan -p <PID> -i


     Use tcpdump when you need packet-level visibility:
     sudo tcpdump -i any host <DESTINATION_IP>



     20. How do you investigate a server that suddenly becomes slow?
     uptime
     top
     free -h
     vmstat 1
     iostat -xz 1
     sar -n DEV 1
     dmesg -T | tail -100


     Use this sequence:
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 181

12/15/26, 6:48 PM                                                Interview Preparation Plan



        1. Check CPU saturation.
        2. Check memory and swap.
        3. Check disk latency and utilization.
        4. Check network throughput and errors.
        5. Check kernel logs and recent deployments.
        6. Correlate the issue with application metrics.
     21. How do you check whether a kernel or system update caused a problem?
     uname -a
     uptime -s
     journalctl -b -p warning
     journalctl --list-boots


     Compare the current boot with previous boot logs:
     journalctl -b -1 -p err


     Check package history using the package manager appropriate to the OS.
     22. How do you check system resource limits?
     ulimit -a
     cat /proc/<PID>/limits
     sysctl -a | grep -E 'fs.file-max|kernel.pid_max'


     For systemd services, inspect:
     systemctl show <service> -p LimitNOFILE -p TasksMax



     23. How do you identify a process that has become a defunct child of a parent
     application?
     ps -eo pid,ppid,stat,etime,cmd | awk '$3 ~ /^Z/'
     pstree -p <PPID>




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 182

12/15/26, 6:48 PM                                                Interview Preparation Plan



     Investigate the parent's child-process handling. In Python, for example, subprocesses must
     be waited on or managed correctly.
     24. How do you investigate network packet drops on a Linux server?
     ip -s link
     ethtool -S eth0
     sar -n EDEV 1
     netstat -s


     Look for RX/TX errors, drops, overruns, and retransmissions. Correlate interface counters
     with switch, cloud networking, and application metrics.
     25. A production server is completely unreachable. What is your
     troubleshooting sequence?




     Useful commands from a reachable diagnostic host:
     ping <HOST>
     traceroute <HOST>
     nc -vz <HOST> 22
     ssh -vvv user@<HOST>




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 183

12/15/26, 6:48 PM                                                          Interview Preparation Plan



     On the server, if console access is available:
     ip addr
     ip route
     ss -tulnp
     systemctl status sshd
     journalctl -b -p err


     Lead-level answer: Don't immediately reboot. Establish whether the failure is infrastructure,
     routing, firewall, host resource exhaustion, or the SSH service. Preserve evidence before
     recovery if the incident requires root-cause analysis.

     Architecture diagram: Linux application and operating system




     The key interview distinction is that applications run in user space and request operating-
     system services through system calls. The kernel manages scheduling, memory, filesystems,
     networking, and hardware access.
     Commands to memorize before the interview
     Purpose                                                     Command
     Zombie processes                                            ps -eo pid,ppid,stat,cmd

     CPU                                                         top, pidstat , mpstat
     Memory                                                      free -h , vmstat

     Disk                                                        df -h , du -sh

     Inodes                                                      df -i




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 184

12/15/26, 6:48 PM                                                           Interview Preparation Plan




     I/O latency                                                 iostat -xz 1

     Network sockets                                             ss -tulnp

     Open files                                                  lsof

     Kernel errors                                               dmesg -T

     Service logs                                                journalctl -u SERVICE

     Process tree                                                pstree -ap

     System calls                                                strace -p PID




     Next part: Linux production troubleshooting and performance engineering (questions 26–
     50), including CPU spikes, memory leaks, disk latency, network drops, kernel issues, and
     actual incident-response exercises.
     I'll keep the same practical format across all 500, and use architecture diagrams in the
     sections where they explain a system better than text alone.
     You said:
                                                    Give me 500 questions and answers like above arch diagram,
                                                    scenario, commands

     ChatGPT said:
     I'll build the complete 500-question practical DevOps/SRE interview preparation bank, not
     a theory-only question list.
     Every question will include a real production scenario, architecture diagram where relevant,
     Linux/Kubernetes/AWS/GCP commands, troubleshooting steps, solution, verification, and a
     senior-level interview answer.
     To keep the answers useful rather than compressing them into one-line definitions, I'll deliver
     it in 20 parts of 25 questions each.
     Complete 500-question roadmap



https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 185

12/15/26, 6:48 PM                                                Interview Preparation Plan



        500 Practical DevOps & SRE Questions
        [REDACTED PHONE]
        Total questions                                          Technical domains

          01 Linux administration
             Questions 1–[REDACTED PHONE] Linux troubleshooting
             Questions 26–[REDACTED PHONE] Networking and TCP/IP
             Questions 51–[REDACTED PHONE] TLS, certificates and protocols
             Questions 76–[REDACTED PHONE] Docker and container internals
             Questions 101–[REDACTED PHONE] Kubernetes architecture
             Questions 126–[REDACTED PHONE] Kubernetes workloads and scheduling
             Questions 151–[REDACTED PHONE] Kubernetes networking
             Questions 176–[REDACTED PHONE] Kubernetes storage and operations
             Questions 201–[REDACTED PHONE] Kubernetes security, RBAC and OPA
             Questions 226–[REDACTED PHONE] Ingress, Gateway API and service mesh
             Questions 251–[REDACTED PHONE] AWS architecture and networking
             Questions 276–[REDACTED PHONE] GCP architecture and networking
             Questions 301–[REDACTED PHONE] Terraform and infrastructure as code
             Questions 326–[REDACTED PHONE] CI/CD and GitOps
             Questions 351–[REDACTED PHONE] Observability and SRE
             Questions 376–400
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 186

12/15/26, 6:48 PM                                                Interview Preparation Plan



          17 Python, Shell and automation
             Questions 401–[REDACTED PHONE] Database and distributed systems
             Questions 426–[REDACTED PHONE] System design and architecture
             Questions 451–[REDACTED PHONE] AI, leadership and production scenarios
             Questions 476–500

     Standard format for every question
        Question: Your Kubernetes production cluster is experiencing intermittent API
        failures. How do you troubleshoot?
          Scenario
        Multiple microservices are experiencing intermittent 503 errors. The cluster appears
        healthy, but application requests are failing.
        Architecture




        Commands
        kubectl get nodes -o wide
        kubectl get pods -A
        kubectl get svc -A
        kubectl get endpointslices -A


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 187

12/15/26, 6:48 PM                                                    Interview Preparation Plan



        kubectl get events -A --sort-by=.lastTimestamp
        kubectl top nodes
        kubectl top pods -A
        kubectl logs <pod> --previous


        Investigation
          1. Check whether pods are restarting.
          2. Check Service selectors and EndpointSlices.
          3. Inspect Ingress or Gateway logs.
          4. Check DNS resolution and network policies.
          5. Check application dependencies and database connection pools.
        Solution: Fix the identified failure, restore healthy endpoints, and validate the complete
        request path.
        Verification:
        kubectl get endpointslices -n <namespace>
        kubectl rollout status deployment/<deployment>
        curl -vk https://<application-domain>/health


        Senior-level discussion: Explain how you distinguish application failures from cluster
        networking failures, how you reduce blast radius, and how you prevent recurrence.
     I'll use this level of practical detail throughout the bank. The first 25 Linux questions above
     are Part 1; the remaining 475 will follow the same structure, with diagrams for Kubernetes,
     cloud networking, CI/CD, databases, observability and system design.
     You said:
                                                    Don't give me roadmap, all 500 questions with answers scenario
                                                    based and system design level explaination

     ChatGPT said:
     Understood. No more roadmaps, outlines, or lists of topics.
     You want actual interview questions with complete practical answers: production scenarios,
     architecture diagrams, commands, troubleshooting, implementation, verification, and
     Principal/Lead-level system-design explanations.


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 188

12/15/26, 6:48 PM                                                Interview Preparation Plan



     I'll provide the actual question bank, not another plan. Since 500 detailed answers exceed a
     single response's length, I'll continue in consecutive sections without replacing the content
     with a roadmap.
     500 Practical DevOps / SRE Interview Questions and Answers
     Part 2 — Linux production troubleshooting and performance (Questions 26–[REDACTED PHONE]. Production CPU usage suddenly reaches 100%. How do you identify the
     root cause without restarting the server?
       Scenario: Production incident
     Situation: An application server was running normally, but CPU usage suddenly reached
     100%. API response time increased from 200 ms to 8 seconds.
     Architecture




     Investigation commands
     # Overall load
     uptime


     # CPU utilization
     top




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 189

12/15/26, 6:48 PM                                                Interview Preparation Plan



     # Top CPU-consuming processes
     ps aux --sort=-%cpu | head -15


     # CPU usage per process
     pidstat -u 1


     # CPU usage per core
     mpstat -P ALL 1


     # Threads consuming CPU
     top -H -p <PID>


     For a Java process:
     jstack <PID> > thread-dump.txt


     # Find the hot thread's native thread ID
     top -H -p <PID>


     Convert the thread ID to hexadecimal and search for it in the thread dump:
     printf '%x\n' <TID>
     grep -i '<HEX_TID>' thread-dump.txt


     Possible root causes
         Infinite loop or inefficient algorithm.
         Traffic spike.
         Excessive thread creation.
         Garbage collection overhead.
         Expensive database queries.
         Encryption or compression overhead.
     Solution
      1. Identify the process and thread consuming CPU.
      2. Determine whether the load is legitimate or abnormal.
      3. Capture thread dumps or application profiles.
      4. Temporarily scale horizontally or remove unhealthy instances from traffic.
      5. Fix the underlying code or workload.
     Verification
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 190

12/15/26, 6:48 PM                                                Interview Preparation Plan




     pidstat -u 1
     uptime
     curl -w '%{time_total}\n' -o /dev/null -s http://localhost:8080/health


     Principal-level explanation: I would not restart the server immediately because that
     destroys evidence. I would correlate CPU saturation with traffic, garbage collection, request
     latency, deployment changes and thread-level behavior. My priority is restoring service while
     preserving enough diagnostic information to identify the root cause.

     27. Your application has a memory leak. How do you prove it?
     Scenario: Memory usage increases continuously. The application works initially but
     eventually crashes with an OOM error.
     Architecture




     Commands
     # Monitor process memory
     watch -n 2 'ps -p <PID> -o pid,%mem,rss,vsz,etime,cmd'


     # Detailed memory mappings
     pmap -x <PID>


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 191

12/15/26, 6:48 PM                                                Interview Preparation Plan




     # Memory summary
     cat /proc/<PID>/smaps_rollup


     # System memory
     free -h


     # OOM events
     dmesg -T | grep -i oom


     For Java:
     jcmd <PID> GC.heap_info
     jcmd <PID> GC.class_histogram
     jcmd <PID> VM.native_memory summary


     If heap-dump capture is enabled and safe:
     jcmd <PID> GC.heap_dump /tmp/heap.hprof


     Solution
         Compare memory usage over time under similar workload.
         Identify retained objects and references.
         Check caches, unbounded queues, thread-local objects and connection pools.
         Fix the leak and test under sustained load.
         Configure suitable memory limits and alerts.
     Verification: RSS and heap usage should stabilize under steady workload.
     Senior-level discussion: RSS and JVM heap are not identical. Native allocations, direct
     buffers, thread stacks and memory mappings also consume memory. A container can be
     OOM-killed even when the Java heap has not reached its configured maximum.

     28. A Linux server shows high load average, but CPU usage is only 20%. What is
     happening?
     Scenario: Monitoring reports load average of 40, but CPU utilization is low.
     Commands
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 192

12/15/26, 6:48 PM                                                Interview Preparation Plan




     uptime
     top
     vmstat 1
     iostat -xz 1


     # Processes in running or uninterruptible states
     ps -eo pid,stat,wchan:32,cmd | awk '$2 ~ /^[DR]/'


     Explanation
     Load average includes:
         Runnable tasks waiting for CPU.
         Tasks in uninterruptible sleep, commonly waiting for I/O.
     Architecture




     Solution
         Check disk latency and queue depth.
         Investigate NFS or remote storage.
         Check kernel logs for storage errors.
         Check blocked processes and their wait channels.
         Resolve the underlying I/O issue.


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 193

12/15/26, 6:48 PM                                                Interview Preparation Plan



     Principal-level explanation: High load does not automatically mean CPU saturation. I would
     distinguish CPU run-queue pressure from I/O wait and inspect r , b , wa in vmstat and
     iostat before deciding to scale CPU.




     29. Your disk is 100% full, but you cannot find the large file using du . What do
     you do?
     Scenario: df -h reports 100% utilization, but directory sizes do not explain it.
     Commands
     df -h
     du -xhd1 /var 2>/dev/null | sort -hr


     # Deleted files still open by processes
     sudo lsof +L1


     # Inode utilization
     df -i


     Architecture




     Solution

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 194

12/15/26, 6:48 PM                                                Interview Preparation Plan



      1. Find the deleted file using lsof +L[REDACTED PHONE]. Identify the owning process.
      3. Arrange a supported log-reopen operation or controlled restart.
      4. Confirm space is reclaimed.
     Verification
     df -h
     sudo lsof +L1


     Senior-level explanation: Unlinking a file removes its directory entry, not necessarily its
     allocated blocks. The blocks are reclaimed only after the last open file descriptor is closed.

     30. A production process is stuck in D state. Why doesn't kill -9 work?
     Scenario: A process is stuck for several hours. Sending SIGKILL does not terminate it.
     Commands
     ps -eo pid,ppid,stat,wchan:32,cmd | awk '$3 ~ /^D/'


     cat /proc/<PID>/wchan
     sudo cat /proc/<PID>/stack


     iostat -xz 1
     dmesg -T | tail -100


     Architecture




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 195

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Solution
         Check disk and storage connectivity.
         Investigate NFS mount availability.
         Inspect kernel and device errors.
         Restore the underlying I/O resource.
         Escalate to infrastructure or storage teams if needed.
     Senior-level explanation: D-state processes are in uninterruptible sleep. SIGKILL is pending
     but generally cannot complete until the kernel wait finishes. Rebooting should be a last
     resort, especially when the host is running critical workloads.

     31. An application reports Too many open files . How do you troubleshoot it?
     Scenario: A microservice suddenly cannot open new sockets or files.
     Commands
     # Process limits
     cat /proc/<PID>/limits


     # Current open descriptors
     ls /proc/<PID>/fd | wc -l


     # Open files
     sudo lsof -p <PID>


     # System-wide file descriptor usage
     cat /proc/sys/fs/file-nr


     # systemd service limits
     systemctl show <SERVICE> -p LimitNOFILE


     Solution
         Check whether the application closes files and sockets correctly.
         Look for connection leaks.
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 196

12/15/26, 6:48 PM                                                Interview Preparation Plan



        Review connection-pool lifecycle.
        Increase limits only after confirming that the workload requires them.
     Example systemd override:
     [Service]
     LimitNOFILE=65535


     Apply:
     sudo systemctl daemon-reload
     sudo systemctl restart <SERVICE>


     Verification
     cat /proc/<PID>/limits
     ls /proc/<PID>/fd | wc -l


     Senior-level explanation: Raising ulimit may reduce immediate failures, but it does not fix
     a descriptor leak. I would also monitor open descriptors over time and introduce application-
     level resource cleanup.

     32. A server is experiencing heavy swap usage. How do you troubleshoot?
     Scenario: Application latency increases even though CPU usage is moderate.
     Commands
     free -h
     vmstat 1


     # Swap devices
     swapon --show


     # Memory-consuming processes
     ps aux --sort=-%mem | head -20


     # Swap activity
     sar -W 1



https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 197

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Architecture




     Solution
         Identify memory-consuming applications.
         Check memory leaks and cache behavior.
         Check whether the workload has an unrealistic memory limit.
         Add capacity or reduce memory usage.
         Review swap configuration and workload characteristics.
     Verification: Check whether swap-in and swap-out activity decreases.
     Senior-level explanation: Swap usage alone does not prove an incident. Active swap churn,
     major page faults and application latency are stronger indicators of memory pressure.

     33. Your server is receiving a large number of TCP connections. How do you
     identify the problem?
     Scenario: API requests time out and the number of established connections keeps
     increasing.
     Commands


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 198

12/15/26, 6:48 PM                                                Interview Preparation Plan




     # TCP connection summary
     ss -s


     # Connections by state
     ss -ant


     # Listening sockets
     ss -tulnp


     # Count established connections
     ss -ant state established | wc -l


     # Connection count by remote IP
     ss -tn | awk 'NR>1 {print $5}' | sort | uniq -c | sort -nr | head


     # Socket statistics
     netstat -s


     Architecture




     Solution
         Check whether connections are legitimate.
         Identify connections stuck in unexpected states.
         Check application connection-pool limits.
         Inspect database connections.
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 199

12/15/26, 6:48 PM                                                Interview Preparation Plan



          Investigate keep-alive and timeout settings.
     Senior-level explanation: I would distinguish a traffic surge from a connection leak.
     Increasing connection limits without understanding the source can move the bottleneck to
     the database or exhaust file descriptors.

     34. A TCP connection remains in TIME_WAIT. Is this a problem?
     Scenario: You see thousands of TIME_WAIT sockets.
     ss -ant state time-wait | wc -l


     ss -ant state time-wait | head


     cat /proc/sys/net/ipv4/ip_local_port_range


     Explanation: TIME_WAIT helps ensure delayed TCP packets do not corrupt a new
     connection and supports reliable connection closure.
     Solution
         Investigate excessive short-lived connections.
         Use HTTP keep-alive and connection pooling where appropriate.
         Review client/server connection behavior.
         Avoid blindly changing kernel TCP settings.
     Senior-level explanation: TIME_WAIT is normally expected. It becomes a concern when it
     contributes to ephemeral-port exhaustion or connection-establishment failures.

     35. Your application can resolve DNS sometimes, but intermittently fails. How
     do you debug it?
     Scenario: API calls fail with Temporary failure in name resolution .
     Commands
     cat /etc/resolv.conf


     dig example.com
     dig @8.8.8.8 example.com


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 200

12/15/26, 6:48 PM                                                Interview Preparation Plan




     getent hosts example.com


     nslookup example.com


     # Check DNS port connectivity
     nc -vz <DNS_SERVER_IP> 53


     For packet-level debugging:
     sudo tcpdump -ni any port 53


     Architecture




     Solution
         Check resolver configuration.
         Check DNS server availability.
         Check UDP and TCP port 53 connectivity.
         Investigate TTL and stale records.
         Check DNS rate limits and caching behavior.
     Senior-level explanation: DNS uses both UDP and TCP. Large responses and truncated
     responses can require TCP fallback. I would investigate resolution from the application's
     actual network namespace, not just from the host.
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 201

12/15/26, 6:48 PM                                                Interview Preparation Plan




     36. Your server cannot connect to an external API on port 443. How do you
     troubleshoot?
     Commands
     # DNS resolution
     dig api.example.com


     # TCP connectivity
     nc -vz api.example.com 443


     # HTTP/TLS debugging
     curl -v https://api.example.com


     # Routing
     ip route get <DESTINATION_IP>


     # TLS details
     openssl s_client -connect api.example.com:443 -servername api.example.com


     Architecture




     Possible root causes

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 202

12/15/26, 6:48 PM                                                Interview Preparation Plan



         DNS resolution failure.
         Missing route.
         Egress firewall restrictions.
         Security group or network ACL.
         Missing NAT gateway.
         TLS certificate failure.
         Remote API outage.
     Solution: Identify the first failing layer and fix it there. Do not assume that a successful DNS
     lookup means the remote service is reachable.

     37. Your application experiences intermittent packet loss. How do you
     investigate?
     Commands
     ping -c 100 <DESTINATION_IP>


     mtr -rw <DESTINATION_IP>


     ip -s link


     ethtool -S eth0


     sar -n EDEV 1


     sudo tcpdump -ni eth0 host <DESTINATION_IP>


     Architecture




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 203

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Solution
         Compare packet loss at different points.
         Check interface errors and drops.
         Check retransmissions.
         Inspect routing and MTU.
         Compare host metrics with cloud-network metrics.
     Senior-level explanation: ICMP loss alone is not proof of application packet loss because
     routers may rate-limit ICMP. I would correlate it with TCP retransmissions and actual
     application request failures.

     38. How do you identify whether a network problem is caused by MTU
     mismatch?
     Scenario: Small requests work, but large requests hang or fail.
     Commands
     ip link show


     # Linux: test IPv4 path MTU
     ping -M do -s 1472 <DESTINATION_IP>


     # Inspect route MTU
     ip route get <DESTINATION_IP>


     # Inspect packets
     sudo tcpdump -ni any host <DESTINATION_IP>


     Architecture



https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 204

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Solution
         Check MTU across the complete path.
         Account for VXLAN, IPsec and other encapsulation overhead.
         Check whether ICMP fragmentation-needed messages are blocked.
         Set a suitable MTU or enable appropriate path-MTU discovery.
     Senior-level explanation: MTU problems frequently appear in overlay networks, VPNs and
     container networking. The correct MTU is determined by the smallest effective MTU along
     the path.

     39. How do you troubleshoot a TLS handshake failure?
     Scenario: curl reports SSL certificate problem or handshake failure .
     Commands
     # Inspect certificate and handshake
     openssl s_client -connect example.com:443 -servername example.com


     # Verify certificate chain
     openssl s_client -connect example.com:443 \
         -servername example.com -showcerts


     # Check certificate dates
     openssl x509 -in certificate.crt -noout -dates


     # Check certificate subject and SAN
     openssl x509 -in certificate.crt -noout -subject -ext subjectAltName


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 205

12/15/26, 6:48 PM                                                Interview Preparation Plan




     # HTTP-level debugging
     curl -v https://example.com


     Architecture




     Possible causes
          Expired certificate.
          Incorrect hostname or SAN.
          Missing intermediate certificate.
          Unsupported TLS version or cipher.
          Incorrect SNI.
          Client certificate missing in mTLS.
     Senior-level explanation: I would inspect the complete certificate chain, SNI, hostname
     validation, negotiated TLS version and cipher suite before replacing certificates or weakening
     TLS settings.

     40. A service works locally but cannot be reached remotely. How do you debug
     it?
     Commands

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 206

12/15/26, 6:48 PM                                                Interview Preparation Plan




     ss -tulnp


     ip addr
     ip route


     curl -v http://127.0.0.1:8080


     nc -vz <SERVER_IP> 8080


     sudo nft list ruleset
     sudo iptables -L -n -v


     Architecture




     Common cause: The application listens on 127.0.0.1:8080 instead of 0.0.0.0:8080 .
     Solution: Bind to the intended interface, validate host and cloud firewall rules, and confirm
     that the route is correct.
     Senior-level explanation: I would test each layer separately: application binding, host
     firewall, cloud firewall, routing and remote connectivity.



https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 207

12/15/26, 6:48 PM                                                Interview Preparation Plan



     41. Your server has high disk I/O wait. How do you identify the responsible
     process?
     Commands
     iostat -xz 1


     pidstat -d 1


     iotop -o


     vmstat 1


     lsblk


     Architecture




     Important metrics
          await : Average I/O request time.
          aqu-sz : Average queue size.
          %util : Device utilization, interpreted carefully, especially on parallel SSDs.
          Read/write throughput and IOPS.
     Solution: Identify the process and workload responsible, inspect storage capacity and
     latency, and optimize database queries, logging or I/O patterns as appropriate.
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 208

12/15/26, 6:48 PM                                                Interview Preparation Plan




     42. How do you troubleshoot a Linux kernel panic?
     Scenario: A production VM unexpectedly reboots.
     Commands
     journalctl --list-boots


     journalctl -b -1 -k


     dmesg -T


     last -x


     grep -i -E 'panic|oops|BUG:' /var/log/messages


     Architecture




     Solution
         Preserve kernel logs and crash dumps.
         Check recent kernel or driver upgrades.
         Inspect hardware and storage health.
         Analyze crash dump using appropriate tools such as crash and kdump .
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 209

12/15/26, 6:48 PM                                                Interview Preparation Plan



         Test a kernel fix in staging before production rollout.
     Senior-level explanation: A reboot is not the root cause. I would preserve crash evidence
     and correlate the stack trace with kernel, driver and hardware changes.

     43. How do you identify whether a process is blocked on a lock?
     Scenario: Application requests are hanging, but CPU usage is low.
     Commands
     ps -L -p <PID> -o pid,tid,stat,wchan,comm


     sudo strace -f -tt -p <PID>


     cat /proc/<PID>/stack


     For Java:
     jstack <PID>


     Solution
         Capture multiple thread dumps.
         Look for threads waiting on the same lock.
         Identify lock ownership.
         Investigate deadlocks or lock contention.
         Fix synchronization and reduce critical-section duration.
     Senior-level explanation: One thread dump may show a temporary wait. Multiple dumps
     over time help distinguish a persistent deadlock from normal contention.

     44. A Linux server has a high number of context switches. What could cause it?
     Commands
     vmstat 1


     pidstat -w 1


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 210

12/15/26, 6:48 PM                                                Interview Preparation Plan




     mpstat -P ALL 1


     Scenario: A highly concurrent service has many threads and low throughput.
     Possible causes
         Excessive thread creation.
         Too many runnable processes.
         Lock contention.
         Excessive context switching between short-lived tasks.
         Overloaded application worker pools.
     Solution: Review thread pools, concurrency, application locking and workload scheduling.
     Senior-level explanation: Context switches are not inherently bad. I would correlate them
     with CPU usage, runnable queue length and application throughput.

     45. How do you investigate an application that crashes due to segmentation
     faults?
     Commands
     dmesg -T | grep -i segfault


     journalctl -k | grep -i segfault


     ulimit -c


     coredumpctl list


     coredumpctl info <PID>


     Analyze a core dump:
     gdb /path/to/application /path/to/core


     Architecture


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 211

12/15/26, 6:48 PM                                                    Interview Preparation Plan




     Senior-level explanation: I would inspect the stack trace, binary version, libraries, recent
     changes and reproducibility. A segmentation fault can result from invalid pointers, memory
     corruption or incompatible native libraries.

     46. How do you identify whether a server is CPU-bound or I/O-bound?
     Commands
     vmstat 1
     mpstat -P ALL 1
     iostat -xz 1
     pidstat -u -d 1



     Indicator                                       CPU-bound                                    I/O-bound
     CPU utilization                                 High                                         May be low
     Run queue                                       Often high                                   May vary
     I/O wait                                        Often low                                    May be high
     Disk latency                                    Not necessarily high                         Often high
     Application behavior                            CPU processing delays                        Waiting on storage



https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 212

12/15/26, 6:48 PM                                                Interview Preparation Plan



     Solution: Identify the constrained resource before scaling. CPU-bound services may need
     more CPU or code optimization. I/O-bound services need storage, database or application-
     I/O improvements.

     47. Your application has become slow after a deployment. How do you
     investigate?
     Scenario: Deployment completed successfully, but request latency increased.
     Architecture



     Commands
     # Application service logs
     journalctl -u <SERVICE> --since "30 minutes ago"


     # CPU and memory
     pidstat -u -r 1


     # Network connections
     ss -s


     # HTTP timing
     curl -s -o /dev/null \



https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 213

12/15/26, 6:48 PM                                                Interview Preparation Plan



         -w 'connect=%{time_connect} total=%{time_total}\n' \
         https://example.com


     Solution
          Compare latency before and after deployment.
          Check database queries and connection pools.
          Compare resource consumption.
          Inspect traces and error rates.
          Roll back if user impact is significant and rollback is safe.
     Principal-level explanation: I would use progressive delivery, canary analysis and automated
     rollback thresholds to reduce the risk of future deployment regressions.

     48. How do you monitor a Linux server with Prometheus and Grafana?
     Architecture




     Install and run Node Exporter example
     ./node_exporter \
         --web.listen-address=:9100


     Prometheus scrape configuration:
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 214

12/15/26, 6:48 PM                                                Interview Preparation Plan




     scrape_configs:
          - job_name: linux-nodes
              static_configs:
                    - targets:
                        - '10.0.1.10:9100'
                        - '10.0.1.11:9100'


     Useful PromQL
     CPU utilization:
     100 * (1 - avg by(instance) (
          rate(node_cpu_seconds_total{mode="idle"}[5m])
     ))


     Memory utilization:
     100 * (
          1 - node_memory_MemAvailable_bytes
          / node_memory_MemTotal_bytes
     )


     Filesystem utilization:
     100 * (
          1 -
          node_filesystem_avail_bytes{fstype!~"tmpfs|overlay"}
          /
          node_filesystem_size_bytes{fstype!~"tmpfs|overlay"}
     )


     Senior-level explanation: I would alert on sustained resource pressure and user impact
     rather than isolated utilization spikes. Dashboards should support incident investigation, not
     merely display metrics.




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 215

12/15/26, 6:48 PM                                                Interview Preparation Plan



     49. How would you write a script to monitor CPU and memory across Linux
     nodes?
     Scenario: Your organization has 100 Linux nodes and needs automated health monitoring.
     Architecture




     Example Python implementation
     import psutil
     import time
     import logging


     logging.basicConfig(level=logging.INFO)


     CPU_THRESHOLD = 85
     MEMORY_THRESHOLD = 90


     def monitor():
             cpu = psutil.cpu_percent(interval=2)
             memory = psutil.virtual_memory().percent
             disk = psutil.disk_usage("/").percent


             logging.info(
                    "CPU=%s%% MEMORY=%s%% DISK=%s%%",
                    cpu, memory, disk
             )


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 216

12/15/26, 6:48 PM                                                Interview Preparation Plan




             if cpu > CPU_THRESHOLD:
                    logging.warning("High CPU utilization")


             if memory > MEMORY_THRESHOLD:
                    logging.warning("High memory utilization")


             if disk > 90:
                    logging.warning("High disk utilization")


     if __name__ == "__main__":
             while True:
                    monitor()
                    time.sleep(30)


     Install:
     pip install psutil


     Run:
     python3 monitor.py


     Production improvements
         Use SSH or an agent for remote monitoring rather than assuming the script runs on
         every host.
         Add authentication and timeouts.
         Export metrics to Prometheus.
         Avoid one central process blocking on an unavailable host.
         Add structured logs and alert deduplication.
     Senior-level explanation: For 100 or 1,000 nodes, I would generally prefer a Prometheus
     Node Exporter model with centralized scraping rather than building a custom SSH polling
     system. The script is useful for demonstrating the monitoring logic.

     50. A production Linux server is slow, but no single metric looks abnormal. How
     do you investigate?
     Scenario: Users report latency, but CPU, memory and disk utilization appear normal.
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 217

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Investigation architecture




     Commands
     # Overall system
     uptime
     vmstat 1
     mpstat -P ALL 1


     # Process-level
     pidstat -u -r -d -w 1


     # Disk
     iostat -xz 1


     # Network
     ss -s
     sar -n DEV 1
     ip -s link


     # Kernel
     dmesg -T | tail -100


     What I would investigate
      1. Application queueing and thread pools.
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 218

12/15/26, 6:48 PM                                                Interview Preparation Plan



       2. Database connection-pool exhaustion.
       3. DNS lookup latency.
       4. Network retransmissions.
       5. Lock contention.
       6. Downstream service latency.
       7. Garbage collection pauses.
       8. Load balancer connection behavior.
     Principal-level explanation:
     A system can be slow without showing 100% CPU, memory or disk utilization. For example, a
     service can spend most of its time waiting for a downstream database, DNS resolver or
     connection pool.
     I would start with the user-facing latency metric, trace a slow request across dependencies,
     identify the largest contributor to latency, and then correlate it with infrastructure metrics.
     This avoids prematurely scaling infrastructure when the actual bottleneck is an application
     dependency.

     Part 3 — Networking and TCP/IP (Questions 51–[REDACTED PHONE]. A user opens your application URL, but the browser shows a timeout. Explain
     the complete request path and debug it.
     Scenario: https://app.example.com is not accessible.
     Architecture




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 219

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Commands
     dig app.example.com
     nslookup app.example.com
     nc -vz app.example.com 443
     curl -vk https://app.example.com
     traceroute app.example.com
     openssl s_client -connect app.example.com:443 \
         -servername app.example.com


     Troubleshooting order
         DNS resolution.
         TCP connection.
         TLS negotiation.
         Load balancer listener.
         Ingress routing.
         Application health.
         Database or downstream dependency.
     Senior-level explanation: I would identify the exact failing layer rather than treating every
     timeout as an application problem.

     52. Explain the TCP three-way handshake and how you troubleshoot connection
     establishment failures.
     Architecture




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 220

12/15/26, 6:48 PM                                                      Interview Preparation Plan




     Commands
     ss -ant
     sudo tcpdump -ni any 'tcp port 443'
     nc -vz example.com 443


     Scenario: The client sends SYN packets but never receives SYN-ACK.
     Possible causes:
         Server unavailable.
         Firewall silently drops packets.
         Incorrect routing.
         Service not listening.
         Network ACL restrictions.
     Senior-level explanation: SYN without SYN-ACK suggests the connection is not being
     established. SYN-ACK without the final ACK suggests a return-path or client-side problem.
     Packet captures on both ends help isolate the failure.

     53. What is the difference between TCP and UDP? Give a production scenario.
     TCP                                                   UDP
     Connection-oriented                                   Connectionless
     Reliable ordered delivery                             No built-in delivery guarantee
     Retransmission                                        Application-managed recovery if needed
     Flow and congestion control                           No TCP-style flow control
     Examples: HTTPS, SSH                                  Examples: DNS queries, streaming, QUIC transport
     Scenario: DNS queries are failing.
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 221

12/15/26, 6:48 PM                                                Interview Preparation Plan




     dig example.com
     dig +tcp example.com


     If UDP fails but TCP succeeds, investigate UDP filtering, fragmentation, packet loss and DNS
     response size.
     Senior-level explanation: I would choose transport based on application semantics,
     reliability requirements and latency. UDP is not automatically faster in every real-world
     workload.

     54. Your application is experiencing TCP retransmissions. How do you debug?
     netstat -s | grep -i retrans
     ss -ti
     sar -n TCP,ETCP 1


     sudo tcpdump -ni any host <DESTINATION_IP>


     Architecture




     Possible causes
        Packet loss.
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 222

12/15/26, 6:48 PM                                                Interview Preparation Plan



         Network congestion.
         Incorrect MTU.
         Firewall or middlebox behavior.
         Server overload.
     Solution: Correlate retransmissions with interface drops, latency and application errors. Do
     not blindly change TCP retransmission settings.

     55. Explain ephemeral ports and troubleshoot ephemeral port exhaustion.
     Scenario: Applications intermittently fail to establish outbound connections.
     cat /proc/sys/net/ipv4/ip_local_port_range


     ss -ant


     ss -ant state time-wait | wc -l


     ss -ant | awk 'NR>1 {print $1}' | sort | uniq -c


     Architecture




     Solution

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 223

12/15/26, 6:48 PM                                                Interview Preparation Plan



         Use connection pooling.
         Reuse persistent connections.
         Avoid excessive short-lived connections.
         Investigate TIME_WAIT and connection churn.
         Check NAT gateway port exhaustion in cloud environments.
     Senior-level explanation: The usable source-port space is affected by destination tuples,
     local bind behavior, network namespaces and NAT. Port exhaustion must be diagnosed at the
     correct layer.

     56. Your DNS records were updated, but users still reach the old server. Why?
     Scenario: A deployment switches the application to a new IP address, but some users still
     access the previous server.
     dig app.example.com
     dig app.example.com +trace


     # Check configured DNS TTL
     dig app.example.com +noall +answer


     # Inspect local cache services where available
     resolvectl statistics


     Possible causes
         DNS TTL not expired.
         Recursive resolver caching.
         Local DNS cache.
         Application-level DNS caching.
         CDN caching.
     Solution
      1. Inspect authoritative DNS.
      2. Compare recursive resolvers.
      3. Check TTL.
      4. Inspect client and application caching.
      5. Keep old infrastructure available during a safe migration window.

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 224

12/15/26, 6:48 PM                                                Interview Preparation Plan



     Senior-level explanation: DNS propagation is primarily a caching and TTL issue, not a
     guarantee that every resolver changes simultaneously.

     57. How do you troubleshoot a DNS SERVFAIL response?
     dig example.com
     dig @<DNS_SERVER> example.com
     dig +trace example.com
     dig example.com DNSKEY


     Possible causes
         DNSSEC validation problems.
         Broken delegation.
         Unreachable authoritative nameservers.
         Incorrect DNS records.
         Resolver failures.
     Solution: Compare authoritative and recursive responses, inspect delegation, and validate
     DNSSEC where enabled.
     Senior-level explanation: SERVFAIL is different from NXDOMAIN. SERVFAIL indicates the
     resolver could not complete the lookup; NXDOMAIN indicates the name does not exist.

     58. What is the difference between NAT and PAT? Explain with an AWS example.
     Architecture




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 225

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Scenario: EC2 instances in a private subnet need outbound internet access but should not
     receive unsolicited internet connections.
     AWS checks
     aws ec2 describe-nat-gateways
     aws ec2 describe-route-tables
     aws ec2 describe-subnets


     Explanation
         NAT translates private addresses into routable addresses.
         PAT additionally uses port translation to multiplex connections through an address.
     Senior-level explanation: A NAT Gateway provides outbound connectivity for private subnet
     resources. It does not replace security groups, and it is not an inbound load balancer.

     59. How do you troubleshoot a routing issue on Linux?
     ip addr
     ip route
     ip rule
     ip route get <DESTINATION_IP>
     ip neigh


     Scenario: A host can access its local subnet but cannot access another subnet.
     Architecture




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 226

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Solution
          Check interface IP and subnet mask.
          Check route table.
          Check default gateway.
          Check return routing.
          Check firewall and network ACL.
          Check overlapping CIDRs.
     Senior-level explanation: A successful outbound route is not sufficient; return routing must
     also exist. I would use ip route get and packet captures to verify the path.

     60. Your application cannot reach a service in another subnet. How do you
     troubleshoot?
     Commands
     ip route get <DESTINATION_IP>
     traceroute <DESTINATION_IP>
     nc -vz <DESTINATION_IP> <PORT>
     sudo tcpdump -ni any host <DESTINATION_IP>


     Cloud investigation
         Route tables.
         Security groups.
         Network ACLs.
         VPC peering or transit gateway.
         VPN or interconnect.
         Firewall rules.

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 227

12/15/26, 6:48 PM                                                Interview Preparation Plan



     Senior-level explanation: I would validate the complete bidirectional path, including source
     and destination routes, security policies and network translation.

     61. Explain ARP and troubleshoot an IP address that is not reachable on a local
     subnet.
     ip neigh
     arp -an
     sudo tcpdump -ni eth0 arp


     Architecture




     Scenario: A host has the correct IP but cannot communicate with another machine on the
     same subnet.
     Check:
        Duplicate IP addresses.
        ARP cache.
        VLAN configuration.
        Interface state.
        Layer-2 connectivity.

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 228

12/15/26, 6:48 PM                                                Interview Preparation Plan



     Senior-level explanation: ARP resolves IPv4 addresses to MAC addresses within the local
     broadcast domain. A routing issue and an ARP issue are different failure classes.

     62. What happens when you execute curl https://google.com ?
     Scenario: The interviewer asks you to explain the complete networking journey.
     Architecture




     Commands to observe
     curl -v https://google.com


     curl -w '\nDNS: %{time_namelookup}\nConnect: %{time_connect}\nTLS: %
     {time_appconnect}\nTotal: %{time_total}\n' \
         -o /dev/null -s https://google.com


     Senior-level explanation: This command is an excellent troubleshooting tool because it
     helps separate DNS resolution, TCP connection establishment, TLS negotiation and HTTP
     response time.



https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 229

12/15/26, 6:48 PM                                                Interview Preparation Plan



     63. What is the difference between a reverse proxy and a forward proxy?
     Architecture




     Scenario: Your organization wants to control outbound internet traffic and expose internal
     services securely.
     Solution
         Use a forward proxy for outbound client traffic.
         Use a reverse proxy for inbound application traffic.
         Apply authentication, access control, logging and TLS policies appropriately.
     Senior-level explanation: A reverse proxy hides backend implementation details and can
     provide routing, TLS termination, caching and load balancing.

     64. Your application has a connection timeout but the server responds to ping.
     Why?
     Commands
     ping <HOST>
     nc -vz <HOST> 443
     curl -v https://<HOST>
     ss -ant


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 230

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Possible reasons
          ICMP is permitted but TCP is blocked.
          Service is not listening.
          Firewall blocks the application port.
          Load balancer listener is misconfigured.
          TLS negotiation fails.
          Server accepts connections but the application does not respond.
     Senior-level explanation: Ping tests ICMP reachability, not application availability. I would
     test the actual protocol and port.

     65. Explain the difference between a stateful firewall and a stateless firewall.
     Scenario: A security rule permits outbound traffic, but return packets are blocked.
     Architecture




     Explanation
         Stateful firewalls track connection state and allow related return traffic.
         Stateless firewalls evaluate packets independently based on rules.
     AWS example

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 231

12/15/26, 6:48 PM                                                Interview Preparation Plan



         Security groups are stateful.
         Network ACLs are stateless.
     Verification
     aws ec2 describe-security-groups
     aws ec2 describe-network-acls


     Senior-level explanation: With stateless controls, return traffic requires explicit rules. This is
     a common cause of asymmetric connectivity problems in cloud networks.

     66. How do you investigate a port conflict?
     Scenario: An application fails to start with Address already in use .
     sudo ss -tulnp
     sudo lsof -i :8080
     sudo fuser -v 8080/tcp


     Solution
         Identify the process owning the port.
         Determine whether it is expected.
         Check whether another service or old process is running.
         Correct the application port or service configuration.
         Avoid killing unknown processes.
     Verification
     sudo ss -ltnp | grep ':8080'
     curl -v http://localhost:[REDACTED PHONE]. What is a SYN flood attack, and how would you detect it?
     Scenario: A server has a high number of half-open TCP connections.
     ss -ant state syn-recv | wc -l



https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 232

12/15/26, 6:48 PM                                                  Interview Preparation Plan



     netstat -s | grep -i listen


     sudo tcpdump -ni any 'tcp[tcpflags] & tcp-syn != 0'


     Architecture




     Solution
         Validate traffic patterns.
         Use upstream DDoS protection.
         Apply suitable SYN protection mechanisms.
         Review load balancer and firewall protections.
         Escalate to the network security team.
     Senior-level explanation: A high SYN count alone does not prove an attack. Correlate it with
     source distribution, connection completion rates and service impact.

     68. Explain HTTP 502, 503 and 504 errors with troubleshooting commands.
     Code              Meaning                                   Common reason
     502               Bad Gateway                               Invalid upstream response
     503               Service Unavailable                       No healthy backend or overload

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 233

12/15/26, 6:48 PM                                                  Interview Preparation Plan




     504               Gateway Timeout                           Upstream response timed out
     Commands
     curl -v https://app.example.com


     kubectl get pods -o wide
     kubectl get endpointslices -A
     kubectl logs <ingress-pod> -n <namespace>
     kubectl describe service <service>


     Architecture




     Senior-level explanation: I would distinguish an invalid upstream response from an
     unavailable backend and an upstream timeout. The remediation differs significantly.

     69. Your load balancer reports unhealthy targets. How do you troubleshoot?
     Scenario: The application is running, but the load balancer removes all targets.
     AWS commands
     aws elbv2 describe-target-health \
         --target-group-arn <TARGET_GROUP_ARN>


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 234

12/15/26, 6:48 PM                                                Interview Preparation Plan




     aws elbv2 describe-target-groups \
         --target-group-arns <TARGET_GROUP_ARN>


     On the target:
     ss -tulnp
     curl -v http://localhost:<PORT>/health


     Architecture




     Possible causes
          Incorrect health-check path.
          Incorrect port.
          Application startup delay.
          Security group restrictions.
          Health endpoint depends on an unhealthy downstream service.
          Incorrect success-code matcher.
     Senior-level explanation: Health checks should reflect the right level of readiness. A
     liveness check should not necessarily fail because a temporary downstream dependency is
     unavailable.

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 235

12/15/26, 6:48 PM                                                Interview Preparation Plan




     70. How do you troubleshoot asymmetric routing?
     Scenario: A TCP connection reaches the destination, but the return traffic follows a different
     network path.
     Commands
     ip route
     ip rule
     ip route get <SOURCE_IP>
     sudo tcpdump -ni any host <PEER_IP>


     Architecture




     Solution
         Inspect routing in both directions.
         Check multiple network interfaces.
         Check policy-based routing.
         Check firewall state tracking.
         Check load balancer and NAT paths.
     Senior-level explanation: Stateful firewalls and NAT devices can fail when return traffic
     bypasses the device that established connection state.

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 236

12/15/26, 6:48 PM                                                Interview Preparation Plan




     71. How do you troubleshoot network congestion?
     Commands
     sar -n DEV 1
     sar -n TCP,ETCP 1
     ip -s link
     ethtool -S eth0
     ss -ti


     Solution
         Compare throughput with interface capacity.
         Inspect drops and retransmissions.
         Identify heavy traffic sources.
         Check QoS and shaping.
         Review application traffic patterns.
         Scale or optimize the network path where justified.
     Senior-level explanation: High bandwidth utilization alone does not establish congestion.
     Queue drops, latency, retransmissions and workload behavior provide stronger evidence.

     72. Your server can access the internet but cannot access a specific destination.
     How do you debug?
     dig <HOST>
     ip route get <DESTINATION_IP>
     nc -vz <HOST> <PORT>
     traceroute <HOST>
     curl -v https://<HOST>


     Check:
        Destination-specific routing.
        Proxy settings.
        Firewall policy.
        DNS differences.
        Remote IP allowlists.
        TLS SNI and certificates.
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 237

12/15/26, 6:48 PM                                                       Interview Preparation Plan



     Senior-level explanation: A working internet connection only proves general connectivity. It
     does not prove the route or policy for every destination.

     73. What is the difference between HTTP/1.1, HTTP/2 and HTTP/3?
     Protocol             Transport                         Important feature
     HTTP/1.1             TCP                               Persistent connections
     HTTP/2               TCP                               Multiplexed streams
     HTTP/3               QUIC over UDP                     Reduced transport-level head-of-line blocking
     Commands
     curl -I --http1.1 https://example.com
     curl -I --http2 https://example.com
     curl -I --http3 https://example.com


     Senior-level explanation: HTTP/2 multiplexes streams over one TCP connection, so packet
     loss can affect multiple streams. HTTP/3 uses QUIC, which implements transport behavior
     over UDP and supports independent stream delivery.

     74. How would you design secure network segmentation for a multi-tier
     application?
     Architecture




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 238

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Design
         Public subnet: Load balancers and controlled ingress.
         Private application subnet: Application servers and Kubernetes workers.
         Private data subnet: Databases and storage.
         Restrict east-west traffic.
         Use private endpoints where supported.
         Centralize logging and network flow visibility.
     AWS verification
     aws ec2 describe-vpcs
     aws ec2 describe-subnets
     aws ec2 describe-route-tables
     aws ec2 describe-security-groups
     aws ec2 describe-network-acls


     Senior-level explanation: Network segmentation should follow application trust boundaries,
     not just organizational teams. I would use least-privilege connectivity, private service access
     and centralized policy enforcement.

     75. Design a highly available network architecture for a customer-facing
     application.
     Scenario: An application serves millions of requests and must remain available if an
     availability zone fails.
     Architecture




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 239

12/15/26, 6:48 PM                                                Interview Preparation Plan




     AWS commands
     aws ec2 describe-availability-zones
     aws elbv2 describe-load-balancers
     aws elbv2 describe-target-health \
         --target-group-arn <TARGET_GROUP_ARN>


     aws rds describe-db-instances
     aws route53 list-hosted-zones


     Design considerations
       1. Deploy application capacity across multiple AZs.
       2. Use health-checked load balancing.
       3. Keep application servers stateless.
       4. Use Multi-AZ database deployment.
       5. Design connection draining and graceful shutdown.
       6. Use autoscaling with sufficient spare capacity.
       7. Monitor availability, latency and error rates.
       8. Test AZ failure through controlled resilience exercises.
     Principal-level explanation:
     I would design for failure rather than assume infrastructure will remain healthy. The
     architecture should tolerate an AZ failure without requiring manual intervention. I would
     validate failover time, database recovery behavior, capacity after losing an AZ, DNS behavior,
     and the impact on active connections.
     Availability must be measured from the user's perspective, not simply from whether EC2
     instances or Kubernetes nodes are running.


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 240

12/15/26, 6:48 PM                                                      Interview Preparation Plan



     End of questions 26–75.
     The next answer should continue directly with questions 76–100, covering TLS, certificate
     rotation, mTLS, WebSockets, HTTP protocols, proxy behavior and production security
     scenarios.
     You said:
                                                    Why did you stop at 75, create 10 batches 50+ each consider all
                                                    scenario based, how dns resolves is the question then flow
                                                    diagram arch diafram it's sample question like this generate
                                                    500+ question and answers
                                                    I want 500+ top level interview question with answers, secrets
                                                    encryption, pod cabaility, tls handskae, network debug
                                                    command, web scoket, protocols, what's kubeproxy how it
                                                    works, k8s architecture, what happens you create a pod,
                                                    controller, ports, terraform little bit, how to create automation
                                                    script to monitor the node and pod cpu, rbac , opa, DB high
                                                    availability, like why eks vs ecs, gateway vs ingress.. k8s secrets ,
                                                    gcp and aws networking , Ai basics question
                                                    Cover most of the scenario

     ChatGPT said:
     You're right. The previous responses stopped too early and did not deliver the complete
     interview bank you requested.
     I'll restart the numbering and structure it as 10 actual batches, 50+ questions per batch,
     for 500+ questions. The questions will be aimed at Senior, Lead and Principal DevOps/SRE
     interviews—not beginner definitions.
     I'll include the complete working explanation for important questions. For example, "How
     does DNS resolve a domain?" will include the DNS resolution flow, recursive versus
     authoritative DNS, caching, commands, packet debugging, failure scenarios and production
     design.     Batch 1 of 10 — Linux, DNS, networking, TCP/IP and TLS
       Questions 1–55



https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 241

12/15/26, 6:48 PM                                                Interview Preparation Plan



     A. DNS and name resolution
     1. A user enters https://www.example.com in a browser. Explain exactly how DNS
     resolution and the complete request work.
     Scenario: Your application is hosted behind a cloud load balancer. A user reports that the
     application is unavailable.
     DNS resolution architecture




     After DNS resolution




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 242

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Commands
     # DNS lookup
     dig www.example.com


     # Show complete answer
     dig www.example.com +noall +answer


     # Follow delegation
     dig www.example.com +trace


     # Query a particular resolver
     dig @8.8.8.8 www.example.com


     # Check OS resolution
     getent hosts www.example.com


     # Check DNS configuration
     cat /etc/resolv.conf


     # Check HTTP connection
     curl -v https://www.example.com


     Production troubleshooting:
          If dig fails, investigate DNS resolution.
          If DNS succeeds but nc fails, investigate TCP connectivity.
          If TCP succeeds but TLS fails, inspect certificates and handshake.
          If TLS succeeds but HTTP returns 502, inspect the gateway and backend.
          If HTTP returns 500, inspect application logs and dependencies.
     Senior-level answer: DNS is not simply a lookup against one server. The client uses caching
     and configured resolvers; recursive resolvers may follow referrals to root, TLD and
     authoritative nameservers. TTL controls caching. I would investigate the resolution path from
     the actual client or container experiencing the problem.
     2. What is the difference between recursive DNS, root DNS, TLD DNS and authoritative
     DNS?
     Scenario: Your DNS team reports that authoritative DNS is healthy, but customers still
     cannot resolve your application.
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 243

12/15/26, 6:48 PM                                                    Interview Preparation Plan




     Component                                       Responsibility
     Recursive resolver                              Performs lookup on behalf of client
     Root DNS                                        Directs resolver to TLD servers
     TLD DNS                                         Directs resolver to domain nameservers
     Authoritative DNS                               Provides actual records for the domain
     Commands
     dig example.com
     dig example.com +trace
     dig NS example.com
     dig @<AUTHORITATIVE_DNS_IP> example.com


     Solution: Compare authoritative responses with recursive resolver responses. Check
     delegation, DNSSEC, TTL and resolver caching.
     3. DNS resolution works on the host but fails inside a Kubernetes Pod. How do you
     troubleshoot?
     Scenario: An application Pod cannot connect to database.example.com , but the worker
     node can.

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 244

12/15/26, 6:48 PM                                                Interview Preparation Plan



     Architecture




     Commands
     kubectl get pods -n kube-system -l k8s-app=kube-dns
     kubectl get svc -n kube-system kube-dns
     kubectl logs -n kube-system -l k8s-app=kube-dns
     kubectl get configmap coredns -n kube-system -o yaml


     # Test from application Pod
     kubectl exec -it <POD> -- cat /etc/resolv.conf
     kubectl exec -it <POD> -- nslookup database.example.com
     kubectl exec -it <POD> -- nslookup kubernetes.default


     Investigate: CoreDNS health, kube-dns Service endpoints, NetworkPolicy, upstream
     resolver, node networking and Pod DNS policy.
     Senior-level answer: Host DNS and Pod DNS are different resolution paths. I would first test
     cluster-local DNS, then external DNS, and distinguish CoreDNS failure from upstream DNS or
     network connectivity failure.
     4. What happens when DNS returns NXDOMAIN?
     Scenario: Your application hostname suddenly stops resolving after a DNS change.

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 245

12/15/26, 6:48 PM                                                Interview Preparation Plan




     dig app.example.com
     dig app.example.com +noall +answer
     dig SOA example.com


     Answer: NXDOMAIN means the queried name does not exist according to the DNS
     response. Check spelling, record creation, zone delegation and negative caching.
     Senior-level consideration: Negative DNS responses can also be cached. Fixing the
     authoritative record may not immediately clear cached NXDOMAIN responses.
     5. What is DNS TTL, and how do you plan a zero-downtime DNS migration?
     Scenario: You are migrating a customer-facing service to a new load balancer IP.
     Architecture




     Commands
     dig app.example.com
     dig app.example.com +noall +answer


     Solution:
      1. Lower TTL well before migration.
      2. Deploy and test the new endpoint.
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 246

12/15/26, 6:48 PM                                                    Interview Preparation Plan



       3. Update DNS.
       4. Monitor traffic distribution and errors.
       5. Retain the old endpoint for a safe overlap period.
       6. Remove the old endpoint after validating migration completion.
     Senior-level answer: DNS TTL is not a hard upper bound on every client cache. Applications
     and resolvers may cache independently, so DNS changes should be combined with
     overlapping infrastructure and graceful connection draining.
     6. What is the difference between A, AAAA, CNAME, MX, TXT, NS, PTR and SRV records?
     Scenario: Your domain works for IPv4 but fails for IPv6, or email delivery is broken.
     dig A example.com
     dig AAAA example.com
     dig CNAME www.example.com
     dig MX example.com
     dig TXT example.com
     dig NS example.com
     dig -x 8.8.8.8
     dig SRV _service._tcp.example.com



     Record                               Use
     A                                    IPv4 address
     AAAA                                 IPv6 address
     CNAME                                Alias to another DNS name
     MX                                   Mail server
     TXT                                  Text data, SPF, verification
     NS                                   Nameservers
     PTR                                  Reverse DNS
     SRV                                  Service location and port
     Senior-level consideration: Check IPv4 and IPv6 independently. A broken AAAA record can
     cause some clients to experience failures even when IPv4 works.


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 247

12/15/26, 6:48 PM                                                Interview Preparation Plan



     7. How does Kubernetes DNS work when one Pod communicates with another Pod using
     a Service name?
     Scenario: A frontend Pod needs to communicate with payments in the production
     namespace.
     Architecture




     Commands
     kubectl get svc -n production
     kubectl get endpointslices -n production
     kubectl get pods -n production -o wide


     kubectl exec -it <FRONTEND_POD> -n production -- \
         nslookup payments.production.svc.cluster.local


     kubectl exec -it <FRONTEND_POD> -n production -- \
         curl -v http://payments.production.svc.cluster.local


     Senior-level answer: CoreDNS resolves the Service name. The Service's virtual IP and the
     cluster's service dataplane route traffic to eligible endpoints. A headless Service behaves
     differently: DNS returns endpoint addresses rather than a ClusterIP.


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 248

12/15/26, 6:48 PM                                                Interview Preparation Plan



     8. CoreDNS is running, but DNS requests intermittently fail. What do you investigate?
     Scenario: Pods intermittently report Temporary failure in name resolution .
     kubectl get pods -n kube-system -o wide
     kubectl logs -n kube-system -l k8s-app=kube-dns
     kubectl get svc,endpointslices -n kube-system
     kubectl top pods -n kube-system
     kubectl describe pod -n kube-system <COREDNS_POD>


     Investigation
         CoreDNS CPU and memory throttling.
         Replica count and availability.
         Upstream DNS latency.
         Node-local DNS cache, if deployed.
         NetworkPolicy and UDP/TCP 53 connectivity.
         DNS query volume and caching behavior.
     Solution: Scale CoreDNS where necessary, address upstream resolver problems, and tune
     resource requests and limits based on measured load.
     9. What is split-horizon DNS, and where would you use it?
     Scenario: Internal employees should resolve api.company.com to a private IP, while public
     users resolve the same name to a public endpoint.




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 249

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Answer: Split-horizon DNS provides different DNS answers based on the querying network
     or resolver.
     Use cases: Internal applications, private cloud services, hybrid networking and internal
     service discovery.
     10. How would you troubleshoot DNS latency in a production application?
     dig app.example.com
     dig +stats app.example.com
     time getent hosts app.example.com


     Investigation: DNS response time, resolver load, retransmissions, upstream availability,
     negative caching, search domains and application DNS caching.
     Senior-level answer: Measure DNS latency separately from TCP and TLS connection time. If
     DNS contributes materially to request latency, investigate caching and resolver placement
     rather than increasing application replicas.
     B. TCP/IP and network troubleshooting
     11. Explain the TCP three-way handshake. What happens if the server does not respond
     to SYN?




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 250

12/15/26, 6:48 PM                                                 Interview Preparation Plan



     Scenario: Clients report connection timeouts.
     ss -ant
     sudo tcpdump -ni any 'tcp port 443'
     nc -vz <HOST> 443


     Answer: If SYN is sent but SYN-ACK is not received, investigate server availability, firewall
     drops, routing and listening sockets. If SYN-ACK is sent but final ACK does not arrive,
     inspect the return path and client network.
     12. What is the difference between TCP and UDP? Give examples from production.
     Scenario: DNS works intermittently and video streaming has different reliability requirements
     from an API.
     TCP                                                         UDP
     Connection-oriented                                         Connectionless
     Ordered reliable byte stream                                Datagram transport
     Retransmission and congestion control                       No built-in TCP-style reliability
     HTTPS, SSH, database connections                            DNS, some streaming and real-time traffic

     # TCP test
     nc -vz <HOST> 443


     # UDP test
     nc -vzu <HOST> 53


     # Inspect both protocols
     sudo tcpdump -ni any 'tcp or udp'


     Senior-level answer: Choose based on delivery semantics, latency, congestion handling and
     application protocol. QUIC, for example, uses UDP as its underlying transport while
     implementing reliable stream behavior.
     13. Your application has thousands of TIME_WAIT connections. Is this a problem?
     Scenario: Connection creation is increasing and outbound calls sometimes fail.


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 251

12/15/26, 6:48 PM                                                Interview Preparation Plan




     ss -ant state time-wait | wc -l
     ss -s
     cat /proc/sys/net/ipv4/ip_local_port_range


     Answer: TIME_WAIT is part of normal TCP connection closure. It becomes a problem if
     excessive connection churn contributes to ephemeral-port exhaustion or resource pressure.
     Solution: Use keep-alive, connection pooling and suitable application timeouts. Avoid blindly
     changing kernel TCP settings.
     14. How do you troubleshoot TCP retransmissions?
     ss -ti
     netstat -s | grep -i retrans
     sar -n TCP,ETCP 1
     sudo tcpdump -ni any host <DESTINATION_IP>


     Scenario: API latency rises during periods of network congestion.
     Answer: Investigate packet loss, network congestion, MTU mismatch, interface drops and
     retransmission behavior. Correlate with actual application latency.
     15. What is an ephemeral port, and how does port exhaustion happen?
     Scenario: A service cannot create outbound TCP connections despite the destination being
     healthy.
     cat /proc/sys/net/ipv4/ip_local_port_range
     ss -ant
     ss -s


     Answer: Ephemeral ports are temporary source ports selected for outbound connections.
     Excessive short-lived connections, connection leaks and NAT port limitations can contribute
     to exhaustion.
     Solution: Reuse connections, configure pools, and monitor NAT connection and port usage.



https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 252

12/15/26, 6:48 PM                                                Interview Preparation Plan



     16. A server is reachable through ping but its application port is unreachable. Why?
     ping <HOST>
     nc -vz <HOST> 443
     ss -tulnp
     curl -v https://<HOST>


     Scenario: The network team confirms that the host is online, but users cannot access the
     API.
     Answer: ICMP reachability does not establish TCP application availability. Check whether the
     service is listening, whether firewall rules permit the port, and whether the load balancer and
     routing path are correct.
     17. How do you identify packet loss and distinguish real network loss from ICMP rate
     limiting?
     ping -c 100 <HOST>
     mtr -rw <HOST>
     sar -n EDEV 1
     ip -s link
     ss -ti


     Answer: Correlate packet loss with TCP retransmissions, interface drops and application
     failures. Intermediate routers may rate-limit ICMP while forwarding application traffic
     normally.
     18. What is MTU? Why do large requests fail while small requests work?
     Scenario: Small HTTP requests succeed, but large payloads hang over a VPN.
     ip link show
     ip route get <DESTINATION_IP>
     ping -M do -s 1472 <DESTINATION_IP>
     sudo tcpdump -ni any host <DESTINATION_IP>


     Architecture



https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 253

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Answer: Encapsulation reduces the effective MTU. If fragmentation or path-MTU discovery
     is broken, large packets may be dropped.
     Solution: Verify MTU across the full path and adjust interface MTU or tunnel configuration
     appropriately.
     19. Explain ARP and how you debug an ARP resolution failure.
     ip neigh
     arp -an
     sudo tcpdump -ni eth0 arp


     Scenario: Two machines in the same subnet cannot communicate.
     Answer: ARP maps an IPv4 address to a MAC address on a local network. Check ARP cache,
     VLAN, duplicate IPs, interface status and Layer-2 connectivity.
     20. How do you troubleshoot an incorrect Linux route?
     ip addr
     ip route
     ip rule
     ip route get <DESTINATION_IP>
     ip neigh


     Scenario: A server can reach its local subnet but cannot reach a remote subnet.

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 254

12/15/26, 6:48 PM                                                Interview Preparation Plan



     Answer: Inspect the interface configuration, subnet mask, default gateway, route selection
     and return route. Also check policy-based routing and firewall rules.
     21. What is the difference between NAT and PAT?
     Scenario: Private EC2 instances need internet access without accepting unsolicited inbound
     connections.




     Answer: NAT translates network addresses. PAT also translates ports, allowing multiple
     private connections to share a public address.
     AWS commands
     aws ec2 describe-nat-gateways
     aws ec2 describe-route-tables
     aws ec2 describe-subnets



     22. What is asymmetric routing? Why can it break stateful firewall connections?
     Scenario: The client request reaches the server, but the response does not reach the client.




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 255

12/15/26, 6:48 PM                                                Interview Preparation Plan




     ip route
     ip rule
     ip route get <CLIENT_IP>
     sudo tcpdump -ni any host <CLIENT_IP>


     Answer: Forward and return packets use different paths. A stateful firewall or NAT device
     may not see both directions and can reject the response.
     Solution: Correct routing symmetry where required, or design firewall and routing policies to
     support the topology.
     23. How do you debug a connection timeout to an external API?
     dig api.example.com
     ip route get <DESTINATION_IP>
     nc -vz api.example.com 443
     curl -v https://api.example.com
     openssl s_client -connect api.example.com:443 \
         -servername api.example.com


     Scenario: A Kubernetes workload cannot call a payment provider.
     Answer: Follow the path: DNS → route → security policy → NAT/proxy → TCP → TLS →
     HTTP. Identify the first failing stage.
     24. Explain forward proxy and reverse proxy with a production design.


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 256

12/15/26, 6:48 PM                                                  Interview Preparation Plan




     Answer: A forward proxy controls outbound client access. A reverse proxy receives inbound
     traffic and routes it to backend services.
     Senior-level discussion: Reverse proxies can provide TLS termination, authentication,
     routing, caching, rate limiting and load balancing. Forward proxies commonly provide egress
     policy and auditing.
     25. Explain HTTP 502, 503 and 504 with a real troubleshooting example.
     Error            Meaning                                    Typical cause
     502              Bad Gateway                                Invalid upstream response
     503              Service Unavailable                        No healthy backend or overload
     504              Gateway Timeout                            Upstream timeout

     curl -v https://app.example.com
     kubectl get pods -A
     kubectl get endpointslices -A
     kubectl logs <GATEWAY_POD> -n <NAMESPACE>


     Answer: Trace the request from load balancer to gateway to Service and backend. Do not
     treat all 5xx responses as application bugs.



https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 257

12/15/26, 6:48 PM                                                Interview Preparation Plan



     C. TLS, certificates and encryption
     26. Explain the complete TLS 1.2 and TLS 1.3 handshake.
     Scenario: Your application uses HTTPS, and the interviewer asks what happens before the
     first encrypted HTTP request.
     TLS handshake architecture




     TLS 1.3 details:
          Client sends supported TLS versions, cipher suites and key shares.
          Server selects parameters and provides its certificate.
          Client validates the certificate chain and hostname.
          Both sides derive shared session keys.
          Finished messages authenticate the handshake transcript.
          HTTP traffic is encrypted using symmetric encryption.
     TLS 1.2: Usually requires additional handshake round trips. Its handshake differs from TLS
     1.3, particularly around key exchange and authentication messages.
     Commands
     openssl s_client \
         -connect example.com:443 \
         -servername example.com \



https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 258

12/15/26, 6:48 PM                                                Interview Preparation Plan



         -tls1_3


     curl -v https://example.com


     Senior-level explanation: Asymmetric cryptography authenticates the server and supports
     key establishment. Symmetric cryptography encrypts application data efficiently. TLS 1.3
     removes obsolete algorithms and reduces handshake latency.
     27. A certificate is valid, but the browser reports a hostname mismatch. Why?
     Scenario: The certificate is issued for api.example.com , but the application is accessed
     using payments.example.com .
     openssl s_client -connect payments.example.com:443 \
         -servername payments.example.com </dev/null


     openssl x509 -in certificate.crt \
         -noout -subject -ext subjectAltName


     Answer: The requested hostname must match a Subject Alternative Name (SAN) in the
     certificate. A valid date and trusted issuer do not compensate for a hostname mismatch.
     Solution: Issue or configure a certificate covering the actual hostname.
     28. How do you troubleshoot an expired certificate in production?
     Scenario: An API suddenly starts returning TLS errors.
     echo | openssl s_client \
         -connect api.example.com:443 \
         -servername api.example.com 2>/dev/null \
         | openssl x509 -noout -dates -issuer -subject


     Solution:
      1. Identify the certificate and where it is terminated.
      2. Check expiry and chain.
      3. Renew the certificate.
      4. Update the load balancer, Ingress or secret.
      5. Reload or roll out the service safely.
      6. Validate from an external client.

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 259

12/15/26, 6:48 PM                                                Interview Preparation Plan



     Senior-level consideration: Certificate rotation should be automated, monitored and tested
     before expiry. A renewed certificate in a secret does not guarantee that every proxy has
     reloaded it.
     29. What is mutual TLS (mTLS), and when would you use it?
     Scenario: A payment service must authenticate both the calling service and the receiving
     service.




     Answer: Normal TLS authenticates the server to the client. mTLS additionally authenticates
     the client to the server.
     Use cases: Service-to-service communication, zero-trust architectures, regulated APIs and
     workload identity.
     Senior-level discussion: Certificate issuance, identity mapping, trust bundles, rotation,
     revocation strategy and authorization must all be designed. mTLS does not automatically
     authorize every authenticated service to access every endpoint.
     30. What is the difference between a public CA certificate and a self-signed certificate?
     Scenario: Internal services communicate over HTTPS, but browsers do not trust their
     certificates.
     Answer:
          Public CA certificates chain to publicly trusted certificate authorities.
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 260

12/15/26, 6:48 PM                                                Interview Preparation Plan



        Self-signed certificates are signed by their own key.
        Internal PKI certificates can be trusted when clients are configured with the
        organization's CA.
     Commands
     openssl x509 -in certificate.crt -noout -issuer -subject
     openssl verify -CAfile ca.crt certificate.crt


     Senior-level answer: Self-signed certificates can be appropriate in controlled environments
     if trust distribution and rotation are managed. They should not be deployed without a reliable
     trust-management process.
     31. Explain certificate chain validation.
     Scenario: A certificate is valid, but OpenSSL reports unable to get local issuer
     certificate .




     openssl s_client -connect example.com:443 \
         -servername example.com -showcerts


     openssl verify -CAfile root-ca.crt \
         -untrusted intermediate.crt server.crt




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 261

12/15/26, 6:48 PM                                                Interview Preparation Plan



     Answer: The client verifies a chain from the server certificate through intermediate
     certificates to a trusted root.
     Solution: Configure the server to present the required intermediate certificates and ensure
     the client trust store contains the appropriate trusted root.
     32. How would you rotate TLS certificates without downtime in Kubernetes?
     Architecture




     Commands
     kubectl get secret -n production
     kubectl describe secret app-tls -n production


     kubectl create secret tls app-tls \
         --cert=tls.crt \
         --key=tls.key \
         -n production \
         --dry-run=client -o yaml | kubectl apply -f -


     kubectl get secret app-tls -n production


     Solution: Use a certificate manager or controlled renewal workflow. Confirm that the Ingress
     controller watches and reloads updated secrets. Test the served certificate externally.

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 262

12/15/26, 6:48 PM                                                Interview Preparation Plan




     openssl s_client -connect app.example.com:443 \
         -servername app.example.com </dev/null


     Senior-level consideration: Certificate renewal and certificate activation are separate
     operations. Verify that the data plane is serving the new certificate, not merely that the
     Kubernetes Secret was updated.
     33. What is SNI? Why is it important for load balancers and Ingress?
     Scenario: Multiple HTTPS domains share one IP address.
     Answer: Server Name Indication is a TLS extension that allows the client to indicate the
     hostname during the handshake, helping the server select the correct certificate.
     openssl s_client -connect 10.0.1.10:443 \
         -servername app.example.com


     Architecture




     34. What is the difference between TLS termination, passthrough and re-encryption?
     Scenario: Your security team wants encryption from the client to the application.


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 263

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Three patterns:
          Termination: TLS ends at the load balancer; backend may use HTTP.
          Passthrough: TLS is forwarded without being terminated at the intermediary.
          Re-encryption: TLS terminates at the proxy and a new TLS connection is established to
          the backend.
     Senior-level answer: Select based on trust boundaries, compliance, certificate
     management, observability and performance. TLS termination at the edge does not mean
     traffic is encrypted end-to-end.
     35. A Java application fails with PKIX path building failed . How do you debug?
     Scenario: A Java microservice cannot connect to an external HTTPS API.
     openssl s_client -connect api.example.com:443 \
         -servername api.example.com -showcerts


     keytool -list -keystore truststore.jks


     Answer: Java cannot build a trusted certificate path using its configured trust store.
     Solution: Check the certificate chain, Java trust store, intermediate CA, hostname and
     truststore configuration. Do not disable certificate validation as a production workaround.



https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 264

12/15/26, 6:48 PM                                                       Interview Preparation Plan



     D. HTTP, WebSockets and application protocols
     36. What is the difference between HTTP/1.1, HTTP/2 and HTTP/3?
     Protocol                Transport                           Key feature
     HTTP/1.1                TCP                                 Persistent connections
     HTTP/2                  TCP                                 Multiplexed streams
     HTTP/3                  QUIC over UDP                       Stream-level transport independence

     curl -I --http1.1 https://example.com
     curl -I --http2 https://example.com
     curl -I --http3 https://example.com


     Senior-level answer: HTTP/2 multiplexes multiple streams over one TCP connection, so TCP
     packet loss can delay all streams on that connection. HTTP/3 uses QUIC and avoids that
     particular transport-level head-of-line blocking.
     37. What is a WebSocket, and how is it different from HTTP polling?
     Scenario: You are designing a live trading dashboard that needs real-time price updates.
     Architecture




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 265

12/15/26, 6:48 PM                                                Interview Preparation Plan



     Answer: WebSocket begins with an HTTP handshake and upgrades to a persistent,
     bidirectional connection. Polling repeatedly requests updates, while WebSockets allow either
     side to send data when needed.
     Production concerns:
          Connection limits.
          Heartbeats and idle timeouts.
          Reconnection and exponential backoff.
          Load balancer support.
          Authentication and authorization.
          Message ordering and backpressure.
     38. WebSocket connections work locally but fail behind an AWS ALB. How do you
     troubleshoot?
     Scenario: Browser WebSocket connections close after deployment.
     Commands
     curl -i \
         -H "Connection: Upgrade" \
         -H "Upgrade: websocket" \
         -H "Sec-WebSocket-Version: 13" \
         -H "Sec-WebSocket-Key: dGhlIHNhbXBsZSBub25jZQ==" \
         https://app.example.com/socket


     Check:
     aws elbv2 describe-load-balancers
     aws elbv2 describe-target-groups
     aws elbv2 describe-target-health \
         --target-group-arn <TARGET_GROUP_ARN>


     Investigation:
         Does the proxy support HTTP Upgrade?
         Are idle timeouts too short?
         Does the backend accept WebSocket upgrades?
         Is TLS termination correct?
         Are sticky sessions required by the application?
         Are connection limits being exceeded?
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 266

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Senior-level answer: WebSockets are long-lived connections. I would design for reconnects,
     graceful draining, heartbeat messages and load-balancer timeout compatibility.
     39. What happens during an HTTP WebSocket Upgrade handshake?
     Scenario: A WebSocket endpoint returns HTTP 400 instead of 101.
     Expected request:
     GET /socket HTTP/1.1
     Host: example.com
     Upgrade: websocket
     Connection: Upgrade
     Sec-WebSocket-Version: 13
     Sec-WebSocket-Key: <BASE64_KEY>


     Expected successful response:
     HTTP/1.1 101 Switching Protocols
     Upgrade: websocket
     Connection: Upgrade
     Sec-WebSocket-Accept: <SERVER_RESPONSE>


     Answer: The server validates the upgrade request and switches the connection to
     WebSocket framing. HTTP 400 often indicates missing or malformed handshake headers,
     authentication issues or proxy configuration problems.
     40. Your WebSocket clients disconnect every 60 seconds. What do you investigate?
     Scenario: A dashboard stops receiving live updates after one minute.
     Investigation:
         Load balancer idle timeout.
         Proxy idle timeout.
         WebSocket ping/pong behavior.
         NAT connection expiry.
         Application event-loop stalls.
         Network interruption.
     Design

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 267

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Senior-level answer: I would implement heartbeats, client reconnection with exponential
     backoff and server-side connection cleanup. I would not depend solely on the load balancer
     to keep an idle connection alive.
     41. What is the difference between REST, gRPC and GraphQL?
     Scenario: You are designing communication between 50 microservices.
     REST                        gRPC                                                         GraphQL
     Resource-oriented HTTP APIs RPC-based                                                    Client-selected data queries
     Commonly JSON               Protocol Buffers                                             Commonly JSON responses
     Easy browser integration    Strong service-to-service performance                        Flexible client queries
     Broad interoperability      Streaming support                                            Flexible data aggregation
     Commands
     curl -v https://api.example.com/users
     grpcurl -plaintext <HOST>:50051 list


     Senior-level answer: REST is a strong default for public resource-oriented APIs, gRPC is
     useful for strongly typed internal service communication and streaming, while GraphQL can
     help clients request flexible aggregated data. Selection should consider compatibility,
     observability, latency and operational complexity.
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 268

12/15/26, 6:48 PM                                                Interview Preparation Plan




     42. An API returns 429 errors. How do you troubleshoot?
     Scenario: A partner API is rate-limiting your application.
     curl -i https://api.example.com/resource


     # Inspect rate-limit response headers
     curl -sSI https://api.example.com/resource


     Answer: HTTP 429 means the server is rate-limiting requests.
     Solution:
         Respect Retry-After .
         Apply exponential backoff with jitter.
         Implement client-side rate limits.
         Use bounded queues.
         Avoid retry storms.
         Request higher quotas if justified.
     Senior-level explanation: Retries must be bounded and aware of request idempotency.
     Uncontrolled retries can amplify an outage.
     43. How do you design API rate limiting across multiple Kubernetes replicas?
     Scenario: 20 application replicas must enforce a shared customer quota.
     Architecture




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 269

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Approaches:
        Token bucket.
        Leaky bucket.
        Fixed window.
        Sliding window.
        Distributed quota service.
     Example Redis commands
     redis-cli INCR customer:123:requests
     redis-cli EXPIRE customer:123:requests 60
     redis-cli TTL customer:123:requests


     Senior-level answer: Per-pod counters are not sufficient for a global quota because traffic
     can reach different replicas. Use a shared atomic mechanism or a gateway rate-limiting
     service, with clear failure behavior when the quota store is unavailable.
     44. What is HTTP keep-alive, and why is it important?
     Scenario: Your API creates a new TCP connection for every request, increasing latency.
     curl -v https://example.com


     Answer: HTTP persistent connections allow multiple requests to reuse a connection rather
     than performing a new TCP handshake each time.
     Benefits: Lower connection overhead, reduced latency and less connection churn.
     Senior-level consideration: Configure idle timeouts consistently across client, proxy and
     backend. A client should handle stale pooled connections gracefully.
     45. How do you troubleshoot a slow HTTP API?
     curl -s -o /dev/null \
         -w 'DNS=%{time_namelookup}\nTCP=%{time_connect}\nTLS=%
     {time_appconnect}\nTTFB=%{time_starttransfer}\nTOTAL=%{time_total}\n' \
         https://api.example.com



https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 270

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Architecture

## Original PDF page 271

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

## Original PDF page 272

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

## Original PDF page 273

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

## Original PDF page 274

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

## Original PDF page 275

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

## Original PDF page 276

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

## Original PDF page 277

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

