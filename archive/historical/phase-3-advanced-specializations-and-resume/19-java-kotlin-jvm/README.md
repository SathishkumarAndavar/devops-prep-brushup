# Java, Kotlin, and JVM

**Source:** Interview Preparation Plan.pdf, pages 773-802. Original question numbering, answers, examples, code and order are retained. The supplied edition and its visual links are documented in the companion section below.

**Study companion:** Use the [focused JVM guide](../../read.html?path=guides/specializations/jvm-operations.md) to structure a JVM diagnosis around evidence, limits, and recovery.

## Visual companion

> These images come from the supplied 775-page PDF. Their physical page numbers are separate from the historical 922-page edition cited in the source note above. See the [complete visual index](../../read.html?path=resources/source-materials/visuals/README.md) and the [editable supplemental flows](../../read.html?path=resources/diagrams/README.md).

No directly matched diagram is embedded for this topic in the supplied PDF. Use the visual index to browse adjacent topics; do not treat a general architecture picture as topic-specific evidence.

### Supplemental quick glance: diagnose JVM memory and latency

```mermaid
flowchart TD
    SYM[Latency, restart, or memory alert] --> TIME[Align metric with deploy and traffic timeline]
    TIME --> HEAP{Heap usage rises after GC?}
    HEAP -- Yes --> GC[Inspect heap histogram, allocation, and GC pauses]
    HEAP -- No --> NATIVE{Container memory high outside heap?}
    NATIVE -- Yes --> OFF[Inspect direct buffers, threads, metaspace, and native libraries]
    NATIVE -- No --> CPU{CPU throttling or runnable threads?}
    CPU -- Yes --> THROTTLE[Inspect cgroup limits, run queue, and thread dump]
    CPU -- No --> IO[Check dependency waits, pools, sockets, and file descriptors]
    GC --> HYP[Form a testable cause]
    OFF --> HYP
    THROTTLE --> HYP
    IO --> HYP
    HYP --> VERIFY[Validate with a bounded load or safe change]
```

Container memory is larger than Java heap alone. Correlate heap after collection, RSS, native memory, GC pauses, CPU throttling, and pool waits before calling an issue a leak. See the [focused JVM guide](../../read.html?path=guides/specializations/jvm-operations.md).


## Original PDF page 773

12/15/26, 6:48 PM                                                Interview Preparation Plan



     developers.
     Section 1 – Java and JVM fundamentals
     Q76. Explain Java architecture and how a Java application executes.
     Answer:
     Java source code is compiled into bytecode. The Java Virtual Machine executes this
     bytecode.




     Main components:
          JDK: Development tools, compiler and runtime components.
          JRE: Runtime environment concept, including the JVM and libraries.
          JVM: Executes Java bytecode.
          ClassLoader: Loads classes.
          Interpreter: Executes bytecode.
          JIT compiler: Compiles frequently executed code into native machine code.
     In production, JVM tuning affects application startup, memory usage, throughput and
     latency.
     Q77. What is the difference between JDK, JRE and JVM?
     Answer:

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 774

12/15/26, 6:48 PM                                                Interview Preparation Plan



     Component                     Purpose
     JDK                           Develop, compile and run Java applications
     JRE                           Runtime libraries and execution environment concept
     JVM                           Executes bytecode
     Modern Java distributions commonly package runtime components without a separately
     installed JRE.
     As an SRE, I would verify the exact Java runtime version in the container image, not just the
     Java version installed on the Kubernetes node.
     Q78. Explain JVM memory architecture.
     Answer:
     JVM memory is divided into several runtime areas.




     Main areas:
         Heap: Stores objects and arrays.
         Metaspace: Stores class metadata.
         Java stack: Holds method frames and local variables.
         PC register: Tracks execution position per thread.
         Native method stack: Supports native method execution.
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 775

