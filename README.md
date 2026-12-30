# CCNA Networking Labs — Switching, Routing, Security and Automation

**Dr. Gönül Altay | Cisco Networking Academy Instructor | Computer Engineer**

Original instructional portfolio for vocational, undergraduate and continuing technical education. Learners progress from packet forwarding to enterprise network design, then defend configuration decisions with troubleshooting evidence.

## Instructor background

- CCNA Routing & Switching modules (2019): Introduction to Networks, Routing & Switching Essentials, Scaling Networks and Connecting Networks.
- CCNA-2 (Switching, Routing & Wireless) Train-the-Trainer (2020; course 3.02.03.02.041).
- CCNA-3 (Enterprise Networking, Security & Automation) Train-the-Trainer (2021; course 3.02.03.02.042).
- Cisco Networking Academy instructor; professional background in computer engineering and vocational technical education.

These are training and instructor-training activities, not a claim of an active Cisco examination certification. This repository is independent educational material, not official Cisco courseware.

## Learning pathway

| Module | Hours | Demonstrable outcome |
|---|---:|---|
| [01 — Addressing and forwarding](modules/01-addressing.md) | 3 | Design IPv4/VLSM and IPv6 plans; justify route selection |
| [02 — Switching and wireless](modules/02-switching.md) | 3 | Diagnose VLAN, trunk, STP, LACP and wireless access issues |
| [03 — Routing and resiliency](modules/03-routing.md) | 3 | Compare static and OSPF routing and predict paths after failure |
| [04 — Services and security](modules/04-security.md) | 3 | Verify DHCP, NAT, ACL, SSH, logging and management segregation |
| [05 — Integrated troubleshooting](modules/05-capstone.md) | 3 | Record evidence and test least-privilege connectivity |

## Practical work

- [Enterprise lab topology and address plan](labs/topology.md)
- [Original IOS-style configuration examples](labs/configs/)
- [Executable network logic lab](src/network_lab.py)
- [Instructor assessment and worked answers](instructor/assessment.md)
- [Technical review and pedagogy](instructor/review.md)
- [Verification evidence](evidence/)

## Reproduce

Python 3.10+; no external package, device account or internet connection required.

    python -m src.network_lab
    python -m unittest discover -s tests -v

The Python models are teaching abstractions, not packet-level emulators. IOS-style configurations are examples for an instructor-created isolated Packet Tracer or virtual IOS lab; interface naming, syntax and feature support must be verified. No live hardware or Packet Tracer execution is claimed.

## References

- [Cisco CCNA exam information](https://www.cisco.com/site/us/en/learn/training-certifications/exams/ccna.html)
- [Cisco CCNA topics](https://learningnetwork.cisco.com/s/ccna-exam-topics)
- [RFC 4632: CIDR](https://www.rfc-editor.org/rfc/rfc4632)
- [RFC 2328: OSPFv2](https://www.rfc-editor.org/rfc/rfc2328)
- [RFC 8200: IPv6](https://www.rfc-editor.org/rfc/rfc8200)
- [Cisco Networking Academy](https://www.netacad.com/)

All scenarios, code and assessments are original educational examples. External resources are linked rather than copied.
