# Instructional design and technical review

| Risk | Design response | Evidence to request |
|---|---|---|
| Memorizing commands | Predict before executing | Prediction versus output |
| Confusing subnet capacity | Count all interfaces | Correct boundary calculation |
| Confusing Layer 2/3 | Trunk error while physical link up | VLAN output and IP tests |
| Equating connectivity/security | Positive and negative ACL tests | Counters and service checks |
| Overclaiming OSPF model | Separate graph from actual protocol/timers | Device log when available |
| Proprietary simulator dependence | Python tasks on supported platforms | Unit tests |

Accessibility: text instructions, topology table, no color-only evidence. Provide CLI outputs as text. Pair tasks, grade individual reasoning.

Review protocol: map outcomes to submitted evidence; execute automated tests; inspect addressing and ACL table against config; adapt IOS examples to chosen model; run actual simulator before teaching; collect feedback and version changes. Device-lab results and learner outcomes are not invented.