12/15/26, 6:48 PM                                                  Interview Preparation Plan



         Code cache: Stores JIT-compiled native code.
     Important distinction: The JVM heap is not the same as the total memory consumed by a
     Java process.
     Q79. What is the difference between heap and stack memory?
     Answer:
     Heap                                                        Stack
     Stores objects and arrays                                   Stores method frames
     Shared across threads                                       Each thread has its own stack
     Managed by garbage collector                                Frames released as methods return
     Can cause heap OOM                                          Can cause StackOverflowError
     Example:
     public class MemoryExample {
             public static void main(String[] args) {
                    int number = 10;
                    Employee employee = new Employee();
             }
     }


     class Employee {
             String name = "John";
     }


     Conceptually:
                    is a local reference in the method's stack frame.
             employee
         The Employee object is allocated on the heap.
     The JVM may optimize allocations, so this is a conceptual model rather than a guarantee
     about every physical allocation.
     Q80. What is garbage collection in Java?
     Answer:


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 776

12/15/26, 6:48 PM                                                Interview Preparation Plan



     Garbage collection automatically reclaims heap memory occupied by objects that are no
     longer reachable.
     Example:
     Employee employee = new Employee();
     employee = null;


     If no other reachable reference points to the object, it becomes eligible for garbage
     collection.
     GC helps prevent manual memory management errors, but it doesn't guarantee immediate
     reclamation.
     As an SRE, I monitor:
          GC pause duration.
          GC frequency.
          Allocation rate.
          Heap occupancy.
          Old-generation occupancy.
          GC CPU consumption.
          Time spent in garbage collection.
     Q81. Explain Minor GC, Major GC and Full GC.
     Answer:
     The terminology varies across collectors and JVM versions, but traditionally:
          Young/Minor GC: Reclaims objects in the young generation.
          Major GC: Often refers to old-generation collection, but its exact meaning is collector-
          dependent.
          Full GC: Usually a collection involving the entire heap, potentially with broader JVM
          memory-management work.
     Young objects are frequently collected because many objects have short lifetimes.
     Long-lived objects may be promoted to older generations.
     A frequent Full GC can indicate:
          High allocation pressure.

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 777

12/15/26, 6:48 PM                                                 Interview Preparation Plan



          Memory leaks.
          Insufficient heap.
          Large object retention.
          Poorly selected GC configuration.
     Don't assume that every GC collector uses the same generational structure or that all major
     collections are Full GCs.
     Q82. What is the difference between G1GC and ZGC?
     Answer:
     Both are modern garbage collectors, but their design priorities differ.
     Feature                          G1GC                                                     ZGC
     Design                           Region-based generational collector                      Low-latency collector
     Main objective                   Balanced throughput and pause times                      Very short GC pauses
     Heap size                        Broad range                                              Designed for large heaps
     Pause behaviour                  Predictable targets, but pauses can vary                 Typically very short pauses
     Suitable workloads               General enterprise applications                          Latency-sensitive applications
     G1GC is a common default for many server workloads.
     ZGC can be attractive for large, latency-sensitive services.
     Principal-level answer: I would benchmark with realistic traffic and measure application p99
     latency, allocation rate, CPU consumption and memory headroom. A collector should not be
     selected based on its advertised pause time alone.
     Q83. How do you troubleshoot Java OutOfMemoryError?
     Answer:
     First identify which memory area is exhausted.
     Common errors:
     java.lang.OutOfMemoryError: Java heap space
     java.lang.OutOfMemoryError: Metaspace
     java.lang.OutOfMemoryError: Direct buffer memory
     java.lang.OutOfMemoryError: unable to create native thread


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 778

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Useful commands:
     jcmd <pid> GC.heap_info


     jcmd <pid> GC.class_histogram


     jcmd <pid> Thread.print


     jcmd <pid> VM.native_memory summary


     For heap dumps, enable:
     -XX:+HeapDumpOnOutOfMemoryError
     -XX:HeapDumpPath=/var/log/java/heapdump.hprof


     Then analyze the heap dump with Eclipse MAT or another heap analysis tool.
     Investigate:
       1. Which objects consume the most memory?
       2. Are objects unexpectedly retained?
       3. Is there an unbounded cache?
       4. Are collections growing indefinitely?
       5. Are threads retaining large objects?
       6. Is the container memory limit too low?
     Important: Increasing -Xmx without checking the container memory limit can cause
     Kubernetes OOMKilled events.
     Q84. What is a memory leak in Java if garbage collection is automatic?
     Answer:
     A memory leak occurs when an application retains references to objects that it no longer
     needs.
     Because those objects remain reachable, garbage collection cannot reclaim them.
     Example:


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 779

