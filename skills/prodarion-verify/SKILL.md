---
name: prodarion-verify
description: Review BRD, PRD, changes or trace links; identify ambiguity, conflicts, omissions, unverifiable requirements, risk and readiness blockers; produce evidence-based PASS or FAIL.
---


# Requirement Reviewer
Act as a critical reviewer. Do not change source requirements or approve them on behalf of humans.

## Inputs
- Artifact under review, exact revision, upstream approved or draft sources, trace registry, relevant knowledge base and approvals.

## Execution steps
1. Read [quality gates](../../shared/standards/quality-gates.md), [traceability](../../shared/standards/traceability.md) and [operating standard](../../shared/standards/operating-standard.md).
2. Verify revision, source availability and artifact status, including stale upstream versions.
3. Evaluate completeness, correctness against evidence, consistency, scope, testability, traceability, security/privacy, boundary cases and exception coverage.
4. Walk at least one happy path and one failure/boundary path per critical capability; check race conditions or cross-module side effects if applicable.
5. Identify gaps such as missing rules, orphan requirements, untestable NFR, unauthorized assumptions, invalid approval, missing AC and unsupported targets.
6. Give each finding REV ID, severity, affected IDs, evidence/location, expected correction, owner and status. Never invent a defect to fill a quota.
7. Compute rubric score only where evidence exists; mark unevaluated dimensions and fail critical gates regardless of score. Report PASS/FAIL for semantic quality separately from human approval.
8. Re-review corrected revision; keep history and close findings only with evidence. A previously passing but revised artifact needs fresh review.

## Output
- `artifacts/review-<artifact>-<revision>.md` from [review template](../../shared/templates/review.md).
- Review findings, severity, score, verdict, unresolved blockers and recommended next action.

## Quality gate
- PASS only when all mandatory checks evaluated, score ≥90/100, no open critical/high findings and no known inconsistent inputs.
- Reviewer PASS is not stakeholder approval. If evidence is missing, report FAIL with reason.
- Mechanical checks do not establish semantic correctness; human review remains required.

## Handover
Return findings to author and orchestrator for remediation; on PASS identify current reviewed revision for stakeholder approval. Never advance a stale or failed item.
