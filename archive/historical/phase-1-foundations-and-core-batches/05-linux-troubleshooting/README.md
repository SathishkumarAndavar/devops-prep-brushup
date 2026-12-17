# Linux Troubleshooting

**Source:** Interview Preparation Plan.pdf, pages 161-169. Original question numbering, answers, examples and ordering are retained. The supplied edition and its visual links are documented in the companion section below.

**Study companion:** Pair this bank with the [hands-on Linux and incident drills](../../read.html?path=guides/12-labs-and-runbooks.md).

## Visual companion

> These images come from the supplied 775-page PDF. Their physical page numbers are separate from the historical 922-page edition cited in the source note above. See the [complete visual index](../../read.html?path=resources/source-materials/visuals/README.md) and the [editable supplemental flows](../../read.html?path=resources/diagrams/README.md).

No directly matched diagram is embedded for this topic in the supplied PDF. Use the visual index to browse adjacent topics; do not treat a general architecture picture as topic-specific evidence.

### Supplemental quick glance: Linux incident triage

```mermaid
flowchart TD
    IMPACT[Confirm scope and start time] --> CPU{CPU pressure?}
    CPU -- Yes --> PROC[Find hot process/thread and run queue]
    CPU -- No --> MEM{Memory or swap pressure?}
    MEM -- Yes --> OOM[Check RSS, reclaim, OOM events, and limits]
    MEM -- No --> IO{Disk or network wait?}
    IO -- Disk --> DISK[Check latency, queue, space, and inode use]
    IO -- Network --> NET[Check sockets, retransmits, routes, and listener]
    PROC --> CHANGE[Correlate evidence with changes]
    OOM --> CHANGE
    DISK --> CHANGE
    NET --> CHANGE
    CHANGE --> MIT[Apply reversible mitigation]
    MIT --> VERIFY[Verify service-level recovery]
```

The branch is a starting order, not a claim that only one resource can be constrained. Use the [hands-on runbook drills](../../read.html?path=guides/12-labs-and-runbooks.md) for commands and evidence prompts.


## Original PDF page 161

12/15/26, 6:48 PM                                                Interview Preparation Plan




     ChatGPT said:
     Linux Troubleshooting Commands – Interview Cheat Sheet
     For a Lead/Principal DevOps/SRE interview, you should know not only the commands but
     also how to interpret their output and troubleshoot the underlying issue.
     Let's start with your example: Zombie processes.
     1. Zombie process – How to identify and troubleshoot
     A zombie process is a process that has completed execution, but its parent has not collected
     its exit status using wait() or a related system call.
       Process state: Z
     Identify zombie processes:
     ps aux | awk '$8 ~ /Z/ {print}'


     Alternative:
     ps -eo pid,ppid,stat,cmd | grep ' Z'


     More accurate:
     ps -eo pid,ppid,stat,cmd | awk '$3 ~ /^Z/ {print}'


     Example output:
     PID            PPID        STAT         CMD
     [REDACTED PHONE]        Z            [python] <defunct>


     Identify the parent process:
     ps -o pid,ppid,stat,cmd -p 1234


     Find parent details:

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 162