12/15/26, 6:48 PM                                                   Interview Preparation Plan




     import java.util.*;


     public class CacheExample {
             private static final List<String> cache =
                    new ArrayList<>();


             public static void add(String value) {
                    cache.add(value);
             }
     }


     If entries are continuously added and never removed, memory usage grows.
     Typical causes:
          Static collections.
          Unbounded caches.
          Listeners not deregistered.
          ThreadLocal values not cleared.
          Long-lived references.
          Incorrect session management.
     Heap dump analysis can identify retained objects and their reference paths.

     Section 2 – JVM production troubleshooting
     Q85. What is the difference between RSS, heap and container memory?
     Answer:
     These metrics describe different aspects of memory usage.
     Metric                                        Meaning
     JVM heap                                      Memory allocated for Java objects
     RSS                                           Resident physical memory of a process
     Container memory                              Memory charged to the container's cgroup
     Metaspace                                     Class metadata memory
     Direct memory                                 Off-heap buffers

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 780

12/15/26, 6:48 PM                                                     Interview Preparation Plan




     Native memory                                 JVM and native-library allocations
     Example:
     Container memory limit: 4 GiB
     JVM maximum heap:                            2.5 GiB
     Metaspace:                                   300 MiB
     Direct buffers:                              300 MiB
     Other native memory:                         400 MiB


     These values leave little headroom for additional allocations and runtime overhead.
     A container can be OOMKilled even when the JVM heap has not reached -Xmx .
     Q86. How do you troubleshoot a Java application that is OOMKilled in Kubernetes?
     Answer:
     First establish whether the failure is a JVM heap OOM or a container-level OOM.
     Commands:
     kubectl describe pod <pod> -n production


     kubectl get pod <pod> -n production -o yaml


     kubectl top pod <pod> -n production


     kubectl logs <pod> -n production --previous


     Check:
     Last State:
         Terminated:
             Reason: OOMKilled
             Exit Code: 137


     Then inspect:
        Container memory limit.
        JVM -Xmx .
        Heap dump and GC logs.
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 781

12/15/26, 6:48 PM                                                Interview Preparation Plan



         Metaspace.
         Direct buffers.
         Thread count and native stack usage.
         Sidecar memory consumption.
     A reasonable starting principle is to keep -Xmx below the container limit, leaving sufficient
     space for non-heap and native allocations.
     For example:
     resources:
         requests:
             memory: "2Gi"
         limits:
             memory: "4Gi"


     env:
         - name: JAVA_TOOL_OPTIONS
             value: "-Xms1g -Xmx2500m"


     This is only an illustrative configuration. The actual heap size must be determined from
     workload measurements and memory headroom.
     Q87. What is a Java thread dump? How do you analyze it?
     Answer:
     A thread dump captures the state and stack trace of JVM threads at a particular moment.
     Generate one:
     jcmd <pid> Thread.print


     # Alternative
     jstack <pid>


     Thread states include:
         RUNNABLE.
         BLOCKED.
         WAITING.
         TIMED_WAITING.
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 782

12/15/26, 6:48 PM                                                Interview Preparation Plan



     Example:
     "http-nio-8080-exec-12" #42
           java.lang.Thread.State: BLOCKED
           at com.example.CouponService.redeem(...)


     If many request threads are BLOCKED, investigate lock contention.
     If many are WAITING on database connections, investigate connection pool exhaustion.
     I would capture multiple thread dumps several seconds apart to understand whether the
     issue is transient or persistent.
     Q88. What is a deadlock in Java? How do you identify it?
     Answer:
     A deadlock occurs when two or more threads wait indefinitely for locks held by each other.
     Example:
     class DeadlockExample {
             private final Object lockA = new Object();
             private final Object lockB = new Object();


             void methodA() {
                    synchronized (lockA) {
                            synchronized (lockB) {
                                   System.out.println("A");
                            }
                    }
             }


             void methodB() {
                    synchronized (lockB) {
                            synchronized (lockA) {
                                   System.out.println("B");
                            }
                    }
             }
     }


     Possible situation:
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 783

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Thread 1 owns lockA and waits for lockB.
     Thread 2 owns lockB and waits for lockA.


     Detection:
     jcmd <pid> Thread.print


     JVM thread dumps can report deadlocks.
     Solutions:
         Acquire locks in a consistent order.
         Minimize synchronized sections.
         Use higher-level concurrency utilities.
         Apply lock timeouts where appropriate.
         Avoid unnecessary shared mutable state.
     Q89. What is thread pool exhaustion?
     Answer:
     Thread pool exhaustion occurs when all available worker threads are busy, so new requests
     cannot be processed immediately.
     Example:
     A service has 200 HTTP worker threads.
     If every thread blocks waiting for a slow database query, new incoming requests queue up.
     Symptoms:
           Increased request latency.
           Request timeouts.
           Thread pool saturation.
           Growing request queues.
           Reduced throughput.
     Troubleshooting:
        1. Inspect active threads.
        2. Capture thread dumps.
        3. Check database and downstream latency.
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 784

