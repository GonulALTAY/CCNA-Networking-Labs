# 02 — VLANs, trunks, loop prevention and wireless

**Time:** 3 hours. Start with the [topology](../labs/topology.md).

Access ports associate untagged endpoint traffic with a VLAN. An 802.1Q trunk transports multiple VLANs between infrastructure devices. Trunk native VLAN settings must be consistent; allowed VLAN lists must cover required paths. Each VLAN is a broadcast domain; inter-VLAN communication requires Layer 3 forwarding.

Redundant Layer 2 paths can loop broadcasts and destabilize MAC tables. STP selects a root and loop-free active topology; a blocked/discarding port provides redundancy. LACP negotiates a logical link group; member speed, duplex and switching settings must be compatible. A port-channel is one logical STP path, not two independent forwarding paths.

| Task | Verification | Expected evidence |
|---|---|---|
| Create VLANs 10, 20, 99 | show vlan brief | Correct access ports |
| Permit 10,20,99 on trunk | show interfaces trunk | Active and allowed list match |
| Introduce VLAN pruning error | show interfaces trunk | VLAN 20 absent while link is up |
| Restore trunk | show interfaces trunk | VLAN 20 restored |
| Evaluate redundant topology | show spanning-tree vlan 10 | Root and port roles documented |
| Inspect EtherChannel | show etherchannel summary | Compatible bundled members |
| Compare SSID-to-VLAN design | controller/AP settings | Staff and guest traffic separated |

Use two switches, two access endpoints on VLAN 10; then change one endpoint to VLAN 20. Local switching fails across VLANs without routing. Use vlan_path_allowed() for simplified pre-check. Confirm with pings and VLAN table evidence in the simulator.

## Wireless

An AP bridges clients into the LAN; a controller may centralize policies. Radio performance depends on channel plan, density, interference and signal quality. Use non-overlapping channels consistent with regulations and channel width. Distinguish authentication/association from DHCP and routing. Map staff SSID to staff VLAN and isolated guest SSID to a restricted segment. Prefer strong supported enterprise authentication; do not use production credentials.

Do not disable STP to make a broken redundant topology appear functional. Verify physical link, VLAN membership, trunk, STP role, MAC learning and finally Layer 3. A successful ping does not prove VLAN policy.

**Submission:** switch outputs before/after pruning, diagram annotated with VLANs, justification of root placement.
