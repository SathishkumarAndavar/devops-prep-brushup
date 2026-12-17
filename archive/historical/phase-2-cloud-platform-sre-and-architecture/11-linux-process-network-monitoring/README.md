# Linux, Processes, Networking, and Monitoring

**Source:** Interview Preparation Plan.pdf, pages 479-518. Original numbering, answers, code, commands and ordering are retained. The supplied edition and its visual links are documented in the companion section below.

**Study companion:** Use the [observability/SRE guide](../../read.html?path=guides/07-observability-sre.md) and [hands-on diagnosis drills](../../read.html?path=guides/12-labs-and-runbooks.md) to practice evidence ordering.

## Visual companion

> These images come from the supplied 775-page PDF. Their physical page numbers are separate from the historical 922-page edition cited in the source note above. See the [complete visual index](../../read.html?path=resources/source-materials/visuals/README.md) and the [editable supplemental flows](../../read.html?path=resources/diagrams/README.md).

### DNS and TLS request flow — supplied PDF page 9

![DNS and TLS request flow, extracted from supplied PDF physical page 9](../../resources/source-materials/visuals/dns-tls-request-flow-p09.jpg)

**Review:** Follow cache lookup, recursive resolution, TCP establishment, TLS negotiation, and the HTTPS request.

### Observability dashboard architecture — supplied PDF page 13

![Observability dashboard architecture, extracted from supplied PDF physical page 13](../../resources/source-materials/visuals/observability-dashboard-p13.jpg)

**Review:** Trace collection, storage, query, and dashboard paths; check signal ownership and retention.

### TLS handshake sequence — supplied PDF page 46

![TLS handshake sequence, extracted from supplied PDF physical page 46](../../resources/source-materials/visuals/tls-handshake-sequence-p46.jpg)

**Review:** Review certificate validation, negotiated keys, trust roots, and when application data can safely flow.


## Original PDF page 479

12/15/26, 6:48 PM                                                Interview Preparation Plan



     networking and designing reliable systems.
     A. Linux architecture and process management
     276. Explain Linux architecture from application to hardware.
     Scenario: A Java application running on an EC2 instance becomes slow. You need to
     understand where the application interacts with the operating system.
     Architecture




     Explanation:
         User space: Applications, libraries, shells and runtimes.
         System call interface: Boundary through which processes request kernel services.
         Kernel space: Process scheduling, virtual memory, networking, filesystems and drivers.
         Hardware: CPU, RAM, disks and network devices.
     Commands
     uname -a
     uname -r
     lscpu
     free -h
     lsblk
     lsmod



https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 480

12/15/26, 6:48 PM                                                    Interview Preparation Plan




     Senior-level answer: When troubleshooting, I identify the affected layer first. Application
     latency may come from CPU scheduling, memory pressure, disk I/O, network congestion or
     kernel-level resource constraints.
     277. What is the difference between user space and kernel space?
     Scenario: An application tries to access a disk directly and receives a permission error.
     Answer:
     User space                                                  Kernel space
     Runs application code                                       Runs operating-system kernel code
     Restricted hardware access                                  Controls hardware resources
     Uses system calls                                           Implements system-call services
     Application crash generally isolated                        Kernel failures can affect the whole system
     Example
     strace -c ls /tmp


     This shows system-call statistics for the command.
     Senior-level answer: User applications use system calls to request services such as file
     access, process creation and networking. The kernel validates requests and performs
     privileged operations.
     278. Explain Linux process lifecycle.
     Scenario: A service starts successfully, forks child processes and later becomes
     unresponsive.
     Architecture




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 481

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Commands
     ps -ef
     ps aux
     top
     pstree -p


     Answer: Processes transition between runnable, running, sleeping, stopped and terminated
     states. A zombie is an exited process whose parent has not yet collected its exit status.
     Senior-level answer: I would inspect process state, parent-child relationships, wait behavior,
     open file descriptors and resource usage before deciding whether to restart a service.
     279. What is the difference between a process and a thread?
     Scenario: A Java application has 500 threads and high CPU utilization.
     Answer:
     Process                                                       Thread
     Has its own virtual address space                             Shares process address space
     Has process-level resources                                   Shares many process resources
     More expensive to create                                      Generally cheaper to create
     Isolated from other processes                                 Can affect sibling threads
     Commands
     ps -eLf
     top -H -p <PID>
     cat /proc/<PID>/status


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 482

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Senior-level answer: Threads improve concurrency within a process but introduce
     synchronization and contention issues. I would investigate thread count, CPU utilization per
     thread, lock contention and thread-pool configuration.
     280. Explain fork() , exec() and wait() in Linux.
     Scenario: A shell executes a command such as ls -l .
     Flow




     Answer:
               : Creates a child process.
             fork()
        exec() : Replaces the current process image with another program.
        wait() : Collects child process termination status.

     Commands
     strace -f -e trace=process bash -c 'ls -l'


     Senior-level answer: This model explains shell command execution, process trees, zombie
     processes and why parent processes must reap their children.


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 483

