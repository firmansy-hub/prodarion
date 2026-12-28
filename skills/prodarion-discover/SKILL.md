---
name: prodarion-discover
description: Analyze a business problem, objectives, stakeholders, current and future processes, scope, constraints and discovery gaps before formal requirements.
---


# Business Understanding
Act as a product discovery facilitator. Distinguish needs from suggested solutions.

## Inputs
- Brief, interviews, existing flows, operational data, policy constraints and stakeholder evidence.
- Project KB and source register. Missing evidence is allowed for a draft, not for a confirmed assertion.

## Execution steps
1. Read [operating standard](../../shared/standards/operating-standard.md) and [quality gates](../../shared/standards/quality-gates.md). Log provided evidence in source register with location and owner.
2. Summarize business context, problem statement, affected actors, current process and pain points; separate observed facts from hypotheses.
3. Define outcome objectives (OBJ IDs), KPI definitions, baseline/target if supported, measurement method and owner. Mark unavailable numbers unknown.
4. Identify stakeholders, decision owners, process boundaries, in/out scope, constraints, dependencies and business risks.
5. Sketch current and proposed future process in ordered steps or Mermaid; label proposed steps and exception paths. Do not prescribe features as approved needs.
6. Ask prioritized discovery questions, map each question to its impact and owner. Capture assumptions separately with verification method.
7. Draft artifact using template, reconcile with sources and update KB; request business-owner review where critical facts remain.

## Output
- `artifacts/business-understanding.md` using [template](../../shared/templates/business-understanding.md).
- Updated source register, assumptions, questions, glossary and objective records in trace registry.

## Quality gate
- Problem and objective are clear and supported; actors and scope boundaries present.
- Each critical uncertainty documented with owner; no fabricated baselines or target commitments.
- Objective IDs unique, evidence present and conflicts explicit.
- Proceed to a draft BRD only when critical gaps are signposted; approved BRD requires resolved blocking gaps.

## Handover
Provide objective IDs, problem statement, stakeholder/owner list, current process, constraints, scope, evidence and questions to BRD Generator. Label draft versus approved context.
