# 03 — Routing, OSPF and failure domains

**Time:** 3 hours.

Connected routes exist when interfaces are operational. Static routes are manually specified and useful for predictable destinations. Dynamic protocols exchange reachability; OSPF forms adjacencies and computes shortest paths from link-state information. OSPF cost is not hop count. Use one area initially; do not infer full OSPF behavior from a graph algorithm.

## Worked cost example

R1--R2 = 10, R2--R3 = 10, R1--R3 = 50. R1 prefers R1-R2-R3 (cost 20). When R2-R3 fails, alternate direct link has cost 50. Real convergence depends on timers, propagation and implementation; this calculation does not measure outage time.

Run the model and explain path and cost before/after removing the edge. Set interface OSPF cost in optional three-router device topology with one area and separate /30 transit networks. Verify neighbors using show ip ospf neighbor, learned routes via show ip route ospf, and forwarding via traceroute. Shut a lab transit interface, observe changed state, restore it. Record only observed timings.

## Route selection workshop

- Connected and static administrative preference versus dynamic information.
- Longest-prefix forwarding versus administrative distance and metric.
- Default route for a stub network versus a specific branch prefix.
- IPv6 static route and Neighbor Discovery.
- First-hop redundancy: a virtual default gateway can survive eligible gateway failure; it does not repair upstream routing or switch isolation.

If neighbors are missing, check interfaces, addresses, subnet, area, timers and authentication settings. If adjacency exists but route absent, check advertised networks, prefix and route preference. Do not restart every protocol before collecting evidence.

**Assessment:** calculate shortest paths by hand, compare model, and explain how redundancy may fail if both paths traverse one shared switch.
