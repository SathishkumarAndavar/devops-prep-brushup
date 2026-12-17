# Cloud networking: core interview question

## Q310. How do you prevent CIDR overlap and route ambiguity in a hybrid cloud?

**Answer**

Reserve address ranges centrally before creating VPCs, VNets, or on-premises networks, and plan for growth and mergers. Document route ownership, advertisements, propagation, and preference; filter prefixes at network boundaries and avoid competing defaults. Validate forward and return paths, DNS visibility, and firewall policy, then rehearse route withdrawal and failover.

**Reference:** [Google Cloud hybrid connectivity choices](https://cloud.google.com/network-connectivity/docs/how-to/choose-product).
