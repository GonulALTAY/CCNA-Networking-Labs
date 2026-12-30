# 01 — Addressing, encapsulation and forwarding

**Prerequisites:** binary arithmetic; basic OS networking. **Time:** 3 hours.

Ethernet delivers frames on a local link; IP delivers packets across networks. A switch learns source MAC addresses and forwards based on destination MAC. A router selects a next hop by destination prefix and replaces the link-layer header for the next link. A client sends off-subnet traffic to its default gateway. ARP resolves IPv4 next-hop addresses; IPv6 uses Neighbor Discovery, not ARP.

TCP provides ordered byte-stream delivery with retransmission; UDP provides datagrams without transport-level delivery guarantees. DNS can use UDP or TCP. Do not diagnose application reliability from protocol name alone.

Compare access/distribution hierarchy with spine-leaf: campus designs commonly aggregate access segments; a spine-leaf fabric gives leaf-to-leaf paths through spines. Virtual switches and VRFs logically separate forwarding domains, not physical cabling.

## VLSM exercise

Allocate a private /24 for engineering (62 IP interfaces), operations (30), management (14), and a two-endpoint transit. Allocate largest first. Network and broadcast addresses are excluded for conventional IPv4 LANs.

| Segment | Prefix | Gateway | Host capacity |
|---|---|---|---:|
| Engineering | 10.20.0.0/26 | 10.20.0.1 | 62 |
| Operations | 10.20.0.64/27 | 10.20.0.65 | 30 |
| Management | 10.20.0.96/28 | 10.20.0.97 | 14 |
| Transit | 10.20.0.112/30 | R1 .113, R2 .114 | 2 |

Capacity includes gateway addresses; 62 end devices plus gateway require a /25. For documentation-only IPv6 use 2001:db8:20:10::/64 and 2001:db8:20:20::/64 per LAN. Global unicast and link-local addressing are distinct; a link-local next hop needs outgoing interface context. IPv6 has no broadcast; multicast provides discovery functions.

## Lab workflow

1. Given host 10.20.0.70/27, derive network, mask, broadcast and gateway; verify with subnet_info().
2. Predict ARP targets for 10.20.0.71 and 10.20.0.10. Explain why the second uses the gateway.
3. Compare routes 10.20.0.0/16, 10.20.0.64/27 and 0.0.0.0/0 for .70. The /27 wins regardless of list order; administrative distance and metrics matter among competing routes to a prefix, not instead of longest-prefix matching.
4. In the device lab, inspect show ip interface brief, show ip route, show ipv6 route, show arp, then test same-segment and routed reachability. Record interface state and addresses before changing any.
5. Negative test: set host to wrong /26 mask, predict on-link decisions and restore /27.

**Exit ticket:** Explain why a successful gateway ping does not establish DNS, application ports or remote routing functionality.

Boundary check for the mask error: 10.20.0.70/26 incorrectly treats 10.20.0.97 as on-link; the correct /27 sends that destination via the gateway. The resulting ARP/forwarding behavior can differ even though the client still reaches its own gateway.
