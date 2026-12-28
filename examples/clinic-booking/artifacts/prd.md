# PRD | v1.0 | APPROVED (fictional)
Upstream brd@v1.0; SRC-001/SRC-002; review: review-prd-v1.0.md.
- FR-001 (BR-001, RULE-001, AC-001): Create booking atomically for selected dentist and slot; return confirmation or unavailable; prevent duplicate confirmed booking across concurrent requests.
- FR-002 (BR-002, RULE-002, AC-002/003): Cancel own appointment (patient) or clinic appointment (receptionist); reject unauthorized request with unchanged state; release approved cancellation slot.
- NFR-001 (BR-003, RULE-003, AC-004): Record 100% of successful confirmation/cancellation actions with actor, timestamp, action, appointment ID; verify audit records against actions; no unsupported performance threshold.
Acceptance:
- AC-001: Given free slot and two valid concurrent requests, when submitted, then one confirmed booking exists and other receives unavailable.
- AC-002: Given a confirmed booking and authorized actor, when cancelled, then status cancelled and slot bookable again.
- AC-003: Given a patient who is not owner or receptionist outside clinic, when attempting cancel, then request rejected and state unchanged.
- AC-004: Given successful confirmation and cancellation, when audit is inspected, then both events contain all four required fields.
MVP: booking and cancellation only; architecture proposed, to be confirmed; no real patient data in tests. Fictional DEC-002.
