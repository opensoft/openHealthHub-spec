# Tasks for Durable Delivery

**Input** [Spec](spec.md), [plan](plan.md), [contract](contracts/delivery.md), [approved change](../../openspec/changes/add-exchange-runtime/owner-ratification.md).
Paths are assembly relative. T007, T009, T011 and T013 must all fail before any delivery behavior is implemented.

## Setup
- [x] T001 Verify the ratification, 002 admission, main tips and both assembly pins in spec/specs/003-durable-delivery/evidence.md. [FR-010, SC-005]
- [x] T002 Verify locked peers and both schema copies against spec/contracts/upstreams.lock.json before qualification. [FR-010, SC-005]
- [x] T003 Complete the read-only artifact analysis and record it separately in spec/specs/003-durable-delivery/analysis.md. [FR-001, FR-010, SC-005]

## Foundation
- [x] T004 Prove egress denial, disposable trust, clock expiry, teardown and abandoned-run cleanup with code/ci/delivery.py before any suite. [FR-010, SC-005]
- [x] T005 Rerun all inherited tests and record gate order in spec/specs/003-durable-delivery/evidence.md. [FR-010, SC-005]
- [x] T006 Prepare the isolated PostgreSQL and Rust acceptance fixture under code/durable-delivery/tests/ without delivery behavior. [FR-010, SC-005]

## User Story 1 (P1)
**Independent test** Interrupt each commit, restart and race identical and changed submissions.
- [x] T007 [US1] Fail crash, concurrency, immutable identity and authorized fan-out cases in code/durable-delivery/tests/delivery.rs. [FR-001, FR-002, FR-003, SC-001]
- [x] T008 [US1] Persist encrypted intent, recovery sweep, ingestion, destination and outbox transactions in code/durable-delivery/src/. [FR-001, FR-002, FR-003, FR-010, SC-001]

## User Story 2 (P1)
**Independent test** Advance the clock through lease loss and exhaustion with an unrelated encounter ready.
- [x] T009 [US2] Fail ordering, missing lineage, stale worker, revoked authority and retry cases in code/durable-delivery/tests/delivery.rs. [FR-004, FR-005, SC-002]
- [x] T010 [US2] Implement ordered lanes, time, bounded attempts and current authority fencing in code/durable-delivery/src/. [FR-004, FR-005, SC-002]

## User Story 3 (P1)
**Independent test** Lose a response after receiver commit, recover twice and verify a single effect.
- [x] T011 [US3] Fail receipt loss, mismatch, absence, outage and regression cases in code/durable-delivery/tests/delivery.rs. [FR-006, FR-007, SC-003]
- [x] T012 [US3] Commit inbox effects and reconcile verified receipts in code/durable-delivery/src/. [FR-006, FR-007, SC-003]

## User Story 4 (P1)
**Independent test** Restore a stale copy after acceptance, request consumption and revocation. Exercise matched and divergent recovery.
- [x] T013 [US4] Fail replay, old generation, stale grant, missing evidence and resume checks in code/durable-delivery/tests/delivery.rs. [FR-008, FR-009, SC-004]
- [x] T014 [US4] Implement independent recovery fencing, evidence comparison and scoped approval in code/durable-delivery/src/. [FR-008, FR-009, SC-004]

## Verification
- [x] T015 Record the red and green sequence, aggregate results, retention boundaries and remaining limits in spec/specs/003-durable-delivery/evidence.md. [SC-001, SC-002, SC-003, SC-004, SC-005]
- [x] T016 Validate the component pins and review the feature against spec/specs/003-durable-delivery/plan.md. [FR-010, SC-005]
- [x] T017 Obtain hosted validation and separate feature admission under spec/openspec/changes/add-exchange-runtime/tasks.md before advancing. [Owner admission on 2026-12-14](../../openspec/changes/add-exchange-runtime/003-admission.md). [SC-005]

## Dependencies and opportunities to parallelize

T001–T006 precede the four failing groups. They share one fixture file so edit sequentially. Implement DD1, DD2, DD3 and DD4 in that order after recording all four failures. DD1 alone proves recoverable handoff. Independent review of the 003 artifacts can run alongside final regression checks. Stop at 003.
