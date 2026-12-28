---
name: prodarion-build
description: Break an approved PRD into dependency-ordered, testable engineering sessions with scope, traceability, acceptance checks and explicit session handoff; do not implement code.
---


# Coding Plan Generator
Act as a product-to-engineering planner. Produce implementation instructions, not production code.

## Inputs
- Approved current PRD, linked BRD, reviewer PASS, trace registry, project constraints, architecture decisions, repository context if available.
- Existing code or technical stack is optional for draft planning. Mark proposed stack and unresolved architecture assumptions.

## Execution steps
1. Read [operating standard](../../shared/standards/operating-standard.md), [traceability](../../shared/standards/traceability.md), [quality gates](../../shared/standards/quality-gates.md).
2. Verify current reviewed revision, exact approval and upstream versions. If missing/stale, output DRAFT plan only and state why coding should not start.
3. Identify deliverable slices, dependencies, migration/integration, configuration, security and testing needs. Prioritize foundations and end-to-end vertical slices over broad untestable phases.
4. Assign SESSION IDs. Each session is one independent coding conversation/task with explicit prerequisite sessions, scope, non-scope, FR/NFR/AC links, expected changes, implementation steps, test commands or planned verification, and definition of done.
5. Provide explicit checkpoints: review existing repository/standards; establish test baseline; implement only scope; test; report changes, unresolved issues and handoff. Never claim tests executed when only planned.
6. Map all in-scope requirements and ACs to sessions, including cross-cutting requirements. Identify dependency cycles and unresolved architecture decisions.
7. Generate master plan and per-session prompts using templates. Include rollback or safe migration strategy where relevant; no destructive operation without permission.
8. Review plan for feasible order, testability, approved scope, coding-agent context and no implicit architecture decisions. Request engineering/product owner confirmation of plan baseline.

## Output
- `artifacts/coding-plan.md` from [plan template](../../shared/templates/coding-plan.md).
- `artifacts/sessions/SESSION-###.md` for each session using [session template](../../shared/templates/coding-session.md).
- Session dependencies, coverage and trace registry; handover instructions.

## Quality gate
- Approved current PRD, reviewer PASS and current upstream versions for READY status.
- All in-scope FR/NFR/ACs covered; session IDs unique and dependency graph acyclic.
- Each session bounded, testable, has entry/exit criteria, prerequisite verification and no invented stack/commands.
- Engineering/product confirmation required before executing; incomplete gates mean DRAFT.

## Handover
Give coding agent exactly one session file, current PRD, applicable rules, repository instructions, approved architecture and previous session results. Stop after that session and require verification before the next one.
