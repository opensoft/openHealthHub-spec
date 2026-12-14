# Tasks for Exchange API

**Input** [Requirements](spec.md), [plan](plan.md), [API1–3](../../openspec/changes/add-exchange-runtime/specs/exchange-api/spec.md). Paths are assembly-relative.

## Setup

- [x] T001 Verify ratification, 003 admission, merged heads and explicitly selected feature in spec/specs/004-exchange-api/plan.md [FR-001, FR-010]
- [x] T002 Verify contracts/spec-pin.yaml, contracts/code-pin.yaml and spec/contracts/upstreams.lock.json against both native schema copies and the mapping [FR-001, FR-009, SC-005]

## Foundation

- [x] T003 Prove isolation, fresh trust and clock expiry with code/ci/delivery.py before testing and record in spec/specs/004-exchange-api/evidence.md [FR-010, SC-005]
- [x] T004 Record read-only consistency and coverage results separately in spec/specs/004-exchange-api/analysis.md [FR-010, SC-005]
- [x] T005 Reproduce all 135 inherited checks and record in spec/specs/004-exchange-api/evidence.md [FR-010, SC-005]

## User Story 1 (P1)

**Independent test** Exercise both TLS roles, strict admissions, idempotency, receipt denials and scoped discovery.

- [x] T006 [US1] Capture failing protocol and persistence cases in code/tests/test_exchange.py [FR-001, FR-002, FR-003, FR-004, SC-001, SC-002]
- [x] T007 [US1] Serve authenticated loopback admission, receipts, status and capabilities in code/durable-delivery/src/bin/exchange/main.rs with code/route-authorization/src/transport.rs [FR-001, FR-002, FR-003, FR-004, SC-001, SC-002]

## User Story 2 (P1)

**Independent test** Compare one permitted result with replay, source refusal, changed authority and review drift.

- [x] T008 [US2] Capture failing bound read and finality cases in code/tests/test_exchange.py and code/tests/test_native.py [FR-005, FR-006, SC-003]
- [x] T009 [US2] Consume IDs and recheck native evidence at release in code/durable-delivery/src/bin/exchange/main.rs and code/tests/native.py [FR-005, FR-006, SC-003]

## User Story 3 (P2)

**Independent test** Observe the exact two revisions and both hold decisions.

- [x] T010 [US3] Capture failing correction, withdrawal and submitted review assertions in code/tests/test_native.py [FR-007, FR-008, SC-004]
- [x] T011 [US3] Enforce exact lineage and recipient-controlled holds in code/tests/native.py and code/durable-delivery/src/bin/exchange/main.rs [FR-007, FR-008, SC-003, SC-004]

## User Story 4 (P2)

**Independent test** Compare both paths and fail closed on credential reuse, ledger aliasing, pin drift or service loss.

- [x] T012 [US4] Capture failing process parity and isolation checks in code/tests/test_native.py [FR-009, SC-004, SC-005]
- [x] T013 [US4] Run both verified paths through code/ci/exchange.py and code/tests/native.py and assert counts, decisions and no duplicate effects [FR-009, SC-004, SC-005]

## Verification

- [x] T014 [P] Add failing package mutations in spec/ci/test_trace.py then enforce 004 in spec/ci/trace.py [FR-010, SC-005]
- [x] T015 Re-run isolated suites, local review and strict validation and record limits in spec/specs/004-exchange-api/evidence.md [FR-010, SC-001, SC-002, SC-003, SC-004, SC-005]
- [x] T016 Advance contracts/spec-pin.yaml and contracts/code-pin.yaml with gitlinks in one assembly commit and verify hosted results on the three PRs [FR-010, SC-005]
- [x] T017 Record [owner admission on 2026-12-14](../../openspec/changes/add-exchange-runtime/004-admission.md) for the reviewed 004 revisions before any advancement [FR-010, SC-005]

## Dependencies and opportunities to parallelize

T001–T005 gate every story. Capture T006, T008, T010 and T012 before implementation. US1 is the smallest runnable increment. US2 depends on acknowledgment, US3 on fresh reads, US4 on the complete journey. T014 can proceed independently after analysis. T015–T017 are ordered handoffs. Publication grants no admission or merge.
