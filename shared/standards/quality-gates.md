# Quality gates and review rubric
| Gate | Entry evidence | Pass condition | Human decision |
|---|---|---|---|
| G0 Discovery | User brief/source evidence | Clear problem, actor, scope, objectives, gaps | Confirm context |
| G1 BRD | Discovery | Source-linked BRs, rules, scope, exceptions; reviewer PASS | Business owner approves exact BRD revision |
| G2 PRD | Approved current BRD | Testable FR/NFR/AC, trace, risks, exceptions; reviewer PASS | Product owner approves exact PRD revision |
| G3 Plan | Approved current PRD and G2 PASS | All requirements mapped, no dependency cycles, bounded sessions | Engineering/product owner confirms plan and coding start |
| G4 Session handover | READY plan, preceding session verification | Session acceptance and tests performed; open blockers stated | Authorized lead permits next session |

Mandatory blocking conditions: conflicting approved source; missing or stale required approval; unverified critical business rule; orphan active requirement at a completed stage; unresolved critical/high finding; missing critical AC; missing safety/privacy/security decision; dependency cycle. Drafts may continue but must state blockers. PASS review is semantic assessment, not authorization.

Review rubric (100): completeness 25, correctness to source 25, consistency 15, traceability 15, testability/actionability 10, uncertainty control 10. Score each dimension using evidence and record justification. All must be evaluated; PASS ≥90, no critical/high issues. Severity: Critical = material safety, security, financial or core business correctness failure; High = blocks core scope or implementation/testability; Medium = substantial but nonblocking after agreed mitigation; Low = clarification or formatting. Record risk owner and mitigation for accepted medium/low issues. Never allow score to override gate blockers.