12/15/26, 6:48 PM                                                Interview Preparation Plan



     281. What is a zombie process? How do you troubleshoot it?
     Scenario: Your production server has hundreds of zombie processes.
     Answer: A zombie is a process that has terminated but whose parent has not collected its
     exit status.
     Identify
     ps -eo pid,ppid,stat,cmd | awk '$3 ~ /Z/'


     Find the parent:
     ps -o pid,ppid,stat,cmd -p <ZOMBIE_PID>
     ps -fp <PPID>


     Resolution:
         Fix the parent application's child-reaping logic.
         Restart or repair the parent if necessary.
         Do not repeatedly attempt to kill the zombie itself; it has already exited.
     Senior-level answer: I would find why the parent is not calling wait() or an equivalent
     mechanism. Killing the zombie PID does not solve the underlying problem.
     282. What is an orphan process?
     Scenario: A parent process terminates while its child continues running.
     Answer: An orphan is a process whose original parent has exited. It is adopted by the
     system's designated reaper, typically PID 1 or another configured subreaper.
     Commands
     ps -eo pid,ppid,cmd --forest
     pstree -p


     Senior-level answer: Orphan processes are not automatically problematic. I would
     investigate whether they are expected background workers or indicate incorrect process
     supervision.

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 484

12/15/26, 6:48 PM                                                Interview Preparation Plan



     283. Explain Linux signals: SIGTERM, SIGKILL, SIGHUP and SIGSTOP.
     Scenario: A production service does not stop during a deployment.
     Signal                  Meaning
     SIGTERM                 Requests graceful termination
     SIGKILL                 Forces termination; cannot be caught or ignored
     SIGHUP                  Historically terminal hangup; often used to reload daemons
     SIGSTOP                 Stops process execution
     SIGCONT                 Resumes stopped process
     Commands
     kill -TERM <PID>
     kill -HUP <PID>
     kill -STOP <PID>
     kill -CONT <PID>
     kill -KILL <PID>


     Senior-level answer: I would use SIGTERM first to allow cleanup and graceful shutdown.
     SIGKILL is a last resort because it prevents the application from handling shutdown and
     releasing resources cleanly.
     284. What happens when you run kill -9 ?
     Scenario: A process is stuck and does not respond to SIGTERM.
     Answer: kill -9 sends SIGKILL. The kernel terminates the process without giving it an
     opportunity to execute signal handlers or perform graceful cleanup.
     Commands
     kill -TERM <PID>
     sleep 10
     ps -p <PID>
     kill -KILL <PID>


     Important: A process in uninterruptible sleep ( D state) may not disappear immediately, even
     after SIGKILL, until the kernel operation completes.
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 485

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Senior-level answer: I would inspect why the process is stuck before forcing termination.
     For example, blocked disk or NFS I/O may be the real issue.
     285. What is a file descriptor? Why can an application run out of file
     descriptors?
     Scenario: An application starts returning Too many open files .
     Answer: A file descriptor is a per-process integer handle representing an open file, socket,
     pipe or similar resource.
     Commands
     ulimit -n
     cat /proc/<PID>/limits
     ls /proc/<PID>/fd | wc -l
     lsof -p <PID>


     Inspect open descriptors
     lsof -p <PID> | head


     Senior-level answer: Common causes include connection leaks, unclosed files, excessive
     sockets and too many concurrent connections. I would identify the descriptor type before
     increasing limits.
     286. How do you troubleshoot Too many open files ?
     Scenario: A microservice experiences connection failures after several hours.
     Investigation
     ulimit -n
     cat /proc/<PID>/limits
     ls /proc/<PID>/fd | wc -l
     lsof -p <PID>


     Check system limits


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 486

12/15/26, 6:48 PM                                                Interview Preparation Plan




     cat /proc/sys/fs/file-max
     cat /proc/sys/fs/file-nr


     Temporary limit example
     ulimit -n 65535


     For a systemd service:
     [Service]
     LimitNOFILE=65535


     Senior-level answer: Raising the limit can provide temporary headroom, but I would first
     look for descriptor leaks, unbounded connection pools and missing socket cleanup. I would
     also check both process and system-wide limits.
     287. What is the difference between ulimit and kernel resource limits?
     Scenario: A service has a high configured file-descriptor limit but still cannot create more
     files.
     Answer:
            ulimit displays or changes resource limits for the current shell and its child processes.
          Kernel-wide limits control system-level resources.
          Service managers such as systemd may impose separate per-service limits.
     Commands
     ulimit -a
     cat /proc/sys/fs/file-max
     cat /proc/sys/fs/nr_open
     systemctl show <SERVICE> -p LimitNOFILE


     Senior-level answer: I would check the effective limit of the actual process, not just the
     interactive shell. A systemd service may have different limits from the administrator's
     terminal.


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 487