12/15/26, 6:48 PM                                                Interview Preparation Plan



       4. Inspect thread pool configuration.
       5. Look for blocking calls.
       6. Apply timeouts and backpressure.
     Increasing the thread count blindly can worsen CPU contention and downstream overload.
     Q90. What is JIT compilation?
     Answer:
     JIT means Just-In-Time compilation.
     The JVM initially interprets bytecode and can compile frequently executed methods into
     native machine code.
     Benefits:
          Better execution performance.
          Runtime optimization.
          Inlining.
          Dead-code elimination and other optimizations.
     Production implications:
          Cold-start performance may differ from steady-state performance.
          Warm-up can affect latency.
          CPU usage may increase during compilation.
          Restarted Pods may temporarily exhibit different performance.
     For latency-sensitive services, measure startup and warm-up behaviour separately from
     steady-state performance.
     Q91. What are Java direct buffers? Why can they cause OOM?
     Answer:
     Direct buffers allocate memory outside the ordinary Java heap.
     They are useful for I/O operations because they can reduce certain memory-copying costs.
     Example:
     import java.nio.ByteBuffer;


     public class DirectBufferExample {


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 785

12/15/26, 6:48 PM                                                Interview Preparation Plan



             public static void main(String[] args) {
                    ByteBuffer buffer =
                            ByteBuffer.allocateDirect(1024 * 1024);
             }
     }


     Direct memory is still constrained by JVM and operating-system resources.
     It can cause:
     OutOfMemoryError: Direct buffer memory


     Monitor direct-memory usage, native memory, buffer lifecycle and container memory limits.
     Q92. What is Metaspace? How do you troubleshoot Metaspace OOM?
     Answer:
     Metaspace stores class metadata.
     It uses native memory rather than the traditional Java heap.
     Common causes of Metaspace growth:
          Excessive dynamic class generation.
          ClassLoader leaks.
          Repeated application redeployments.
          Bytecode generation frameworks.
     Error:
     java.lang.OutOfMemoryError: Metaspace


     Useful commands:
     jcmd <pid> VM.classloader_stats


     jcmd <pid> GC.class_histogram


     Investigate whether class loaders are being retained unexpectedly.

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 786

12/15/26, 6:48 PM                                                Interview Preparation Plan



     Increasing MaxMetaspaceSize may provide temporary headroom, but it doesn't fix a class-
     loading leak.
     Q93. How do you troubleshoot high CPU usage in a Java application?
     Answer:
     Start by identifying the process and its hottest threads.
     top -H -p <pid>


     Convert a thread ID to hexadecimal:
     printf '%x\n' <thread_id>


     Capture a thread dump:
     jcmd <pid> Thread.print


     Correlate the hexadecimal thread ID with the nid field in the dump.
     Investigate:
         Infinite loops.
         Excessive JSON serialization.
         Expensive regular expressions.
         Excessive GC.
         Thread contention.
         CPU-heavy algorithms.
         High request volume.
     For deeper analysis, use Java Flight Recorder (JFR) and inspect the recording with Java
     Mission Control.
     Q94. What is Java Flight Recorder?
     Answer:
     Java Flight Recorder is a low-overhead profiling and diagnostic framework built into modern
     JDKs.

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 787

