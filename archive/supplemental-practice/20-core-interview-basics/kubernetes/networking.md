# Kubernetes networking: core interview question

## Q318. How do ClusterIP, NodePort, and LoadBalancer Services differ?

**Answer**

ClusterIP provides a stable virtual IP reachable inside the cluster. NodePort exposes a port on cluster nodes, while LoadBalancer asks the environment or cloud integration to provision an external or internal load-balancing path. A Service selects endpoints; readiness, network policy, routing, firewall rules, and the implementation behind the Service type still determine reachability.

**Reference:** [Kubernetes Services](https://kubernetes.io/docs/concepts/services-networking/service/).

## Q369. How do kube-proxy iptables and IPVS modes implement Kubernetes Services?

**Answer**

In iptables mode, kube-proxy programs netfilter rules to select Service backends and apply packet handling. In IPVS mode, it programs Linux IPVS virtual servers for Service load balancing, while still relying on other kernel networking rules for parts of the datapath. The two modes differ in implementation and operational behavior, not in the Kubernetes Service API. Newer Kubernetes versions also offer nftables mode; clusters using eBPF datapaths may replace kube-proxy entirely. Check the cluster version, kube-proxy configuration, CNI, and node rules before troubleshooting or changing modes.

**Reference:** [Kubernetes virtual IPs and proxy modes](https://kubernetes.io/docs/reference/networking/virtual-ips/).

## Q345. What are the main Kubernetes Service types, and when do you use each?

**Answer**

`ClusterIP` provides the default in-cluster virtual IP; `NodePort` exposes a port on eligible nodes; `LoadBalancer` asks the platform or cloud integration to provision a load balancer; and `ExternalName` returns a DNS CNAME to an external hostname instead of proxying traffic. A headless Service (`clusterIP: None`) is a discovery pattern, not a separate Service type. Ingress and Gateway API are separate routing resources. Confirm the provider's implementation, health checks, firewall rules, and exposure scope.

**Reference:** [Kubernetes Services](https://kubernetes.io/docs/concepts/services-networking/service/).