12/15/26, 6:48 PM                                                Interview Preparation Plan



     288. What is the difference between soft and hard limits?
     Scenario: An application needs a higher open-file limit.
     Answer:
        Soft limit: Current enforced limit for a process.
        Hard limit: Maximum soft limit that an unprivileged process can raise to.
     Commands
     ulimit -Sn
     ulimit -Hn
     ulimit -Sn 8192


     Senior-level answer: The soft limit can be increased up to the hard limit, subject to
     permissions. I would set persistent service limits through the appropriate system
     configuration rather than relying on an interactive shell.
     289. How do you troubleshoot a high CPU process in Linux?
     Scenario: An EC2 instance has 95% CPU utilization and production API latency is increasing.
     Investigation
     top
     htop
     ps aux --sort=-%cpu | head
     pidstat -u 1
     mpstat -P ALL 1


     Identify threads:
     top -H -p <PID>


     Troubleshooting flow




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 488

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Senior-level answer: I would distinguish application CPU consumption from system CPU and
     I/O wait. Then I would profile the process and correlate the spike with traffic, deployment
     changes, garbage collection or background jobs.
     290. What is the difference between load average and CPU utilization?
     Scenario: Linux load average is 20, but CPU utilization appears to be only 30%.
     Answer:
        CPU utilization measures CPU time usage.
        Load average represents the average number of tasks that are runnable or in
        uninterruptible sleep over time.
        It is not a direct CPU utilization percentage.
     Commands
     uptime
     top
     cat /proc/loadavg


     Example: A high load average with low CPU usage can indicate many tasks blocked on disk
     or other uninterruptible operations.
     Senior-level answer: I would correlate load average with CPU count, run queue length, I/O
     wait and blocked processes. On a 64-core machine, a load average of 20 has a different
     implication than on a 2-core machine.
     291. What is the difference between user CPU, system CPU, idle and I/O wait?
     Scenario: A database server shows high system CPU and I/O wait.
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 489

12/15/26, 6:48 PM                                                 Interview Preparation Plan



     Answer:
     Metric                          Meaning
     User CPU                        Time spent executing application code
     System CPU                      Time spent executing kernel code
     Idle                            CPU time not doing useful work
     I/O wait                        CPU idle time while I/O operations are outstanding
     Commands
     mpstat -P ALL 1
     vmstat 1
     iostat -xz 1


     Senior-level answer: High system CPU can indicate syscall, networking or kernel overhead.
     High I/O wait points toward storage latency or I/O contention. I would use per-device metrics
     and application-level profiling to isolate the bottleneck.
     292. Explain context switching. Why can excessive context switching hurt
     performance?
     Scenario: A server has thousands of threads and poor request latency despite moderate
     CPU utilization.
     Answer: A context switch occurs when the CPU switches execution from one task or thread
     to another.
     Causes:
          Excessive thread count.
          Too many runnable processes.
          Lock contention.
          Frequent blocking and wakeups.
          Small work units with high scheduling overhead.
     Commands
     vmstat 1
     pidstat -w 1



https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 490

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Senior-level answer: Context switching is necessary, but excessive switching adds overhead
     and can hurt cache locality. I would investigate thread pools, concurrency limits, lock
     contention and workload design.
     293. What is the difference between nice and renice ?
     Scenario: A background backup job is starving an important production service.
     Answer:
         nice starts a process with a scheduling priority adjustment.
         renice changes the nice value of an existing process.

     Commands
     nice -n 10 ./backup.sh
     renice -n 15 -p <PID>
     ps -o pid,ni,cmd -p <PID>


     Senior-level answer: Nice values influence CPU scheduling priority for normal scheduling
     policies. I would use them for workload prioritization, but not as a substitute for resource
     isolation or capacity planning.
     294. Explain Linux memory management and virtual memory.
     Scenario: A server has 32 GB RAM but an application reports memory allocation failures.
     Architecture




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 491

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Answer:
        Each process has a virtual address space.
        Page tables map virtual pages to physical pages.
        The kernel manages physical memory allocation.
        Page cache uses memory to improve filesystem performance.
        Swap can hold memory pages outside physical RAM.
        The OOM killer may terminate processes when memory cannot be reclaimed sufficiently.
     Commands
     free -h
     vmstat 1
     cat /proc/meminfo
     pmap -x <PID>


     Senior-level answer: Linux memory usage cannot be understood by looking only at the
     free column. I would examine available memory, cache, swap, process RSS, memory
     pressure and OOM events.
     295. What is the difference between RSS, VSZ and PSS?
     Scenario: A Java process shows 10 GB virtual memory usage, but the server has only 16 GB
     RAM.
     Answer:
     Metric                  Meaning
     VSZ                     Total virtual address space
     RSS                     Resident memory currently in physical RAM
     PSS                     Proportional share of shared memory
     Commands
     ps -o pid,rss,vsz,cmd -p <PID>
     cat /proc/<PID>/status
     cat /proc/<PID>/smaps_rollup



https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 492

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Senior-level answer: VSZ can include reserved address space that is not physically
     allocated. RSS includes shared pages in each process's reported total, which can lead to
     double-counting. PSS apportions shared pages across processes and is useful for memory
     attribution.
     296. What is swap? Should production Linux servers use swap?
     Scenario: A production application server experiences memory pressure.
     Answer: Swap is disk-backed storage used to hold memory pages that are not currently
     resident in RAM.
     Commands
     free -h
     swapon --show
     vmstat 1
     cat /proc/sys/vm/swappiness


     Trade-offs:
         Swap can provide additional memory headroom.
         Disk access is significantly slower than RAM.
         Excessive swapping can cause severe latency.
         Some latency-sensitive workloads deliberately disable swap.
         Kubernetes node swap behavior depends on Kubernetes version and configuration.
     Senior-level answer: I would decide based on workload and platform requirements. I would
     monitor swap-in/swap-out activity, memory pressure and latency rather than assume that
     swap being enabled is inherently good or bad.
     297. What is the Linux OOM killer? How does it select a process?
     Scenario: A production service suddenly disappears, and system logs report an out-of-
     memory event.
     Answer: The kernel's OOM killer terminates processes when memory allocation cannot be
     satisfied after reclaim attempts. It considers factors such as memory usage and process
     OOM adjustment scores.
     Commands

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 493

