from dataclasses import dataclass
from ipaddress import ip_address, ip_interface, ip_network
import heapq

def subnet_info(cidr):
    net = ip_interface(cidr).network
    count = net.num_addresses - 2 if net.version == 4 and net.prefixlen < 31 else net.num_addresses
    return {"network": str(net), "address_count": net.num_addresses, "host_count": count,
            "last_address": str(net[-1])}

def route_lookup(destination, routes):
    addr = ip_address(destination)
    matches = [(ip_network(prefix), hop) for prefix, hop in routes
               if ip_network(prefix).version == addr.version and addr in ip_network(prefix)]
    return max(matches, key=lambda pair: pair[0].prefixlen)[1] if matches else None

def vlan_path_allowed(source_vlan, dest_vlan, trunk_lists):
    return source_vlan == dest_vlan and all(source_vlan in allowed for allowed in trunk_lists)

@dataclass(frozen=True)
class Rule:
    action: str
    source: str
    destination: str
    protocol: str = "ip"
    port: int | None = None

def acl_decision(rules, source, destination, protocol, port=None):
    s, d = ip_address(source), ip_address(destination)
    for index, r in enumerate(rules, 1):
        if s in ip_network(r.source) and d in ip_network(r.destination):
            if r.protocol in ("ip", protocol) and (r.port is None or r.port == port):
                return r.action, index
    return "deny", None

def shortest_path(edges, start, end):
    graph = {}
    for a, b, cost in edges:
        if cost < 0: raise ValueError("Link cost must be non-negative")
        graph.setdefault(a, []).append((b,cost))
        graph.setdefault(b, []).append((a,cost))
    queue = [(0, start, (start,))]
    seen = set()
    while queue:
        cost, node, path = heapq.heappop(queue)
        if node in seen: continue
        seen.add(node)
        if node == end: return cost, path
        for nxt, weight in graph.get(node, []):
            if nxt not in seen: heapq.heappush(queue,(cost+weight,nxt,path+(nxt,)))
    return None

OPS="10.20.0.64/27"
POLICY = [Rule("permit",OPS,"10.20.0.10/32","tcp",443),
          Rule("deny",OPS,"10.20.0.0/26"),
          Rule("deny",OPS,"10.20.0.96/28"),
          Rule("permit",OPS,"0.0.0.0/0")]

def main():
    print("Subnet:", subnet_info("10.20.0.70/27"))
    print("Longest-prefix:", route_lookup("10.20.0.70",[("0.0.0.0/0","default"),("10.20.0.64/27","local")]))
    print("VLAN normal / pruned:", vlan_path_allowed(20,20,[{10,20,99}]), vlan_path_allowed(20,20,[{10,99}]))
    for target, proto, port in [("10.20.0.10","tcp",443),("10.20.0.10","tcp",22),("10.20.0.11","udp",53),("10.20.0.97","tcp",22)]:
        print("ACL",target,proto,port,acl_decision(POLICY,"10.20.0.70",target,proto,port))
    edges=[("R1","R2",10),("R2","R3",10),("R1","R3",50)]
    print("Path:",shortest_path(edges,"R1","R3"))
    print("After failure:",shortest_path([edges[0],edges[2]],"R1","R3"))
if __name__ == "__main__": main()
