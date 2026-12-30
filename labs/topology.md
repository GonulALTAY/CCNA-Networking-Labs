# Original campus topology

    Engineering server (VLAN 10) --- S1 --- R1 --- R2 --- Branch
                                      |
                                802.1Q trunk
                                      |
    Operations PC (VLAN 20) ------ S2 --- Management PC (VLAN 99)

| Node/interface | Address/VLAN |
|---|---|
| Engineering server | 10.20.0.10/26, GW 10.20.0.1 |
| Operations PC | 10.20.0.70/27, GW 10.20.0.65 |
| Management PC | 10.20.0.100/28, GW 10.20.0.97 |
| S1/S2 management | 10.20.0.98/.99 /28, GW 10.20.0.97 |
| R1 g0/0.10/.20/.99 | 10.20.0.1/26, .65/27, .97/28 |
| R1 g0/1 / R2 g0/0 | 10.20.0.113/30, .114/30 |
| R2 g0/1 | 10.30.0.1/24 |

Wiring: S1 g0/1 to R1 g0/0; S1 g0/2 to S2 g0/1; S1 f0/1 to Engineering; S2 f0/1 to Operations; S2 f0/2 to Management. IOS syntax and interfaces vary. Manually assign endpoint IPs first. Add OSPF branch routing, then ACL. Test application connectivity only if lab includes HTTPS service.

Expected: both PCs reach their gateways; branch prefix appears on R1 as OSPF, campus prefixes on R2. Operations-to-server TCP/443 permitted, SSH and management subnet denied. Verify control-plane management separately. DHCP extension optional, not needed for static addressing. Configurations are instructional, not hardened production templates.
