# BRD | v1.0 | APPROVED (fictional)
Upstream: business-understanding@v1.0; SRC-001/SRC-002; owner clinic owner.
- BR-001 (OBJ-001): A dentist-slot may have at most one active confirmed booking. RULE-001: concurrent valid requests: exactly one succeeds when slot initially free, others receive unavailable; no duplicate confirmed state.
- BR-002 (OBJ-002): Authorized users can cancel a booking and free the slot. RULE-002: patient only own booking; receptionist only clinic booking; unauthorized attempts do not change state.
- BR-003 (OBJ-002): Confirmation and cancellation produce attributable audit records; RULE-003: actor, timestamp, action, appointment ID.
Scope: single fixed slots; no payment, rescheduling, membership, claims. Main path select → confirm → authorized cancel → available; exception conflict and forbidden cancellation.
Business acceptance: race yields one confirmation; authorized cancellation frees slot; unauthorized cancellation leaves state; audit records capture successful actions. Fictional business-owner approval DEC-001, after illustrative review.
