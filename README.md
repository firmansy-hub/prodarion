# Prodarion

**From Vision to Execution.**

![Version](https://img.shields.io/badge/version-1.0.1-blue)

![Prodarion logo](assets/logo.svg)

Prodarion is a modular, platform-agnostic AI Product Management Framework for managing product discovery, business requirements, product requirements, requirement reviews, and engineering handover.

It transforms business ideas into structured, validated, and actionable product development plans. Manual use does not require a specific API, agent framework, or subscription. Skill instructions are written in English, while generated outputs follow the user's preferred language.

## Install in Claude Code

Add `https://github.com/firmansy-hub/prodarion` in **Add marketplace**, select **Sync**, then install **prodarion** from **prodarion-marketplace**. See the [setup guide](docs/platform-setup.md#claude-code) for commands and a read-only check.

## Quick Start

1. Extract the ZIP archive. Open the repository root in your AI coding workspace, or upload the relevant files to your AI assistant.
2. Copy `projects/_template` to `projects/your-project-name`. Complete the project context and state files, and record your brief in the source register. Do not include credentials or patient data.
3. Instruct the AI to read `skills/prodarion-core/SKILL.md` and the referenced shared resources. Provide the project path, objectives, and source materials.
4. Review the generated documents and resolve blocking questions. Explicitly approve each revision before proceeding through the relevant approval gate.
5. For development, execute one coding session file per conversation. Verify prerequisites and the previous session's test results before proceeding.

## Example Prompts

> Read skills/prodarion-core/SKILL.md and referenced standards. Work on projects/dental-clinic. Use my brief as SRC-001. Start with Business Understanding, then draft BRD. Do not invent business rules. Stop before approval; show gaps and next questions. Write outputs to project artifacts.

> Read skills/prodarion-prd/SKILL.md and required shared standards. Use the current approved BRD for projects/dental-clinic. Create PRD with atomic FR/NFR, acceptance criteria, trace registry and review handoff.

> Read skills/prodarion-build/SKILL.md. Create one self-contained coding-session file per dependency-ordered session using only the approved current PRD. Do not code; flag blockers.

## Cross-Platform Usage

- **AI agent workspaces with filesystem access:** Open the complete repository, explicitly reference skill paths, and preserve relative paths.
- **Chat assistants without filesystem access:** Upload or paste the selected `SKILL.md`, shared standards, templates, and project knowledge base. Request document outputs, save them manually, and update the knowledge base after each conversation. Automatic skill dispatch requires platform support.
- **Other platforms with native skill loaders:** Adapt the frontmatter and packaging to the platform's requirements. Each skill references shared resources in the repository root; do not import an individual skill folder without its dependencies. Automatic installation and native compatibility have not been verified.
- **Platforms without multi-agent capabilities:** Execute skills sequentially. The orchestrator provides workflow instructions rather than an executable runtime.

## Skill Catalog

| Skill | Purpose | Primary Output |
|---|---|---|
| `prodarion-core` | Workflow routing, project state, and approvals | Handover and project state |
| `prodarion-discover` | Business understanding and product discovery | Business understanding document |
| `prodarion-brd` | Business requirement engineering | BRD |
| `prodarion-prd` | Product behavior and requirement specification | PRD, FR/NFR, and acceptance criteria |
| `prodarion-verify` | Requirement review and quality gates | Review verdict |
| `prodarion-build` | Development planning and engineering handover | Coding plan and session files |

## Repository Structure

- `skills/`: Six `SKILL.md` files, including the master orchestrator entry point.
- `shared/standards/`: Operating standards, traceability rules, and quality gates.
- `shared/templates/`: Seven output templates.
- `workflows/`: New product, new feature, and change request workflows.
- `projects/_template/`: Knowledge base template for new projects.
- `examples/clinic-booking/`: Synthetic data, example documents, and a trace registry.
- `tests/`: Manual evaluation scenarios and automated structural tests.
- `scripts/`: Validator using the Python 3 standard library.

## Validation

Run the following commands from the repository root:

```sh
python3 scripts/validate.py --registry examples/clinic-booking/trace-registry.json
python3 -m unittest discover -s tests -v
```

For your own project, use the path to its `trace-registry.json` file. The validator does not assess business correctness, system security, or approval validity. Human review and semantic review by the relevant skill remain mandatory.

The synthetic example uses fictional approvals solely to demonstrate the expected format. These approvals do not constitute authorization for a real project.

## Project Documentation

See the [brand guidelines](BRAND.md), [product roadmap](ROADMAP.md), [contribution guidelines](CONTRIBUTING.md), [security guidelines](SECURITY.md), [release notes](CHANGELOG.md), and [platform setup guide](docs/platform-setup.md).

## License Status

No public license has been selected. See the [licensing decision](LICENSE-DECISION.md) before publishing or accepting contributions.
