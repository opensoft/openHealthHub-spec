# Tasks for Exchange Administration

**Input** [Specification](spec.md), [plan](plan.md), [approved change](../../openspec/changes/add-exchange-runtime/owner-ratification.md). Paths are assembly-relative.

## Setup

- [x] T001 Verify 004 admission, main revisions and P2-1 through P2-4 in spec/openspec/changes/add-exchange-runtime/owner-ratification.md [FR-001, SC-005]
- [x] T002 Specify the permissions, digest, retries and purge behavior in spec/specs/005-exchange-administration/contracts/management.md [FR-002, FR-003, FR-005, FR-009, FR-010]

## Foundation

- [x] T003 Record read-only analysis of all feature artifacts in spec/specs/005-exchange-administration/analysis.md [FR-001, SC-005]
- [x] T004 Verify entry gates with scripts/validate-pins.py and code/ci/delivery.py before any case and retain the baseline in spec/specs/005-exchange-administration/evidence.md [FR-009, FR-010, SC-004, SC-005]

## User Story 1 (P1)

**Independent test** Competing approvals on one disabled route with two participant identities.

- [x] T005 [US1] Demonstrate failing scoped publication and independent approval tests in code/tests/test_administration.py [FR-001, FR-002, FR-003, SC-001]
- [x] T006 [US1] Implement versioned mutual TLS management and revision transitions in code/durable-delivery/src/bin/exchange/control.rs [FR-001, FR-002, FR-003, SC-001]
- [x] T007 [US1] Add the minimal session-bound client under code/exchange_admin/ and verify it against Rust in code/tests/test_administration.py [FR-001, FR-006, SC-001]

## User Story 2 (P1)

**Independent test** Pause directly during a late read and recover only eligible queued work.

- [x] T008 [US2] Demonstrate failing outage, retry, revocation and cross-tenant cases in code/tests/test_administration.py [FR-004, FR-005, SC-002]
- [x] T009 [US2] Enforce pause, revision fences and bounded original delivery retry in code/durable-delivery/src/bin/exchange/main.rs [FR-004, FR-005, SC-002]

## User Story 3 (P1)

**Independent test** Attempt a forbidden write and inspect the resulting scoped trail and a restore outcome.

- [x] T010 [US3] Demonstrate failing audit, redaction and forbidden operation cases in code/tests/test_administration.py and code/durable-delivery/tests/delivery.rs [FR-006, FR-007, FR-008, SC-003]
- [x] T011 [US3] Implement scoped atomic decision logging and recovery outcomes under code/durable-delivery/src/ [FR-006, FR-007, FR-008, SC-003]

## User Story 4 (P1)

**Independent test** Destroy a fresh and an abandoned run, then reject its old authority.

- [x] T012 [US4] Demonstrate failing expiry and replay checks in code/tests/test_administration.py [FR-009, FR-010, SC-004]
- [x] T013 [US4] Enforce irreversible expiry and verify encrypted snapshots with code/ci/retention.py and code/durable-delivery/tests/delivery.rs [FR-009, FR-010, SC-004]

## Verification

- [x] T014 Add failing 005 mutation coverage to spec/ci/test_trace.py before extending spec/ci/trace.py [FR-008, SC-005]
- [x] T015 Validate, review and record the complete red and green counts in spec/specs/005-exchange-administration/evidence.md [SC-001, SC-002, SC-003, SC-004, SC-005]
- [x] T016 Verify contracts/spec-pin.yaml and contracts/code-pin.yaml with both gitlinks in one assembly commit and read back hosted results [FR-010, SC-005]
- [ ] T017 Record separate owner disposition in spec/openspec/changes/add-exchange-runtime/005-admission.md before advancement [FR-010, SC-005]

## Dependencies and opportunities to parallelize

T001–T004 precede all acceptance runs. Collect T005, T008, T010, T012 and T014 failures before implementation. Role transitions and their audit form the first increment. The client and retry integration depend on that contract. Trace work is independent of the runtime. Verification follows all four stories. T017 requires an independent decision.