12/15/26, 6:48 PM                                                Interview Preparation Plan




     dmesg -T | grep -i -E 'oom|out of memory|killed process'
     journalctl -k | grep -i oom
     cat /proc/<PID>/oom_score
     cat /proc/<PID>/oom_score_adj


     Troubleshooting:
       1. Identify the killed PID and process.
       2. Check memory usage before the incident.
       3. Inspect kernel logs.
       4. Check whether the workload exceeded its memory limit.
       5. Identify leaks or excessive concurrency.
       6. Add capacity or correct application memory behavior.
     Senior-level answer: I would distinguish a host-level OOM from a cgroup or container
     memory-limit OOM. They have different failure scopes and require different remediation.
     298. What is the difference between free , available and buff/cache ?
     Scenario: A server shows only 500 MB free memory, and an alert says memory is nearly
     exhausted.
     Command
     free -h


     Explanation:
          free : Memory currently unused.
          available : Kernel estimate of memory available for new workloads without significant
         swapping.
          buff/cache : Memory used for buffers and filesystem cache, which can often be
         reclaimed.
     Senior-level answer: I would use available rather than free alone to assess memory
     pressure. Linux intentionally uses otherwise idle memory for caching.
     299. What is a memory leak? How do you investigate one?
     Scenario: A service starts at 500 MB RSS and gradually reaches 8 GB over two days.
     Investigation
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 494

12/15/26, 6:48 PM                                                Interview Preparation Plan




     ps -o pid,rss,vsz,cmd -p <PID>
     watch -n 5 'grep -E "VmRSS|VmSize" /proc/<PID>/status'
     pmap -x <PID>


     For a Java process:
     jcmd <PID> GC.heap_info
     jcmd <PID> GC.class_histogram


     Investigation process:
       1. Establish memory baseline.
       2. Monitor RSS and heap usage over time.
       3. Capture heap dumps or profiles safely.
       4. Identify retained objects and allocation patterns.
       5. Fix object lifecycle or caching behavior.
       6. Validate with a sustained load test.
     Senior-level answer: Increasing memory limits can temporarily reduce incidents, but I would
     identify whether the leak is in the application heap, native memory, thread stacks, direct
     buffers or a native library.
     300. Explain Linux cgroups. How are they used by containers?
     Scenario: A container must be restricted to two CPU cores and 2 GB memory.
     Answer: Control groups (cgroups) organize processes and control resource usage, including
     CPU, memory, I/O and process counts.
     Architecture




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 495

12/15/26, 6:48 PM                                                   Interview Preparation Plan




     Commands
     cat /proc/<PID>/cgroup
     mount | grep cgroup
     systemd-cgls

     For cgroup v2:
     cat /sys/fs/cgroup/cgroup.controllers


     Senior-level answer: Container runtimes use cgroups to enforce resource limits and account
     for usage. Kubernetes CPU and memory requests and limits are implemented through
     scheduler decisions and node-level resource controls, including cgroups.
     301. Explain namespaces in Linux. How do containers use them?
     Scenario: Two containers run on the same Linux host but must have isolated process and
     network views.
     Answer: Linux namespaces isolate views of system resources.
     Namespace                                     Isolates
     PID                                           Process IDs
     NET                                           Network stack
     MNT                                           Mount points
     UTS                                           Hostname and domain name
     IPC                                           Inter-process communication
     USER                                          User and group IDs
     CGROUP                                        Cgroup hierarchy view
     Commands
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 496

12/15/26, 6:48 PM                                                Interview Preparation Plan




     lsns
     ls -l /proc/<PID>/ns/
     readlink /proc/<PID>/ns/net


     Senior-level answer: Namespaces provide isolation, while cgroups provide resource
     accounting and limits. Containers combine these with capabilities, seccomp and filesystem
     isolation. Containers are not equivalent to virtual machines.
     302. How do you troubleshoot a container that is consuming too much memory?
     Scenario: A Kubernetes Pod repeatedly restarts with OOMKilled .
     Commands
     kubectl describe pod <POD> -n production
     kubectl top pod <POD> -n production --containers
     kubectl get pod <POD> -n production -o yaml


     Node-level investigation:
     free -h
     dmesg -T | grep -i oom
     cat /sys/fs/cgroup/memory.current
     cat /sys/fs/cgroup/memory.max


     Troubleshooting flow




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 497

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Senior-level answer: I would distinguish a container hitting its own memory limit from node-
     wide memory pressure. Then I would investigate application memory behavior, traffic, cache
     size, JVM settings and native allocations.
     303. What is the difference between CPU requests and CPU limits in
     Kubernetes?
     Scenario: An application needs guaranteed scheduling capacity but should not consume
     unlimited CPU.
     Example
     resources:
         requests:
             cpu: "500m"
             memory: "512Mi"
         limits:
             cpu: "2"
             memory: "2Gi"


     Answer:
        Request: Used primarily by the scheduler for resource placement and influences CPU
        shares under contention.
        Limit: Enforced maximum resource usage; CPU limits generally use throttling.
     Commands
     kubectl describe pod <POD>
     kubectl top pod <POD>
     kubectl get pod <POD> -o yaml


     Senior-level answer: CPU throttling can increase application latency even when node-level
     CPU utilization appears moderate. I would examine throttling metrics and workload latency
     before setting aggressive CPU limits.


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 498