12/15/26, 6:48 PM                                                Interview Preparation Plan



     It can capture:
          CPU hotspots.
          Thread activity.
          Garbage collection.
          Allocation events.
          Lock contention.
          I/O activity.
          JVM runtime events.
     Start a recording:
     jcmd <pid> JFR.start \
         name=production-profile \
         duration=120s \
         filename=/tmp/production.jfr


     Analyze the recording using Java Mission Control.
     JFR is especially useful when a service experiences intermittent performance degradation
     that is difficult to reproduce locally.
     Q95. How do you investigate slow Java application startup?
     Answer:
     Possible reasons:
          Class loading.
          Dependency initialization.
          Spring application context creation.
          Database connection establishment.
          DNS delays.
          Remote configuration retrieval.
          JIT warm-up.
          Excessive initialization tasks.
     I would examine startup logs and timestamps for each major initialization step.
     In Kubernetes, distinguish between:
          Container startup time.
          Application readiness time.
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 788

12/15/26, 6:48 PM                                                Interview Preparation Plan



         Liveness probe behaviour.
         Time before the application can safely serve traffic.
     Do not allow readiness probes to send traffic before initialization is complete.

     Section 3 – Java microservices and performance engineering
     Q96. What is connection pool exhaustion?
     Answer:
     Connection pool exhaustion happens when an application uses all available database
     connections and new requests cannot obtain a connection.
     Example:
     Maximum pool size: 100
     Active connections: 100
     Idle connections: 0
     Waiting requests: 250


     Symptoms:
          Database connection acquisition timeouts.
          Increasing API latency.
          Request queue growth.
          Thread pool exhaustion.
     Troubleshooting:
          Check active and idle connections.
          Inspect connection acquisition latency.
          Find long-running queries.
          Look for leaked connections.
          Validate transaction duration.
          Review database capacity.
     Increasing pool size may overload the database. Tune both application concurrency and
     database capacity together.


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 789

12/15/26, 6:48 PM                                                Interview Preparation Plan



     Q97. How would you troubleshoot a Java microservice returning HTTP 500 or 503?
     Answer:
     First distinguish application errors from dependency and infrastructure failures.
     Status                Typical interpretation
     500                   Application encountered an internal error
     502                   Gateway received an invalid upstream response
     503                   Service unavailable or no healthy upstream
     504                   Upstream request timed out
     Investigate:
     kubectl get pods -n production
     kubectl get endpoints -n production
     kubectl get events -n production
     kubectl logs <pod> -n production --since=10m


     Correlate:
         Application exceptions.
         JVM thread state.
         Database pool metrics.
         Redis latency.
         Istio Envoy logs.
         Deployment history.
         Request traces.
     A 503 does not necessarily mean the application process crashed. The gateway, service
     discovery or dependency layer may be responsible.
     Q98. What is the bulkhead pattern?
     Answer:
     Bulkheads isolate resources so that failure in one dependency does not consume all
     application capacity.
     Example:

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 790

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Coupon API
         |
         +---- Redis connection pool: 50
         |
         +---- MySQL connection pool: 30
         |
         +---- External API pool: 10


     If the external API becomes slow, its limited pool prevents it from consuming every available
     application thread.
     Bulkheads can be implemented through:
          Separate thread pools.
          Separate connection pools.
          Request concurrency limits.
          Independent queues.
     Q99. Explain circuit breakers in Java microservices.
     Answer:
     A circuit breaker prevents repeated requests to a failing downstream service.
     States:




https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 791

12/15/26, 6:48 PM                                                Interview Preparation Plan



     Example using Resilience4j:
     CircuitBreakerConfig config =
             CircuitBreakerConfig.custom()
                    .failureRateThreshold(50)
                    .slidingWindowSize(20)
                    .waitDurationInOpenState(
                            Duration.ofSeconds(10))
                    .build();


     A circuit breaker protects the caller and downstream system from cascading failures.
     Important: Retries and circuit breakers must be designed together. Unbounded retries can
     make an outage worse.
     Q100. What is the difference between retries and timeouts?
     Answer:
        Timeout: Limits how long a request waits.
        Retry: Attempts a failed operation again.
     Example:
     Request timeout: 2 seconds
     Maximum attempts: 3
     Backoff: 100 ms, 200 ms


     Retries should be:
          Bounded.
          Applied selectively.
          Jittered where appropriate.
          Restricted to retry-safe operations.
          Limited by an overall deadline.
     For coupon redemption, retrying a request without an idempotency mechanism can cause
     duplicate processing.
     Q101. What is idempotency, and why is it important in coupon redemption?
     Answer:

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 792

