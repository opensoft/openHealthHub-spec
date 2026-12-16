# Tasks for installed peer exchange

[Specification](spec.md) · [Plan](plan.md) · [Scope](../../openspec/changes/verify-installed-peer-exchange/decision.md)
· [Owner directions](../../openspec/changes/verify-installed-peer-exchange/standing-directions.md).
All paths start at the assembly root.

## Setup

- [x] T001 Check the owner packet and 009 admission against all three bases, 002 inventory and selection in `spec/specs/010-installed-peer-exchange/evidence.md` [FR-001, FR-010]
- [x] T002 Complete both constitution checks, checklist, prerequisites, read-only analysis and separate resolutions in `spec/specs/010-installed-peer-exchange/analysis.md` [FR-001, FR-009]

## Foundation

- [x] T003 Verify strict validation, input closure, supported interfaces, independent isolation, expiry and removal per `spec/specs/010-installed-peer-exchange/quickstart.md` before suites [FR-001, FR-007, FR-010, SC-005]
- [ ] T004 Reproduce and reconcile all 535 distinct predecessor checks in `spec/specs/010-installed-peer-exchange/evidence.md` [SC-005]
- [ ] T005 Show missing 010 coverage with a failing regression in `spec/ci/test_trace.py`, extend `spec/ci/trace.py` and rerun [FR-009, SC-005]

## User Story 1 · Establish a relationship (P1)

**Independent test** Check two tenant pairs and direct control, fail closed on bad setup and verify each independent decision against the policy journal.

- [ ] T006 [US1] Write failing app, migration, trust, separation, redaction, disposal, role, opt-in and cross-binding cases in `code/installed/test_sites.py` [FR-001, FR-002, FR-003, FR-010, SC-001]
- [ ] T007 [US1] Install and observe independent sites in `code/installed/site.py` and `code/installed/run.py`, integrate the real screen and participant decisions in `code/installed/control.py` and rerun [FR-001, FR-002, FR-003, FR-010, SC-001]

## User Story 2 · Account for one signed visit (P1)

**Independent test** Interrupt Rust while the direct control works. Correlate chart, Rust and practice identities before and after commit, loss and contradictions.

- [ ] T008 [US2] Capture failing rollback, ingestion, acknowledgement, missing proof, reuse and disconnected-path assertions in `code/installed/test_delivery.py` [FR-003, FR-004, FR-005, FR-009, SC-001, SC-002]
- [ ] T009 [US2] Implement native delivery, read-only confirmation and independent reconciliation in `code/installed/transport.py` and `code/installed/observer.py`, rerun [FR-003, FR-004, FR-005, FR-009, SC-001, SC-002]

## User Story 3 · Review current versions (P1)

**Independent test** Compare direct and mediated decisions, missing ancestors, unrelated progress and changing authority during read.

- [ ] T010 [US3] Capture failing final, correction, stale review, fresh read, delayed predecessor and release race assertions in `code/installed/test_review.py` [FR-006, FR-007, FR-009, SC-003, SC-004]
- [ ] T011 [US3] Complete reverse reads and independent history comparisons in `code/installed/transport.py` and `code/installed/observer.py`, rerun [FR-006, FR-007, FR-009, SC-003, SC-004]

## User Story 4 · Stop access and account for withdrawals (P1)

**Independent test** Race either participant's revocation with work, verify explicit resume, exact withdrawal authority, administration outage, false success and abandoned disposal.

- [ ] T012 [US4] Capture failing revocation, outage, historical scope, observer faults and interruption cases in `code/installed/test_withdrawal.py` [FR-007, FR-008, FR-009, FR-010, SC-003, SC-004, SC-005]
- [ ] T013 [US4] Complete exact verified authority in `code/durable-delivery/src/bin/exchange/policy.rs`, withdrawal, outage and cleanup checks in `code/installed/run.py` and `code/installed/observer.py`, rerun [FR-007, FR-008, FR-009, FR-010, SC-003, SC-004, SC-005]

## Verification

- [ ] T014 Recheck the full baseline and new cases, 17 scenarios, trace, strict validation and assembly gates in `spec/specs/010-installed-peer-exchange/evidence.md` [SC-001, SC-002, SC-003, SC-004, SC-005]
- [ ] T015 Record local reviews and test-first remediation with exact inputs in `spec/specs/010-installed-peer-exchange/evidence.md` [FR-007, FR-009, SC-005]
- [ ] T016 Publish validated private PRs, pin both components together in `contracts/spec-pin.yaml` and `contracts/code-pin.yaml`, verify exact hosted results and private reads [FR-009, SC-005]
- [ ] T017 Record Q4 disposition against actual reviewed revisions and limits in `spec/openspec/changes/verify-installed-peer-exchange/decision.md` only on complete evidence [FR-009, SC-005]

## Dependencies and opportunities to parallelize

T001–T005 → US1 → US2 → US3 → US4 → T014–T017. The first independent
increment is disabled installation and role-aware activation. Tests precede
each implementation and finding. Within a story run independent fixtures
in parallel where resources permit. US1 can install disjoint sites. US2
can compare direct and interrupted paths. US3 can run a fresh service per
read race. US4 can separate each participant's revocation run. Keep shared
files sequential. Apply the verified spec → code → repinned assembly merge
order only on Q4 success, recheck all mains and restore 002 exactly.
