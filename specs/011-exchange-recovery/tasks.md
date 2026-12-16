# Tasks for exchange recovery

**Input** [Spec](spec.md), [plan](plan.md), [decision](../../openspec/changes/recover-exchange-service/decision.md)
and [gates](../../openspec/changes/verify-installed-peer-exchange/gates.md).
Paths are assembly-relative. All results go in [evidence](evidence.md).

## Setup

- [x] T001 Verify packet, 010 admission, bases, 002 protection and selection in spec/openspec/changes/recover-exchange-service/decision.md [FR-001, SC-001]
- [x] T002 Verify specification, checklist, design, constitution reviews, task coverage and read-only analysis in spec/specs/011-exchange-recovery/analysis.md [FR-002, SC-001]

## Foundation

- [x] T003 Record strict validation, locked inputs, independent isolation, normal and abandoned cleanup before any suite in spec/specs/011-exchange-recovery/evidence.md [FR-009, FR-010, SC-005]
- [x] T004 Reproduce all 628 inherited checks and reconcile independent inventories in spec/specs/011-exchange-recovery/evidence.md [FR-001, FR-010, SC-001, SC-005]
- [x] T005 Write failing coverage assertions in spec/ci/test_trace.py before adding recovery checks to spec/ci/trace.py [FR-001, SC-001]

## User Story 1 (P1)

**Independent test** · Stop each process and observe stored commitments.

- [x] T006 [US1] Write failing restart and unavailable evidence tests under code/recovery against installed source and PostgreSQL [FR-001, FR-002, SC-001]
- [x] T007 [US1] Supervise Rust and committed input recovery under code/durable-delivery/src/bin and code/recovery with scoped image and installed probes [FR-001, FR-002, SC-001]

## User Story 2 (P1)

**Independent test** · Compare worker leases with practice effects and outbox state.

- [x] T008 [US2] Write failing lease, receiver commit, unknown outcome, ordering, concurrency and retry tests under code/recovery [FR-003, FR-004, FR-005, SC-002]
- [x] T009 [US2] Implement bounded ownership and independent receipt resolution in code/durable-delivery/src/bin and code/recovery [FR-003, FR-004, FR-005, SC-002]

## User Story 3 (P1)

**Independent test** · Restore behind a committed receipt, consumed read and revoked authority.

- [x] T010 [US3] Write failing stale copy, replay, missing evidence and separate approval tests under code/recovery [FR-002, FR-006, FR-007, SC-003]
- [x] T011 [US3] Implement paused restore and witnessed reconciliation in code/durable-delivery/src/bin and code/recovery [FR-002, FR-006, FR-007, SC-003]

## User Story 4 (P1)

**Independent test** · Observe active senders across interrupted reversal and inspect stores after supervisor loss.

- [x] T012 [US4] Write failing cutover, handback, expiry, decision exhaustion and abandonment tests in code/recovery [FR-008, FR-009, FR-010, SC-004, SC-005]
- [x] T013 [US4] Implement fenced transitions, original limits and cleanup in code/durable-delivery/src/bin and code/recovery [FR-008, FR-009, FR-010, SC-004, SC-005]

## Verification

- [x] T014 Reconcile all 13 installed scenarios, cumulative results, strict validation, traceability and assembly gates in spec/specs/011-exchange-recovery/evidence.md [SC-001, SC-002, SC-003, SC-004, SC-005]
- [x] T015 Complete local reviews, red then green for findings, repeat affected checks and record exact inputs in spec/specs/011-exchange-recovery/evidence.md [FR-002, FR-005, FR-007, FR-008, FR-010, SC-005]
- [x] T016 Publish private component PRs, coordinate gitlinks and contracts pins in one assembly commit, verify private fetch and hosted checks in spec/specs/011-exchange-recovery/evidence.md [FR-010, SC-005]
- [x] T017 Apply conditional admission to verified reviewed heads only under spec/openspec/changes/recover-exchange-service/decision.md and record remaining limits, merge order and main verification [FR-010, SC-005]

## Dependencies and opportunities to parallelize

T001 through T005 run first in order. The smallest independent increment
is T006–T007. Subsequent pairs build on the previous passing result. Within
a pair, introduce the failing case for each change before its implementation.
Reverify changed inputs before first use. The separate inherited suites
can run concurrently within host capacity. T014 through T017 require all
four stories and revalidation after any change. Confirm exact 002 restoration
after every run. No QA change or deployment.
