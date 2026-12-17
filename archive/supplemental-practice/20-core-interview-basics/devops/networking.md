# Networking: core interview question

## Q303. When would you choose TCP over UDP, and what guarantees does each provide?

**Answer**

TCP provides a reliable, ordered byte stream with retransmission and congestion control; an application does not receive message boundaries. UDP sends independent datagrams without built-in delivery, ordering, or congestion guarantees. Choose based on application requirements: TCP is common for web APIs and databases, while UDP can suit latency-sensitive or application-controlled protocols. UDP applications still need responsible congestion and loss handling.

**Reference:** [RFC 9293: Transmission Control Protocol](https://www.rfc-editor.org/rfc/rfc9293).

## Q350. How many usable IPv4 addresses are in a subnet, and why do cloud counts differ?

**Answer**

For a conventional IPv4 `/24`, there are 256 total addresses; excluding the network and broadcast addresses leaves 254 in the traditional host model. Cloud platforms reserve additional addresses for their own networking functions: for a `/24`, AWS and Azure leave 251 assignable addresses, while Google Cloud leaves 252 in the primary range. Always calculate from the actual prefix and consult the provider's reservation rules; `/31` point-to-point links and IPv6 have different rules.

**References:** [AWS subnet sizing](https://docs.aws.amazon.com/vpc/latest/userguide/subnet-sizing.html), [Google Cloud subnet ranges](https://cloud.google.com/vpc/docs/subnets#valid-ranges), and [Azure virtual network FAQ](https://learn.microsoft.com/azure/virtual-network/virtual-networks-faq).

## Q351. What does CIDR notation tell you about an IP network?

**Answer**

CIDR writes an address and prefix length, such as `192.0.2.0/24`; the prefix length says how many leading bits identify the network, and the remaining bits identify addresses within it. For IPv4, a `/24` has `2^(32-24) = 256` total addresses. CIDR supports flexible subnet sizing and route aggregation; check that a proposed range is aligned, large enough, and does not overlap connected networks.

**Reference:** [RFC 4632: Classless Inter-domain Routing](https://www.rfc-editor.org/rfc/rfc4632).

## Q352. What are the seven OSI layers, and how are they useful in troubleshooting?

**Answer**

From lowest to highest: Physical, Data Link, Network, Transport, Session, Presentation, and Application. The model is a troubleshooting aid, not a strict description of every modern protocol. Work upward from link and IP reachability through routing, TCP/UDP ports, TLS/session behavior, and application protocol responses; collect evidence at the layer where the failure occurs rather than assuming an application error is a network outage.

**Reference:** [Cloudflare: The OSI model](https://www.cloudflare.com/learning/ddos/glossary/open-systems-interconnection-model-osi/).

## Q384. How does `traceroute` discover the network path to a destination?

**Answer**

`traceroute` sends probes with an IP TTL (IPv4) or hop limit (IPv6) that starts low and increases one hop at a time. Each router decrements it; when it reaches zero, the router may return an ICMP Time Exceeded message, letting the tool report that hop and round-trip time. Probes continue until the destination responds or a limit is reached. Implementations can use UDP, ICMP Echo, or TCP probes.

An asterisk means no matching response arrived before timeout, not necessarily that the router or path is down: firewalls may filter or rate-limit probes, and load balancing can make successive probes take different paths. Traceroute reveals a partial path from one vantage point; it does not prove application reachability or show the return path.

**References:** [RFC 792: ICMP](https://www.rfc-editor.org/rfc/rfc792) and [`traceroute` manual](https://man7.org/linux/man-pages/man8/traceroute.8.html).

## Q392. In a `192.0.2.0/24` subnet, why are `.0` and `.255` usually not host addresses?

**Answer**

The `/24` prefix leaves 8 host bits, so the block contains `2^8 = 256` addresses from `192.0.2.0` through `192.0.2.255`. In the conventional IPv4 subnet model, `.0` identifies the network and `.255` is its directed-broadcast address, leaving `.1` through `.254` as 254 host addresses. A gateway is often assigned one of those host addresses (commonly `.1`), but `.1` is not a universal CIDR rule.

Cloud providers reserve additional addresses for routing, DNS, or platform use, so fewer than 254 may be assignable. `/24` is only an example: CIDR can use any valid prefix length, and `/31`, `/32`, IPv6, and provider-managed ranges have different allocation rules. Calculate from the actual prefix and consult the provider's subnet documentation.

**References:** [RFC 4632: CIDR](https://www.rfc-editor.org/rfc/rfc4632), [AWS subnet sizing](https://docs.aws.amazon.com/vpc/latest/userguide/subnet-sizing.html), [Google Cloud subnet ranges](https://cloud.google.com/vpc/docs/subnets#valid-ranges), and [Azure virtual network FAQ](https://learn.microsoft.com/azure/virtual-network/virtual-networks-faq).
