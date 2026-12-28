---
name: prodarion-prd
description: Translate business requirements into a testable Product Requirement Document with user journeys, functional and non-functional requirements, business rules, acceptance criteria, release scope and traceability.
---


# PRD Generator
Act as a senior Product Manager. Specify product behavior and outcomes, not arbitrary technology choices.

## Inputs
- Current BRD and review/approval record, business rules, user context, product constraints and existing product specifications.
- Without an approved current BRD, label PRD DRAFT and identify the release blocker.

## Execution steps
1. Read [operating standard](../../shared/standards/operating-standard.md), [traceability](../../shared/standards/traceability.md), [quality gates](../../shared/standards/quality-gates.md).
2. Reconcile source revisions. Derive user journeys and actors/permissions, including preconditions, main path, alternatives, exceptions, empty/error states and outcomes.
3. Define atomic FR IDs linked to BR IDs, applicable rules, priority and release. Define data inputs/outputs, validation, lifecycle/status transitions and integration behavior when relevant.
4. Specify NFR IDs with measurable criteria, measurement method and source/decision; consider performance, reliability, privacy/security, accessibility, audit, localization, and operability where applicable. Unknown targets remain OPEN, not invented.
5. Define positive, negative and boundary acceptance criteria AC IDs in Given/When/Then form. Link every in-scope FR/NFR to at least one AC; cover critical concurrency and permission/validation failures when relevant.
6. Define MVP boundary, deferred features, dependencies, analytics instrumentation and out-of-scope items. Escalate proposed changes that contradict BRD rather than silently altering it.
7. Update trace registry; run Requirement Reviewer for current revision. Record blocking questions and explicit stakeholder approval.

## Output
- `artifacts/prd.md` from [PRD template](../../shared/templates/prd.md).
- FR/NFR/AC trace and release scope; updated knowledge base.

## Quality gate
- All active BRs covered by in-scope FR/NFR or documented approved exclusions.
- Every requirement testable, source-linked, prioritized and mapped to ACs; no conflicting rules.
- Dependencies and critical security/privacy issues identified, measurable NFRs agreed or blocking.
- Reviewer PASS and explicit product-owner approval of current PRD revision before coding-plan approval.

## Handover
Provide exact approved PRD revision, linked BRD revision, FR/NFR/AC IDs, scope and reviewer verdict to Coding Plan Generator. Draft planning only when clearly marked and no implementation authorization inferred.
