# Traceability standard
Use stable project-scoped identifiers: OBJ-001 objective, BR-001 business requirement, RULE-001 rule, FR-001 functional, NFR-001 non-functional, AC-001 acceptance, SESSION-001 coding session, SRC-001 source, DEC-001 decision, ASM-001 assumption, Q-001 question, REV-001 review finding. Never recycle an ID. Keep retired IDs with status excluded and a reason; approved exclusions need decision evidence.

Required forward chain:
- OBJ → BR → FR/NFR → AC → SESSION. Rule IDs attach to affected BR and FR/NFR in Markdown.
- Each active BR links ≥1 active OBJ; each active FR/NFR links ≥1 active BR; each active AC links ≥1 active FR/NFR; each active SESSION links ≥1 active AC. Every active upstream ID must have downstream coverage when that stage is complete.
- Each SESSION has dependency IDs (other active SESSIONs), ordered topologically. No self-dependency/cycles.
- trace-registry.json has project_id, stage (discovery/brd/prd/plan), and arrays objectives, business_requirements, requirements, acceptance_criteria, sessions. Each item has id, title, status (active/excluded), and downstream-stage upstream_ids where appropriate. Sessions also have depends_on. Excluded items must carry reason and decision_id. At intermediate stages leave future arrays empty; set stage to latest artifact actually produced. Structural completeness does not imply approval.
- The Python validator checks the JSON contract, required coverage by stage, excluded-item metadata, duplicate IDs, dependencies and Markdown skill structure; it cannot check evidence validity, semantic coverage, actual approvals or document/JSON synchronization.
