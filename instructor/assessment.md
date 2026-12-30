# Assessment instruments and answer guidance

## Diagnostic quiz

1. What does switch learn upon receiving a new source MAC? (Source MAC and ingress port.)
2. Is /27 sufficient for 31 host interfaces? (No, 30 in conventional LAN.)
3. Why might a gateway be reachable while a web server is unavailable? (Routing, ACL, DNS, application, server, return path.)
4. Does NAT replace an ACL? (No.)
5. Purpose of STP? (Loop-free forwarding with feasible redundancy.)

## Practical rubric (100 points)

| Criterion | Points | Full credit |
|---|---:|---|
| Addressing and subnet rationale | 15 | Correct prefixes, gateways, capacity and IPv6 reasoning |
| VLAN/trunk | 20 | Correct segmentation, trunk evidence and STP explanation |
| Routing and resilience | 20 | Next-hop selection, path and failure analysis |
| Services and ACL | 20 | Correct ordering, scoped management and positive/negative tests |
| Troubleshooting evidence | 15 | Hypothesis, before/after observations, single change |
| Documentation | 10 | Topology, settings, tests and rollback |

Full credit: correct measurable evidence; half: partial result with correct reasoning; zero: no evidence.

## Worked cases

- /27 mask 255.255.255.224, usable .65–.94, broadcast .95.
- VLAN 20 pruned at either traversal: no VLAN 20 forwarding on trunk; physical link may carry VLAN 10.
- OSPF graph: 20 initially, 50 after edge failure.
- ACL: HTTPS matches entry 1; SSH matches entry 2. Broad allow before denies violates isolation.
- Capstone: missing route and ACL deny can appear similar; compare route lookup and counters.

Use post-course equivalent scenario with different subnets and fault; report outcomes only after authentic assessment.