12/15/26, 6:48 PM                                                Interview Preparation Plan



     An operation is idempotent when repeating the same operation does not create additional
     effects after the first successful execution.
     Example:
     POST /coupon/redeem
     Idempotency-Key: txn-123456


     The application records the idempotency key and the transaction result.
     If the client retries the same request, the application returns the original result instead of
     performing another redemption.
     This is critical when:
          Client requests time out.
          Load balancers retry.
          Message brokers redeliver messages.
          Application instances restart.
     Idempotency must be enforced by the authoritative transaction system, not merely by an API
     gateway.
     Q102. How would you investigate high p99 latency in a Java microservice?
     Answer:
     Start by examining latency distribution rather than average latency.
     Example:
     p50 = 30 ms
     p90 = 100 ms
     p95 = 250 ms
     p99 = 2,000 ms

     The p99 indicates that a small proportion of requests experience severe latency.
     Investigate:
       1. JVM GC pauses.
       2. Thread pool saturation.
       3. Connection pool wait time.
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 793

12/15/26, 6:48 PM                                                Interview Preparation Plan



      4. Database query latency.
      5. Redis latency.
      6. Network delays.
      7. Lock contention.
      8. Queueing and retries.
      9. Dependency timeouts.
     Use distributed tracing to determine which span contributes most to the total request
     duration.
     Q103. What is the difference between synchronous and asynchronous processing?
     Answer:
     Synchronous:
     The caller waits for the downstream operation to finish.
     Client -> API -> Database -> Response


     Asynchronous:
     The application can submit work to a queue and process it separately.
     Client -> API -> Message Queue
                                             |
                                       Consumer
                                             |
                                       Database


     For coupon systems:
         Coupon eligibility may require an immediate synchronous decision.
         Analytics and notification processing may be asynchronous.
     The key is to separate user-facing transaction requirements from background processing.
     Q104. How would you troubleshoot a Java service that is slow only after deployment?
     Answer:
     Compare the new release against the previous version.

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 794

12/15/26, 6:48 PM                                                Interview Preparation Plan



     Check:
        Deployment configuration changes.
        JVM options.
        GC behaviour.
        Dependency versions.
        Database query plans.
        Thread pool settings.
        Connection pool configuration.
        Container CPU throttling.
        Startup and warm-up behaviour.
     Commands:
     kubectl rollout history deployment/coupon-api


     kubectl rollout status deployment/coupon-api


     kubectl get pods -l app=coupon-api


     kubectl logs <pod> --since=15m


     Compare application-level p95/p99 latency, error rates and resource consumption.
     If the release is causing user impact, use the established rollback or progressive-delivery
     mechanism while continuing the investigation.
     Q105. What is CPU throttling in Kubernetes, and how does it affect Java?
     Answer:
     CPU throttling occurs when a container exceeds its configured CPU quota.
     Example:
     resources:
         requests:
             cpu: "500m"
         limits:
             cpu: "1"


     The container has a CPU limit of one core.
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 795

12/15/26, 6:48 PM                                                Interview Preparation Plan



     If the application needs more CPU than its quota allows, the kernel can throttle it.
     Impact:
          Higher request latency.
          Slow garbage collection.
          Delayed thread execution.
          Reduced throughput.
          Longer application startup.
     Investigate CPU usage and throttling metrics.
     A high CPU request or limit is not automatically the solution. Review actual workload
     demand, node capacity and application concurrency.

     Section 4 – Kotlin and JVM concurrency
     Q106. What is Kotlin, and how is it different from Java?
     Answer:
     Kotlin is a statically typed programming language that runs on the JVM and interoperates
     with Java.
     Feature          Java                                               Kotlin
     Null safety      Requires explicit checks and                       Built-in nullable type system
                      annotations
     Syntax           More verbose                                       More concise
     Coroutines       External concurrency frameworks or                 Native language-level coroutine support
                      newer APIs                                         through libraries
     Interoperability Native Java ecosystem                              Strong Java interoperability
     Data classes Records or boilerplate                                 Built-in data classes
     For SREs, Kotlin applications have similar JVM operational concerns: heap, GC, CPU,
     threads, native memory and container limits.
     Q107. What are Kotlin coroutines?
     Answer:

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 796

