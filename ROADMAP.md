# Prodarion skill development and product roadmap

Prodarion helps teams turn a business problem into reviewed requirements and a sequence of engineering sessions. The proposed next step is to test the six existing skills against realistic decisions before adding six more.

**Status** — v1.0.1 adds Claude Code marketplace packaging to the v1.0.0 baseline. Native installation remains to be verified. All later versions, skill names, and completion criteria below are proposals. Release dates and implementation scope remain open.

## Development roadmap

| Version | Focus | Deliverables | How to assess readiness |
| --- | --- | --- | --- |
| v1.0.0 · Available | Core framework | Core, Discover, BRD, PRD, Verify, and Build, supported by shared templates, traceability rules, and CI | The structural validator and 16 unit tests pass on the baseline. AI behavior still needs evaluation. |
| v1.1 · Proposed | Framework hardening | Evaluate existing skills, improve validation, simplify project setup, and document platform setup | Meet the [v1.1 checks](#v11-validation-plan) and publish evidence for each tested configuration. |
| v1.2 · Proposed | Product management expansion | Introduce the [six proposed skills](#proposed-skills-for-v12) in two groups | Each skill produces a reviewable artifact from a sample brief, identifies missing evidence, and hands off without losing requirement IDs or approval status. |
| v2.0 · Proposed | Multi-agent framework | Add orchestration, platform adapters, automated evaluation, and shared project state | Replay the same scenario sequentially and through an adapter. Compare trace coverage, approval decisions, and recovery after an interrupted session. |
| v3.0 · Proposed | AI product management workspace | Combine a project dashboard, requirements management, development monitoring, and a project knowledge base | A product owner can trace an objective to a session, see blockers, and inspect the impact of a changed requirement without exposing another project's data. |

## v1.1 validation plan

1. **Evaluate model behavior.** Run all 16 [manual scenarios](tests/manual-scenarios.md) in fresh conversations. Record model version, prompt, artifact revisions, actual outcome, reviewer, and evidence. Follow the existing target of at least 90% overall (15 of 16) with every critical case passing.
2. **Check document consistency.** Extend the [validator](scripts/validate.py) to flag missing or inconsistent IDs across Markdown and the JSON trace registry. Test with one matching pair and one deliberately mismatched pair. Keep business correctness and approval decisions with reviewers.
3. **Simplify initialization.** Create a new project from the [knowledge base template](projects/_template/), populate its project ID and initial state, and verify that repeating setup leaves existing work intact.
4. **Verify platform setup.** Document the steps tested for Codex, Claude Code, and ChatGPT in the [setup guide](docs/platform-setup.md). Record whether shared resources resolve, whether context survives a handoff, and which steps require manual input. Mark untested configurations explicitly.

## Proposed skills for v1.2

### Group A — Decide what to build

| Proposed skill | Decision it supports | Expected output and handoff |
| --- | --- | --- |
| `prodarion-strategy` | Which customer problem fits the product vision and business model? | A strategy brief with target segments, market evidence, positioning, business model assumptions, and outcome measures. Pass confirmed objectives and open hypotheses to Discover. |
| `prodarion-prioritize` | Which candidate features belong in the MVP? | A ranked backlog with rationale, dependencies, and deferred items. Use RICE when estimates are supported, MoSCoW for scope decisions, or a value–effort comparison for early exploration. Flag missing inputs before scoring. |
| `prodarion-roadmap` | In what order should the team deliver outcomes? | A release plan linking objectives and prioritized work to milestones, dependencies, and decision owners. Mark dates as tentative until confirmed. Feed the selected scope into BRD and PRD work. |

### Group B — Prepare for implementation and acceptance

| Proposed skill | Decision it supports | Expected output and handoff |
| --- | --- | --- |
| `prodarion-ux` | How will each actor complete a task or recover from an error? | User journeys, information architecture, and screen states covering success, empty results, errors, and permissions. Link each critical interaction to PRD requirements and acceptance criteria. |
| `prodarion-architecture` | Which technical choices must engineering resolve before planning sessions? | A system context diagram, data model, integration contracts, and decision records covering alternatives and trade-offs. Pass confirmed decisions and unresolved constraints to Build. |
| `prodarion-qa` | How will the team demonstrate that the product meets the agreed requirements? | A test plan, positive and negative cases, regression coverage, and user acceptance testing (UAT) scenarios mapped to acceptance criteria and sessions. Distinguish planned checks from executed results. |

### Worked example — Clinic booking

Use the [synthetic clinic booking project](examples/clinic-booking/) to evaluate the handoff. The following steps illustrate proposed behavior. They do not change the example's approval status.

| Step | Observable result |
| --- | --- |
| Strategy, prioritization, and roadmap | Explain why preventing duplicate reservations matters, propose the MVP boundary, and identify the dependency between booking and cancellation. Leave unsupported KPI targets open. |
| UX | Describe what both users see when they request the same slot and only one receives confirmation. |
| Architecture | Document how to enforce one confirmed reservation per slot. Keep the persistence choice open until engineering records a decision. |
| QA and Build | Link the competing requests test to AC-001 and SESSION-001. Require evidence from that session before proceeding to SESSION-002. |

## Integration rules

- Keep [Core](skills/prodarion-core/SKILL.md) responsible for routing and project state. Invoke only the skills needed for the requested deliverable.
- Reuse the [traceability standard](shared/standards/traceability.md) and [quality gates](shared/standards/quality-gates.md). A review verdict and a stakeholder approval are separate records.
- Keep one coding session per conversation. If an upstream revision changes, mark affected outputs stale and recheck approvals before execution.
- Add a template, a successful example, and a blocking scenario for each new skill. Extend the validator's skill list and tests when each skill is implemented.
