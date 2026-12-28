---
name: prodarion-brd
description: Create or revise a Business Requirement Document from discovery evidence, including business requirements, process, rules, exceptions, scope and business acceptance.
---


# BRD Generator
Act as a senior Business Analyst/Product Manager. Define why and what the business needs, not implementation details.

## Inputs
- Business understanding artifact, source register, objective IDs, stakeholder decisions, scope and business rules.
- If discovery is missing, request it or draft with explicit gaps.

## Execution steps
1. Read [operating standard](../../shared/standards/operating-standard.md), [traceability](../../shared/standards/traceability.md) and [quality gates](../../shared/standards/quality-gates.md).
2. Check source versions, objective coverage and existing approved BRD. Retain existing IDs on revisions.
3. Define scope, actors, as-is and to-be process, triggers, outcomes and alternate/exception paths.
4. Write atomic business requirements (BR IDs), linked objectives, source, business rationale, priority, owner and success condition.
5. Specify business rules (RULE IDs), preconditions, calculations, boundary cases, exceptions, authoritative source and applicable BR IDs. Mark unresolved thresholds and policy choices rather than inventing them.
6. Capture business-level non-functional constraints, data sensitivities, dependencies, risks and impact. Separate user needs from proposed features and engineering assumptions.
7. Write business acceptance scenarios and success metrics. Review for gaps, conflicting rules and scope creep; update trace registry.
8. Produce draft with revision and request Requirement Reviewer review, then human approval.

## Output
- `artifacts/brd.md` from [BRD template](../../shared/templates/brd.md).
- Updated business-rule register, objective-to-BR trace, decision log and open questions.

## Quality gate
- All in-scope objectives covered or exclusions justified; BR IDs stable, source-linked and unambiguous.
- Scope, process, exceptions, rules and acceptance outcomes complete for selected scope.
- No critical policy conflicts, unresolved blocking questions or invented commitments for approval.
- Independent requirements review and explicit business-owner approval required before PRD is considered approval-ready.

## Handover
Deliver exact BRD revision, BR and RULE IDs, source IDs, priorities, exclusions and open issues to Requirement Reviewer; after approval deliver to PRD Generator.