12/15/26, 6:48 PM                                                     Interview Preparation Plan



     Coroutines provide a way to write asynchronous and concurrent code without requiring one
     operating-system thread per suspended task.
     Example:
     import kotlinx.coroutines.*


     fun main() = runBlocking {
             launch {
                    delay(1000)
                    println("Coupon processed")
             }


             println("Request received")
     }


     The coroutine can suspend without blocking its underlying thread during delay .
     Benefits:
         Efficient asynchronous execution.
         Structured concurrency.
         Easier asynchronous code organization.
         Potentially lower thread overhead for I/O-heavy workloads.
     Important: Coroutines are not automatically faster. Blocking operations inside coroutine
     execution can still cause thread starvation.
     Q108. What is the difference between a Java thread and a Kotlin coroutine?
     Answer:
     Java thread                                                 Kotlin coroutine
     OS/JVM scheduling resource                                  Lightweight concurrency abstraction
     Has its own stack                                           Suspends and resumes through coroutine machinery
     Blocking consumes thread capacity                           Suspension can release thread capacity
     More expensive at very high concurrency                     Can support many concurrent tasks
     A coroutine may execute on a JVM thread pool.
     A blocking database driver can still block that thread even when called from a coroutine.
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 797

12/15/26, 6:48 PM                                                Interview Preparation Plan




     As an SRE, I would inspect both JVM thread metrics and coroutine dispatcher saturation.
     Q109. How would you troubleshoot coroutine starvation in a Kotlin application?
     Answer:
     Coroutine starvation can occur when blocking work consumes the threads required to
     execute other coroutines.
     Example of problematic code:
     suspend fun fetchData(): String {
             return blockingDatabaseCall()
     }


     If this executes on a limited shared dispatcher, blocking calls can consume its worker
     threads.
     Better approach:
     suspend fun fetchData(): String =
             withContext(Dispatchers.IO) {
                    blockingDatabaseCall()
             }


     For production troubleshooting, investigate:
         Dispatcher thread saturation.
         Blocking calls.
         Coroutine cancellation.
         Database connection pool waits.
         Request queue growth.
         Long-running tasks.
     Use application instrumentation alongside JVM thread dumps and tracing. A thread dump
     alone may not reveal the full logical coroutine execution context.
     Q110. How would you design JVM observability for a large Java/Kotlin microservices
     platform?
     Answer:

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 798

12/15/26, 6:48 PM                                                Interview Preparation Plan



     I would establish consistent instrumentation across all JVM services.




     Important JVM metrics:
     Metric                                                      Why it matters
     Heap used                                                   Memory pressure
     Heap committed                                              Allocated heap capacity
     GC pause duration                                           Latency impact
     Allocation rate                                             Memory churn
     Thread count                                                Concurrency pressure
     CPU utilization                                             Processing saturation
     Class-loading count                                         Dynamic loading issues
     Direct buffer memory                                        Off-heap memory
     Connection pool usage                                       Database bottlenecks
     Example PromQL:
     jvm_memory_used_bytes{
         area="heap"
     }


https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 799

12/15/26, 6:48 PM                                                Interview Preparation Plan




     GC pause rate:
     rate(
         jvm_gc_pause_seconds_sum[5m]
     )


     Container CPU usage:
     rate(
         container_cpu_usage_seconds_total{
             container!="",
             image!=""
         }[5m]
     )


     For a large enterprise platform, I would standardize JVM instrumentation, dashboards, SLOs,
     alert thresholds and service ownership.

     Production troubleshooting scenarios
     These scenarios are particularly relevant to Rakuten's coupon platform.
         Scenario 1 – Coupon API OOMKilled during promotion
         A Java service has a 4 GiB container memory limit. During a promotion, Pods start getting
         OOMKilled.
         Investigation:
              Check container memory and JVM heap.
              Check GC logs and heap dumps.
              Inspect direct buffers and Metaspace.
              Check thread count and native memory.
              Compare memory usage with request volume.
         Principal-level decision: Determine whether this is a memory leak, traffic-driven
         allocation pressure or incorrect container sizing before changing limits.

         Scenario 2 – p99 latency suddenly increases
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 800

