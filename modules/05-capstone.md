# 05 — Integrated change and troubleshooting capstone

**Time:** 3 hours. Team of two; each submits individual diagnosis.

Simulated campus loses access to designated HTTPS server from Operations. Engineering reaches it. Management remains restricted. Instructor injects one fault: wrong Operations subnet mask, VLAN 20 pruned, missing route, or ACL order mismatch.

1. Baseline: interface status, VLAN/trunk, addresses, gateway reachability, routing table, ACL counters.
2. Distinguish failure domains; select test that discriminates between hypotheses rather than changing several variables.
3. Record expected result, actual observation, inference and next action.
4. Make one reversible change; retain before/after configuration.
5. Test authorized HTTPS, denied SSH, management restriction, local VLAN connectivity and restore operation.
6. Produce root-cause memo and rollback plan.

| Evidence item | Minimum acceptance |
|---|---|
| Address plan | No overlap; gateway and capacity checked |
| Access | VLAN membership and trunk evidence |
| Routing | Next-hop and prefix justified |
| Security | Positive AND negative tests with counters |
| Change control | Diff, validation and rollback |

Optional extension: map manually collected device output to structured JSON inventory. Explain configuration intent versus operational state. No real institution network or credentials.
