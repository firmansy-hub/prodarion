# New product
1. Initialize project KB; register brief and sources. Run Business Understanding; confirm context (G0).
2. Draft BRD; invoke Requirement Reviewer; address findings and obtain approval of exact revision (G1).
3. Draft PRD from that BRD; check trace coverage; review and obtain approval (G2).
4. Generate coding plan and separate session files; confirm engineering feasibility and plan baseline (G3).
5. For each session, pass only relevant artifacts and prior completion evidence to coding agent; verify tests/acceptance and stop (G4). No next session if blocking issue.
6. Update project state after every stage; archive superseded versions. If approval is unavailable, return DRAFT and decision request rather than simulating approval.
Example prompt: "Use prodarion-core for project dental-booking. Start discovery from this brief. Stop after BRD draft and list unanswered questions."