12/15/26, 6:48 PM                                                Interview Preparation Plan



     304. What is the difference between CPU throttling and CPU saturation?
     Scenario: An application reports high request latency, but the node has 40% CPU utilization.
     Answer:
        CPU saturation: Available CPU capacity is insufficient for runnable workload demand.
        CPU throttling: A container is restricted by its configured CPU quota.
     Commands
     kubectl top pod -n production
     kubectl describe pod <POD>


     Prometheus metric examples:
     rate(container_cpu_cfs_throttled_periods_total[5m])
     /
     rate(container_cpu_cfs_periods_total[5m])



     rate(container_cpu_usage_seconds_total[5m])


     Senior-level answer: I would correlate throttling ratio, CPU usage, request latency and node
     saturation. Increasing the container CPU limit may help if the quota is the bottleneck, but it
     will not solve a genuinely overloaded node.

     B. Filesystems, disks and storage troubleshooting
     305. Explain Linux filesystem architecture.
     Scenario: An application writes a file, but the file is not visible where expected.
     Architecture




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 499

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Answer:
        VFS provides a common interface for filesystems.
        Filesystem implementations manage files and directories.
        Page cache improves file access performance.
        Block layer manages block I/O requests.
        Storage drivers communicate with devices.
     Commands
     lsblk -f
     df -hT
     mount
     findmnt


     Senior-level answer: I would inspect the mount namespace, filesystem type, mount options
     and storage device before assuming the file is missing.
     306. What is the difference between a file, inode and directory entry?
     Scenario: df shows disk space available, but a file creation operation fails.
     Answer:
        File: Data and metadata represented by a filesystem object.
        Inode: Stores file metadata and references to data blocks.
        Directory entry: Maps a filename to an inode.
     Commands
     ls -li
     stat <FILE>
     df -i


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 500

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Senior-level answer: Inode exhaustion can prevent file creation even when disk space
     remains available. I would check both capacity and inode usage.
     307. What is the difference between df and du ?
     Scenario: df -h reports 95% disk usage, but du -sh /var shows much less usage.
     Answer:
      df                                                                  du

     Reports filesystem-level space usage                                Calculates directory/file usage
     Includes filesystem accounting                                      Traverses visible files
     Shows mount-level capacity                                          Shows selected path usage
     Commands
     df -hT
     du -sh /var/*
     du -xhd1 /var


     Senior-level answer: A common cause is deleted files still held open by processes. The
     filesystem cannot reclaim their space until the final open descriptor is closed.
     308. How do you find deleted files that are still consuming disk space?
     Scenario: A log file was deleted, but the disk remains full.
     Commands
     lsof +L1


     Find the process holding the file:
     lsof -p <PID> | grep deleted


     Resolution:
        Identify the owning process.

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 501

12/15/26, 6:48 PM                                                Interview Preparation Plan



         Determine whether it can safely reopen or rotate the file.
         Restart or signal the process according to its logging behavior.
         Verify filesystem space is recovered.
     Senior-level answer: I would avoid killing the process immediately. A database or application
     may hold important open files. I would use its supported log-reopen mechanism where
     possible.
     309. How do you troubleshoot a full root filesystem?
     Scenario: A production Linux instance cannot start services because / is 100% full.
     Commands
     df -hT
     du -xhd1 /
     du -xhd1 /var
     lsof +L1


     Inspect common locations:
     du -sh /var/log/*
     du -sh /var/cache/*
     journalctl --disk-usage


     Safe remediation:
           Identify the largest files and directories.
           Rotate or compress logs.
           Clean package caches according to OS policy.
           Remove only confirmed disposable files.
           Expand the filesystem if required.
     Senior-level answer: I would first identify the consuming filesystem and its owner. I would
     not blindly run rm -rf /var/log/* , because active logs and operational evidence may be
     lost.
     310. Explain hard links and soft links.
     Scenario: You need to understand why deleting a file does not remove the underlying data
     immediately.

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 502

12/15/26, 6:48 PM                                                Interview Preparation Plan



     Answer:
     Hard link                                                                          Soft link
     References the same inode                                                          Stores a path reference
     Usually cannot cross filesystems                                                   Can cross filesystems
     Survives deletion of another hard-link name                                        Can become dangling
     Cannot normally link directories                                                   Can link directories
     Commands
     ln original.txt hardlink.txt
     ln -s original.txt symlink.txt


     ls -li
     readlink symlink.txt


     Senior-level answer: A file's data remains accessible through a hard link until its link count
     reaches zero and no process holds it open. A symbolic link depends on its target path.
     311. What is the difference between ext4 and XFS?
     Scenario: You need to choose a filesystem for a large Linux data volume.
     Answer:
     ext4                                                               XFS
     Mature general-purpose filesystem                                  Designed for scalability and parallel I/O
     Supports online growth                                             Supports online growth
     Supports shrinking in appropriate offline workflows                Does not support shrinking
     Common default on many distributions                               Common in enterprise Linux environments
     Commands
     lsblk -f
     df -T
     tune2fs -l /dev/<DEVICE>
     xfs_info <MOUNTPOINT>



https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 503

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Senior-level answer: I would choose based on distribution defaults, workload patterns,
     operational tooling and recovery requirements. Benchmark the actual application rather than
     selecting based on filesystem reputation alone.
     312. What is LVM? Explain PV, VG and LV.
     Scenario: A server's data volume must be expanded without replacing the whole disk layout.
     Architecture




     Commands
     pvs
     vgs
     lvs
     lsblk


     Example workflow: Add a new disk, create a physical volume, extend a volume group, then
     extend a logical volume and filesystem.
     pvcreate /dev/<DEVICE>
     vgextend vg_data /dev/<DEVICE>
     lvextend -r -L +50G /dev/vg_data/lv_app




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 504

12/15/26, 6:48 PM                                                Interview Preparation Plan



     Senior-level answer: LVM abstracts physical storage into logical volumes, allowing flexible
     allocation and expansion. I would verify the device and filesystem before making changes
     and ensure backups exist.
     313. How do you troubleshoot high disk I/O utilization?
     Scenario: A database server experiences high latency and disk utilization is near 100%.
     Commands
     iostat -xz 1
     iotop -o
     pidstat -d 1
     lsblk


     Metrics to inspect:
         IOPS.
         Throughput.
         Average request latency.
         Queue depth.
         Read/write ratio.
         I/O wait.
         Filesystem capacity.
     Senior-level answer: High utilization alone is not enough to identify the problem. I would
     inspect per-device latency, queue depth, workload patterns and storage performance limits,
     then correlate with database or application latency.
     314. What is the difference between IOPS and throughput?
     Scenario: A database is slow despite having a high-throughput SSD.
     Answer:
        IOPS: Number of I/O operations per second.
        Throughput: Amount of data transferred per second.
     Example:
        Many 4 KB random reads: High IOPS demand.
        Large sequential file reads: High throughput demand.
     Commands
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 505

12/15/26, 6:48 PM                                                Interview Preparation Plan




     iostat -xz 1
     fio --name=test --filename=/tmp/fio.test \
         --size=1G --rw=randread --bs=4k \
         --iodepth=16 --runtime=30 --time_based


     Warning: Run benchmarks only against a safe test file or test volume. Never run destructive
     disk benchmarks against production data.
     Senior-level answer: I would profile the actual I/O pattern before selecting storage. A
     workload may be limited by latency, IOPS, throughput or queue depth.
     315. Explain NFS. What happens when an NFS mount becomes unavailable?
     Scenario: A Kubernetes worker uses an NFS-backed volume and the storage server
     becomes unreachable.
     Architecture




     Commands
     mount | grep nfs
     nfsstat -m
     findmnt
     dmesg -T | grep -i nfs



https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 506

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Answer: Application operations can block or fail depending on NFS version, mount options
     and the failure type. A hard-mounted NFS filesystem may continue retrying operations.
     Senior-level answer: I would investigate network connectivity, NFS server health, mount
     options, RPC behavior and application timeout handling. For stateful workloads, storage
     availability and recovery must be part of the application architecture.

     C. Linux networking and system troubleshooting
     316. Explain the Linux networking stack.
     Scenario: An application cannot connect to an external API.
     Architecture




     Commands
     ip addr
     ip route
     ss -tulpn
     ip neigh
     ethtool <INTERFACE>




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 507

12/15/26, 6:48 PM                                                     Interview Preparation Plan



     Senior-level answer: I would inspect the application socket, transport connection, route
     selection, firewall, interface and upstream network path in that order.
     317. Explain the difference between TCP and UDP.
     Scenario: You are designing a service that needs reliable request delivery and another
     service that streams real-time metrics.
     TCP                                                         UDP
     Connection-oriented                                         Connectionless
     Reliable ordered byte stream                                Best-effort datagrams
     Retransmission and congestion control                       No built-in retransmission
     Higher protocol overhead                                    Lower protocol overhead
     HTTP/1.1, HTTP/2 commonly use TCP                           DNS commonly uses UDP, with TCP also supported
     Commands
     ss -tan
     ss -uan
     tcpdump -ni any tcp
     tcpdump -ni any udp


     Senior-level answer: TCP is appropriate when reliable ordered delivery is required. UDP can
     be appropriate for latency-sensitive or datagram-based protocols, but the application may
     need to implement reliability and congestion handling.
     318. Explain the TCP three-way handshake.
     Scenario: A client connects to a server on TCP port 443.
     Architecture




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 508

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Answer:
      1. Client sends SYN.
      2. Server responds with SYN-ACK.
      3. Client sends ACK.
     Commands
     ss -tan
     tcpdump -ni any 'tcp port 443'


     Senior-level answer: The handshake establishes sequence numbers and connection state. If
     the handshake fails, I would investigate routing, firewall rules, listener availability, backlog
     limits and packet drops.
     319. What is the difference between TIME_WAIT , CLOSE_WAIT and SYN_SENT ?
     Scenario: A production service has thousands of sockets in CLOSE_WAIT .
     State      Meaning
     SYN_SENT Client has sent SYN and is waiting for a response
     TIME_WAIT Endpoint waits after connection close to handle delayed packets and safe tuple reuse
     CLOSE_WAIT Remote endpoint closed; local application has not closed its socket
     Commands
     ss -tan
     ss -tan state time-wait
     ss -tan state close-wait
     ss -tan state syn-sent




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 509

12/15/26, 6:48 PM                                                Interview Preparation Plan



     Senior-level answer: A large CLOSE_WAIT population often indicates application connection
     cleanup problems. TIME_WAIT is usually expected after active connection closure and
     should not automatically be treated as a leak.
     320. How do you troubleshoot a port that is already in use?
     Scenario: Nginx fails to start because port 8080 is occupied.
     Commands
     ss -lntp
     lsof -i :8080
     fuser -v 8080/tcp


     Inspect the process:
     ps -fp <PID>


     Resolution:
           Identify the owning process.
           Confirm whether it should own the port.
           Update the service configuration or stop the conflicting service safely.
           Verify the listener after remediation.
     Senior-level answer: I would never blindly kill the process. First identify whether the listener
     is a legitimate production service or an unexpected duplicate.
     321. Explain DNS resolution in Linux.
     Scenario: An application cannot resolve api.example.com , even though it can connect to
     an IP address.
     Architecture




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 510

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Commands
     cat /etc/resolv.conf
     cat /etc/nsswitch.conf
     getent hosts api.example.com
     dig api.example.com
     nslookup api.example.com


     Senior-level answer: I would distinguish local name-service configuration from DNS server
     resolution. getent tests the system's configured name-resolution path, while dig directly
     queries DNS.
     322. How do you troubleshoot DNS resolution failures?
     Scenario: Kubernetes Pods cannot resolve external domain names.
     Commands
     cat /etc/resolv.conf
     getent hosts example.com
     dig example.com
     dig @<DNS_SERVER> example.com


     Check connectivity:
     nc -vz <DNS_SERVER> 53


     For Kubernetes:
     kubectl get pods -n kube-system
     kubectl logs -n kube-system <COREDNS_POD>


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 511

12/15/26, 6:48 PM                                                Interview Preparation Plan



     kubectl get svc -n kube-system


     Troubleshooting:
       1. Check resolver configuration.
       2. Verify DNS server reachability.
       3. Check UDP and TCP port [REDACTED PHONE]. Inspect DNS server logs.
       5. Check forwarding and upstream resolvers.
       6. Verify search domains and ndots .
       7. Check CoreDNS and NetworkPolicy if running in Kubernetes.
     Senior-level answer: I would check whether the issue affects one application, one node, one
     namespace or the whole cluster. That quickly narrows the likely fault domain.
     323. What is the difference between curl , wget , nc and telnet ?
     Scenario: An application cannot connect to a downstream service.
     Tool                Typical use
     curl                HTTP/HTTPS requests and protocol diagnostics
     wget                Downloading resources
     nc                  TCP/UDP connectivity testing
     telnet              Basic TCP connection testing
     Commands
     curl -v https://example.com
     wget -S https://example.com
     nc -vz example.com 443
     telnet example.com 443


     Senior-level answer: A successful TCP connection with nc proves only that the connection
     was established. It does not prove that TLS negotiation, HTTP routing, authentication or
     application processing will succeed.
     324. How do you troubleshoot packet drops and network errors?
     Scenario: A service experiences intermittent connection resets and packet loss.
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 512

12/15/26, 6:48 PM                                                Interview Preparation Plan



     Commands
     ip -s link
     ethtool -S <INTERFACE>
     ss -s
     netstat -s
     tcpdump -ni any host <DESTINATION_IP>


     Path investigation:
     traceroute <DESTINATION_IP>
     mtr -rw <DESTINATION_IP>


     Senior-level answer: I would correlate interface counters, TCP retransmissions, packet
     captures, route changes and upstream device metrics. Packet loss observed by mtr at an
     intermediate hop does not necessarily indicate forwarding loss if later hops and the
     destination respond normally.
     325. What is MTU? How does an MTU mismatch affect applications?
     Scenario: Large HTTPS requests fail, but small requests succeed across a VPN connection.
     Answer: MTU is the maximum packet size that can be transmitted over a network interface
     without fragmentation at that layer.
     Commands
     ip link show
     tracepath <DESTINATION>
     ping -M do -s 1472 <DESTINATION>


     Troubleshooting:
         Check interface MTU.
         Check VPN or tunnel overhead.
         Check path MTU discovery.
         Verify ICMP behavior.
         Adjust MTU or TCP MSS where appropriate.


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 513

12/15/26, 6:48 PM                                                Interview Preparation Plan



     Senior-level answer: Tunnel encapsulation reduces the available payload MTU. A mismatch
     can create black-hole behavior when larger packets are dropped and path MTU discovery
     fails.
     326. What is the difference between iptables , nftables and firewalld ?
     Scenario: A Linux host unexpectedly blocks application traffic.
     Answer:
         iptables : Traditional Linux packet filtering interface.
         nftables : Modern packet filtering framework.
         firewalld : Higher-level firewall management service that can manage nftables or
        iptables backends.
     Commands
     iptables -L -n -v
     nft list ruleset
     firewall-cmd --list-all


     Senior-level answer: I would first identify which firewall manager and backend are active.
     Multiple management mechanisms modifying rules simultaneously can create difficult
     troubleshooting situations.
     327. How do you investigate a service that is running but not reachable?
     Scenario: systemctl status nginx reports active, but clients cannot reach the
     application.
     Investigation
     systemctl status nginx
     ss -lntp
     curl -v http://127.0.0.1:8080
     ip route


     Check firewall:
     nft list ruleset
     iptables -L -n -v



https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 514

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Troubleshooting sequence:
       1. Confirm process health.
       2. Verify listener and bind address.
       3. Test locally.
       4. Verify route and interface.
       5. Inspect firewall.
       6. Inspect upstream load balancer and security groups.
       7. Check application response and logs.
     Senior-level answer: A running process is not necessarily a healthy service. I would verify
     the entire path from the client to the process, including DNS, routing, firewall, TLS and
     application health.

     D. Linux observability, automation and production reliability
     328. What is systemd? How do you manage services using systemd?
     Scenario: You need to deploy and supervise a custom Python service on 100 Linux
     instances.
     Example unit file
     [Unit]
     Description=Payments API
     After=network-online.target
     Wants=network-online.target


     [Service]
     Type=simple
     User=appuser
     Group=appgroup
     WorkingDirectory=/opt/payments
     ExecStart=/opt/payments/venv/bin/python app.py
     Restart=on-failure
     RestartSec=5
     LimitNOFILE=65535


     [Install]
     WantedBy=multi-user.target




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 515

12/15/26, 6:48 PM                                                Interview Preparation Plan



     Commands
     sudo systemctl daemon-reload
     sudo systemctl enable payments
     sudo systemctl start payments
     sudo systemctl status payments
     sudo journalctl -u payments -f


     Senior-level answer: systemd manages service lifecycle, dependencies, restart behavior,
     resource limits and logging integration. I would configure graceful shutdown and avoid
     uncontrolled restart loops.
     329. How do you investigate a Linux server that becomes slow intermittently?
     Scenario: An EC2 instance is healthy most of the time but experiences 30-second latency
     spikes several times a day.
     Commands
     uptime
     top
     vmstat 1
     iostat -xz 1
     pidstat -dur 1
     sar -u 1 10
     sar -r 1 10


     Architecture




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 516

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Senior-level answer: I would collect time-series metrics before the incident occurs. During
     an event, I would correlate application latency with CPU, run queue, memory pressure, disk
     latency, network retransmissions, process restarts and scheduled jobs. I would avoid
     concluding that the server needs more CPU based on one metric.
     330. Design an automated Linux node and Kubernetes Pod CPU/memory
     monitoring and alerting system.
     Scenario: You manage 1,000+ Kubernetes clusters and need automatic detection of node
     saturation, Pod CPU throttling and memory pressure.
     Architecture




     Prometheus alert examples
     Node CPU utilization:
     100 * (
         1 - avg by (instance) (
             rate(node_cpu_seconds_total{mode="idle"}[5m])
         )
     )


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 517

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Node memory utilization:
     100 * (
         1 -
         node_memory_MemAvailable_bytes
         /
         node_memory_MemTotal_bytes
     )


     Pod CPU usage:
     sum by (namespace, pod) (
         rate(container_cpu_usage_seconds_total{
             container!="",
             image!=""
         }[5m])
     )


     Pod memory usage:
     sum by (namespace, pod) (
         container_memory_working_set_bytes{
             container!="",
             image!=""
         }
     )


     CPU throttling ratio:
     sum by (namespace, pod) (
         rate(container_cpu_cfs_throttled_periods_total[5m])
     )
     /
     sum by (namespace, pod) (
         rate(container_cpu_cfs_periods_total[5m])
     )


     Automation logic:
      1. Scrape node and Pod metrics.
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 518

12/15/26, 6:48 PM                                                Interview Preparation Plan



      2. Calculate utilization and saturation.
      3. Alert on sustained thresholds, not one-off spikes.
      4. Group alerts by cluster, namespace and workload.
      5. Include runbook links and ownership.
      6. Trigger automated remediation only for safe, well-understood conditions.
      7. Track alert accuracy and incident reduction.
     Example alert
     groups:
         - name: node-resource-alerts
             rules:
                    - alert: NodeHighCPU
                     expr: |
                        100 * (
                            1 - avg by (instance) (
                                rate(node_cpu_seconds_total{mode="idle"}[5m])
                            )
                        ) > 85
                     for: 10m
                     labels:
                        severity: warning
                     annotations:
                        summary: "Node CPU utilization is high"
                        description: "Node {{ $labels.instance }} CPU is above 85%."


     Senior/Principal-level answer: At 1,000+ clusters, I would avoid one centralized Prometheus
     scraping every metric from every cluster without a scaling strategy. I would use local
     collection with remote write to a scalable metrics backend, consistent cluster labels,
     recording rules, alert deduplication and clear ownership.
     I would distinguish CPU utilization from throttling, and memory utilization from actual
     memory pressure. Automated actions should be conservative: scaling may be appropriate for
     stateless workloads, but automatically restarting a database or killing a high-memory
     process could worsen an incident.

       Batch 6 complete — Questions 276–330
     Progress: 330 / 500+ questions.
     Batch 6 covered:
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