12/15/26, 6:48 PM                                                 Interview Preparation Plan




     ps -fp 1000


     Check parent process tree:
     pstree -aps 1234


     Count zombie processes:
     ps -eo stat | awk '$1 ~ /^Z/ {count++} END {print count+0}'


     How to fix it?
       1. Identify the parent PID.
       2. Check why the parent is not collecting child exit statuses.
       3. Fix the parent application to call wait() / waitpid() or properly reap children.
       4. If appropriate, gracefully restart the parent after assessing impact.
     Important interview point:
          You cannot kill a zombie process directly because it has already exited.
          Sending SIGKILL to a zombie does not solve the problem.
          If its parent exits, the zombie is adopted by a system reaper, which can collect its exit
          status.
     Interview follow-up: Can zombie processes consume CPU?
     No. A zombie is not executing. It consumes a process-table entry and a small amount of
     kernel bookkeeping until reaped.

     2. Complete Linux process troubleshooting commands
     Scenario                                                    Command
     List processes                                              ps aux

     Process tree                                                pstree -p

     Find process by name                                        pgrep -af nginx

     Find PID                                                    pidof nginx




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 163

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Process details                                             ps -fp PID

     CPU-consuming processes                                     ps aux --sort=-%cpu \| head

     Memory-consuming processes                                  ps aux --sort=-%mem \| head

     Process threads                                             ps -T -p PID

     Open files                                                  lsof -p PID

     Open file count                                             ls /proc/PID/fd \| wc -l

     Process limits                                              cat /proc/PID/limits

     System calls                                                strace -p PID

     Process status                                              cat /proc/PID/status

     Process environment                                         cat /proc/PID/environ



     3. Linux process states – Important for interviews
     State                               Meaning
     R                                   Running or runnable
     S                                   Interruptible sleep
     D                                   Uninterruptible sleep
     Z                                   Zombie
     T                                   Stopped
     I                                   Idle kernel thread
     Q: What is D state?
     A process is in uninterruptible sleep, commonly waiting for I/O.
     Identify D-state processes:
     ps -eo pid,ppid,stat,wchan:32,cmd | awk '$3 ~ /^D/'


     Troubleshooting:


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 164

12/15/26, 6:48 PM                                                         Interview Preparation Plan




     ps -ef
     iostat -xz 1
     dmesg -T | tail -100
     cat /proc/PID/wchan
     cat /proc/PID/stack


     A D-state process generally cannot be terminated by SIGKILL until the uninterruptible wait
     finishes.

     4. CPU troubleshooting commands
     Scenario                                                    Command
     Overall CPU                                                 top

     Interactive process monitor                                 htop

     CPU by process                                              pidstat -u 1

     CPU by core                                                 mpstat -P ALL 1

     CPU statistics                                              vmstat 1

     CPU information                                             lscpu

     CPU load                                                    uptime

     Top CPU processes                                           ps aux --sort=-%cpu \| head -10

     Thread-level CPU                                            top -H -p PID


     Scenario: CPU utilization is 100%. What do you do?
     top
     ps aux --sort=-%cpu | head
     pidstat -u -p PID 1
     top -H -p PID


     Identify the process, then investigate its threads, application logs, workload, CPU throttling
     and dependencies.


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 165

