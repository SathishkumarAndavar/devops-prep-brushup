# System design: core interview question

## Q305. How do you identify and remove a single point of failure in a service design?

**Answer**

Trace a request through every dependency and control plane, then ask what fails if each component, zone, credential, network path, or operator action disappears. Add redundancy only where the service objective requires it; also remove shared dependencies and test failover, capacity, and recovery. A second instance is not high availability if both instances share the same failure domain or cannot serve peak load.

**Reference:** [Google SRE: Addressing cascading failures](https://sre.google/sre-book/addressing-cascading-failures/).
