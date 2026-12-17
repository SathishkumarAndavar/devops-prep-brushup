# Java and JVM: core interview question

## Q337. What is the difference between the JVM heap and thread stacks?

**Answer**

The heap holds objects and is managed by the garbage collector; it is generally shared by application threads. Each thread has a stack for frames, local variables, and call state. Heap pressure can cause allocation and GC pauses, while deep recursion or excessive thread stacks can exhaust process memory. Diagnose with GC logs, heap/thread dumps, and container-aware memory metrics.

**Reference:** [Java Virtual Machine Specification](https://docs.oracle.com/javase/specs/jvms/se21/html/).