12/15/26, 6:48 PM                                                       Interview Preparation Plan



     5. Memory troubleshooting commands
     Scenario                                               Command
     Memory overview                                         free -h

     Memory details                                          cat /proc/meminfo

     Memory by process                                       ps aux --sort=-%mem \| head

     Memory statistics                                       vmstat 1

     OOM logs                                                dmesg -T \| grep -i oom

     Kernel memory                                           slabtop

     Process memory                                          pmap -x PID


     Scenario: Application is getting OOMKilled.
     free -h
     dmesg -T | grep -i -E 'oom|killed process'
     journalctl -k | grep -i oom
     cat /proc/PID/status


     In Kubernetes:
     kubectl describe pod <pod>
     kubectl get pod <pod> -o yaml
     kubectl top pod <pod> --containers



     6. Disk and filesystem troubleshooting
     Scenario                                             Command
     Disk usage                                           df -h

     Inode usage                                          df -i

     Directory size                                       du -sh /var/*

     Largest directories                                  du -ah /var \| sort -rh \| head

     Block devices                                        lsblk




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 166

12/15/26, 6:48 PM                                                    Interview Preparation Plan




     Disk I/O                                             iostat -xz 1

     Mounted filesystems                                  mount

     Open deleted files                                   lsof +L1


     Scenario: Disk is full but du does not show enough usage.
     lsof +L1


     Possible reason: deleted files are still held open by processes.
     7. Networking troubleshooting commands
     Scenario                                   Command
     IP address                                  ip addr

     Routing                                     ip route

     Network interfaces                          ip link

     DNS                                         dig example.com

     DNS alternative                             nslookup example.com

     TCP connectivity                            nc -vz HOST PORT

     Listening ports                             ss -tulnp

     Established connections                     ss -ant

     Connection summary                          ss -s

     Packet capture                              tcpdump -i any

     Route tracing                               traceroute HOST

     HTTP debugging                              curl -v URL

     TLS debugging                               openssl s_client -connect HOST:443 -servername HOST


     Scenario: Application is not accessible on port 8080.
     ss -lntp | grep 8080
     lsof -i :8080



https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 167

12/15/26, 6:48 PM                                                      Interview Preparation Plan



     curl -v http://localhost:8080
     nc -vz localhost [REDACTED PHONE]. Kubernetes troubleshooting commands
     Scenario                                    Command
     Cluster details                              kubectl cluster-info

     Nodes                                        kubectl get nodes -o wide

     All Pods                                     kubectl get pods -A -o wide

     Pod details                                  kubectl describe pod POD

     Pod logs                                     kubectl logs POD

     Previous container logs                      kubectl logs POD --previous

     CPU/memory                                   kubectl top pods -A

     Node CPU/memory                              kubectl top nodes

     Events                                       kubectl get events -A --sort-by=.lastTimestamp

     Services                                     kubectl get svc -A

     Endpoints                                    kubectl get endpointslices -A

     Network policies                             kubectl get networkpolicy -A

     RBAC verification                            kubectl auth can-i get pods

     Pod shell                                    kubectl exec -it POD -- sh

     Node debug                                   kubectl debug node/NODE -it --image=ubuntu



     9. Docker troubleshooting commands
     Scenario                                                    Command
     Running containers                                          docker ps

     All containers                                              docker ps -a

     Container logs                                              docker logs CONTAINER

     Container inspection                                        docker inspect CONTAINER



https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 168

12/15/26, 6:48 PM                                                           Interview Preparation Plan




     Container resource usage                                      docker stats

     Image list                                                    docker images

     Disk usage                                                    docker system df

     Container shell                                               docker exec -it CONTAINER sh

     Container processes                                           docker top CONTAINER

     Network inspection                                            docker network inspect NETWORK



     10. Systemd and service troubleshooting
     systemctl status nginx
     systemctl restart nginx
     systemctl enable nginx
     systemctl list-units --type=service
     journalctl -u nginx -f
     journalctl -xe
     journalctl -p err



     11. Important interview scenarios and commands
     Interview scenario                                          First commands to use
     Zombie process                                              ps -eo pid,ppid,stat,cmd

     D-state process                                             ps , iostat , dmesg
     High CPU                                                    top , pidstat

     High memory                                                 free , ps , dmesg

     Disk full                                                   df , du , lsof +L1

     Port unavailable                                            ss , lsof , nc

     DNS issue                                                   dig , nslookup

     Packet loss                                                 mtr , tcpdump , ip -s link

     TLS failure                                                 openssl s_client

     Pod CrashLoopBackOff                                        describe   , logs --previous


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 169

12/15/26, 6:48 PM                                                            Interview Preparation Plan




     Pod Pending                                                 describe pod  , events
     Node NotReady                                               describe node , journalctl -u kubelet

     Kubernetes DNS failure                                      nslookup , CoreDNS logs

     Image pull failure                                          describe pod , registry authentication

     OOMKilled                                                   describe pod , kubectl top

     Terraform drift                                             terraform plan

     Database connection failure                                 nc   , ss , application logs


     12. Test yourself – Linux troubleshooting
        Linux troubleshooting quiz                                                                                        1/8

        Which process state indicates a zombie?
           D
           Z
           S
           T
            Previous                                                                                      Check answer   Next

     My interview tip: For every Linux troubleshooting question, remember this sequence:
      Identify → Inspect → Isolate → Diagnose → Mitigate → Verify

     For example, don't just say "I will check top" when asked about high CPU. Explain how you
     identify the process, drill down to threads, investigate application behaviour, check CPU
     throttling and validate recovery. That is the level expected from a Principal SRE.
     You said:
                                                    All 500 questions you gave like theory, not practical questions
                                                    and answers


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

