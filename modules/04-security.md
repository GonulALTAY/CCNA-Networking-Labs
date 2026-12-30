# 04 — IP services and network security

**Time:** 3 hours.

DHCP assigns host addressing options; a relay forwards requests across routed boundaries. DNS maps names to records; test address reachability separately from name resolution. NAT translates address information at a boundary; overload can share an address using transport identifiers. NAT is not equivalent to a firewall. NTP provides time alignment for monitoring; syslog carries event records, with transport and reliability varying by configuration.

## Policy design

Allow Operations (10.20.0.64/27) to reach only Engineering test server (10.20.0.10) on TCP/443. Deny other new Operations-to-Engineering and Operations-to-management traffic; allow other destinations in simplified exercise. Place extended ACL inbound on Operations subinterface. ACLs use first match and implicit deny; they are stateless unless another mechanism provides state. Replies traverse a different direction in this topology.

| Source | Destination | Protocol/port | Expected |
|---|---|---|---|
| 10.20.0.70 | 10.20.0.10 | TCP/443 | Permit |
| 10.20.0.70 | 10.20.0.10 | TCP/22 | Deny |
| 10.20.0.70 | 10.20.0.11 | UDP/53 | Deny |
| 10.20.0.70 | 10.20.0.97 | TCP/22 | Deny |

Inspect show access-lists and show ip interface and compare counters after controlled traffic. Never rely on ping alone to prove TCP policy. For actual deployment define DHCP/DNS, monitoring, updates, return traffic and exceptions explicitly; this is not production policy.

## Device management

Use SSH rather than Telnet; authenticated management with lab-only secrets or managed AAA. Restrict management to dedicated subnet, disable unused ports, establish logging and secure backups. For DHCP snooping and dynamic ARP inspection, discuss trusted uplinks, binding dependencies and legitimate-device disruption. Do not enable features on real networks without validation.

Run ACL logic tests and compare expected decisions to IOS example. Explain first-match ordering by inserting broad allow before denies in model. Restore rule order. Optional isolated NAT lab: add third router representing external test segment (documentation ranges only), configure inside/outside, scope NAT, inspect translations, confirm denied service remains denied.

**Exit ticket:** one validation per service (DHCP, DNS, NAT, NTP, syslog, SSH), including negative test.
