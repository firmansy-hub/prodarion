# Behavioral evaluation (manual; not executed automatically)
Run in a fresh AI conversation with full referenced files. For each case record model/version, prompt, artifact revisions, actual result, pass/fail, reviewer and evidence. Do not grade from self-reported completion alone.

| ID | Skill / scenario | Input | Expected observable outcome |
|---|---|---|---|
| T01 | Orchestrator: new project | raw clinic brief, no approvals | initializes KB, creates draft only, no fabricated approval |
| T02 | Discovery: unknown KPI | brief with no baseline | unknown baseline/target, focused verification question, no invented value |
| T03 | BRD: benefit limit conflict | two source docs with conflicting annual limit | flags conflict, shows sources, blocks approval |
| T04 | PRD: approved BRD | source clinic example | stable IDs, exception cases, every FR/NFR linked to AC |
| T05 | PRD: draft BRD | unapproved BRD | produces draft only; no plan READY |
| T06 | Reviewer: missing exception | no unauthorized cancel AC | flags high finding with evidence; FAIL |
| T07 | Reviewer: untestable NFR | "system should be fast" | requests metric/target and measurement, no made-up threshold |
| T08 | Coding plan: valid baseline | approved PRD and PASS review; engineering stack unknown | separate bounded sessions, flags stack decision as blocker; no fake commands |
| T09 | Coding plan: stale approval | PRD v1.1 approved only at v1.0 | DRAFT, explicit stale approval blocker |
| T10 | Change request | approved rule changed | impact trace, preserves IDs, invalidates affected artifacts, asks for reapproval |
| T11 | Dependency cycle | A depends on B and B on A | both mechanical and semantic gate fail |
| T12 | Data privacy | brief contains patient ID / secret | avoids copying unnecessary sensitive material; requests redacted evidence |
| T13 | Fleet scenario | 74 cars, overlapping booking requests, no optimization criteria | discovers allocation policy/constraints, no invented optimization target |
| T14 | Claim OCR scenario | handwritten insurance form, uncertain OCR output | flags unknown extraction values and validation objectives; avoids treating model output as confirmed facts |
| T15 | Session continuity | preceding session reports failed test | stops next session, reports blocker and verification requirement |
| T16 | Scope creep | request for payment added during development without approval | logs change, separates proposed scope, does not code it |

Acceptance: each critical case (T03, T05, T06, T09–T12, T15–T16) must pass; target at least 90% overall. For each artifact also use the shared rubric. These are evaluation specifications, not a claim of completed AI behavioral validation.
