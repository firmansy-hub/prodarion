# SESSION-002 | DRAFT | PRD v1.0 / plan v1.0
Prerequisite: actual plan approval and verified SESSION-001 completion.
Implement FR-002, RULE-002, cancellation half of NFR-001. Exclude payments and rescheduling. Enforce actor ownership/clinic scope on trusted server-side identity; cancel and release slot atomically with audit.
Test AC-002 (authorized cancel then new booking), AC-003 (foreign patient and foreign clinic receptionist, unchanged state), AC-004 (both successful event types with required fields), regression AC-001. Determine actual test commands from repo.
Done when tests verified, rollback considerations documented, changed files/results/blockers handed over; stop.
