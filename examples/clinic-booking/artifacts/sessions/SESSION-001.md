# SESSION-001 | DRAFT | PRD v1.0 / plan v1.0
Prerequisite: actual engineering approval, repository instructions, persistence decision and isolated test environment.
Implement FR-001, RULE-001, confirmation half of NFR-001. Exclude cancellation, payments and GUI expansion. Inspect current persistence; agree on atomic invariant and transaction/audit approach. Build smallest scoped change; avoid unrelated refactoring.
Test AC-001 with competing requests; exactly one confirmation and one unavailable result. Test confirmation half of AC-004: actor, time, action, appointment ID. Identify actual commands from repo; do not claim unexecuted tests.
Done when verified and report changed files, command results and blockers; document rollback of proposed schema changes if any. Stop; SESSION-002 requires successful prior result.
