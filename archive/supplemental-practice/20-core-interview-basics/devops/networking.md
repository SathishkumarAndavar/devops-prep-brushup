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