12/15/26, 6:48 PM                                                Interview Preparation Plan



        API p99 latency increases from 100 ms to 2 seconds. Average latency remains normal.
        Investigation:
            Compare GC pauses and allocation rates.
            Inspect thread dumps.
            Check connection pool wait time.
            Trace slow database calls.
            Check CPU throttling and downstream latency.
        Principal-level decision: Identify the critical path causing tail latency instead of scaling
        every component indiscriminately.

        Scenario 3 – Database connections exhausted
        All Java Pods report connection acquisition timeouts.
        Investigation:
             Check active, idle and pending connections.
             Inspect long-running transactions.
             Review pool configuration across all replicas.
             Check database maximum connections.
             Find connection leaks.
        Principal-level decision: Model aggregate connection demand across all Pods. A pool
        size of 100 per Pod becomes 2,000 potential connections across 20 Pods.

        Scenario 4 – Kotlin service thread starvation
        CPU utilization is low, but API latency is high and request queues grow.
        Investigation:
            Capture JVM thread dumps.
            Inspect coroutine dispatchers.
            Identify blocking calls.
            Inspect database and HTTP client pools.
            Check coroutine cancellation and timeouts.
        Principal-level decision: Distinguish CPU saturation from blocked concurrency
        resources.

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 801

12/15/26, 6:48 PM                                                Interview Preparation Plan




     Important commands for JVM troubleshooting
     Command                                                                     Purpose
      jcmd <pid> GC.heap_info                                                    Heap information
      jcmd <pid> Thread.print                                                    Thread dump
      jcmd <pid> GC.class_histogram                                              Object histogram
      jcmd <pid> VM.native_memory summary                                        Native memory
      jcmd <pid> JFR.start                                                       Start profiling
      jstack <pid>                                                               Thread dump
      jstat -gc <pid> 1s                                                         GC statistics
      top -H -p <pid>                                                            Per-thread CPU
      kubectl describe pod                                                       Container termination details
      kubectl logs --previous                                                    Previous container logs


     Batch 13 – Revision tracker
        Revision progress                                                                                        0/16
               JVM architecture, JDK and JRE
               Heap, stack and Metaspace
               Garbage collection and G1GC/ZGC
               Java OutOfMemoryError and memory leaks
               RSS vs heap vs container memory
               OOMKilled Kubernetes troubleshooting
               Thread dumps and deadlocks
               Thread pool exhaustion
               JIT and JFR

https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

## Original PDF page 802

12/15/26, 6:48 PM                                                Interview Preparation Plan



               Direct buffers and native memory
               High CPU and high p99 latency
               Connection pool exhaustion
               Retries, timeouts and circuit breakers
               Idempotency in coupon redemption
               Kotlin coroutines and dispatcher starvation
               JVM observability with Prometheus and OpenTelemetry
       Batch 13 completed
     Overall additional preparation progress
     Batch               Topic                                                                Questions
     11                  AI/LLM-driven SRE and AIOps                                                  [REDACTED PHONE]                  Cassandra and distributed databases                                          [REDACTED PHONE]                  Java/Kotlin and JVM troubleshooting                                          35
                         Completed                                                             110 / 200
     Next: Batch 14 – Istio, Envoy and Advanced Service Mesh (Q111–Q140).
     We'll go deeper into Istio control-plane internals, Envoy, xDS, mTLS, authorization policies,
     traffic management, multi-cluster service mesh and real production 503 troubleshooting.
     You said:
                                                                                              Batch 14

     ChatGPT said:
     Batch 14 – Istio, Envoy and Advanced Service Mesh
       30 Questions Q111–Q140
     Rakuten Lead / Principal SRE Interview Preparation
     This batch covers advanced service mesh concepts, Istio architecture, Envoy internals, xDS
     APIs, mTLS, traffic management, multi-cluster service mesh, security and production
     troubleshooting.
https://chatgpt.com/share/6b213dd7-0318-83ec-84e3-23b7b35d6ec[REDACTED PHONE]/922

