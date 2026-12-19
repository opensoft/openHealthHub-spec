# Tasks for persistent deployment

**Input** [Specification](spec.md), [plan](plan.md), [contract](contracts/persistent.md), [scenario map](matrix.md) and [approved change](../../openspec/changes/archive/2026-12-19-add-persistent-deployment-profile/decision.md). All paths are assembly-relative.

## Setup

- [x] T001 Verify 015 authority, bases, 002 preservation, selection and ordered Spec Kit handoff in spec/specs/015-persistent-deployment-profile/plan.md [FR-001, FR-012]

## Foundation

- [x] T002 Record separate read-only analysis, locked strict validation, protected inputs and dependency inventories in spec/specs/015-persistent-deployment-profile/analysis.md and spec/specs/015-persistent-deployment-profile/evidence.md [FR-001, FR-011]
- [x] T003 Verify all inherited and new runtime boundaries, clocks, loss, external fencing, independent teardown and abandonment in spec/specs/015-persistent-deployment-profile/evidence.md before testing [FR-002, FR-008, FR-010]
- [x] T004 Reproduce and reconcile all 1,075 inherited local checks including installed scenarios without skips in spec/specs/015-persistent-deployment-profile/evidence.md [FR-011, SC-005]

## User Story 1 (P1) · Trusted disabled start

**Independent test** Compare approved intake with profile substitution, shared resources, role conflicts, failed custody and rotation.

- [x] T005 [US1] Write and observe failing profile, target and role assertions in code/persistent/test_profile.py and code/persistent/test_custody.py [FR-001, FR-002, SC-001]
- [x] T006 [US1] Implement signed intake and disabled startup in code/persistent/profile.py and current role verification in code/persistent/custody.py and prove no change on refusal [FR-001, FR-002, SC-001]

## User Story 2 (P1) · Bounded continuity and native evidence

**Independent test** Exclude a second writer and compare committed native effects, uncertain replies and separately authorized reads through turnover.

- [x] T007 [US2] Fail succession, restart, fresh vote, historical withdrawal, retry, replay and version cases in code/persistent/test_exchange.py [FR-003, FR-004, FR-005, FR-006, SC-002]
- [x] T008 [US2] Implement witnessed single-writer turnover in code/durable-delivery/src/bin/persistent/main.rs and verify native evidence and release rechecks in code/persistent/exchange.py [FR-003, FR-004, FR-005, FR-006, SC-002]

## User Story 3 (P2) · Continuous measurement and retention

**Independent test** Reject missed intervals, loss of control or retained copies. Verify every native result and shift boundary independently.

- [x] T009 [US3] Fail cadence, unsafe turnover, missing native receipts, false credit, leaked markers and policy gaps in code/persistent/test_simulation.py and code/persistent/test_endurance.py [FR-007, FR-010, SC-003]
- [x] T010 [US3] Implement automated trial, measured qualification, turnover and disposal under code/persistent/simulation.py and code/persistent/retention.py and record independent evidence in spec/specs/015-persistent-deployment-profile/evidence.md [FR-007, FR-010, SC-003]

## User Story 4 (P2) · Independent stop and recovery

**Independent test** Remove primary response and storage. Observe backup escalation, externally fenced pause, clean restoration and exclusive handback.

- [x] T011 [US4] Fail missing and stale alerts, unconfirmed stop, stale restore, timeout and rollback in code/persistent/test_recovery.py [FR-008, FR-009, SC-004]
- [x] T012 [US4] Implement receiver escalation and timed reconciled recovery in code/persistent/recovery.py and verify independent failure drills in spec/specs/015-persistent-deployment-profile/evidence.md [FR-008, FR-009, SC-002, SC-004]

## User Story 5 (P3) · Evidence and decisions

**Independent test** Replace one candidate input, omit a required result and remove one site decision. Verify each affected disposition stays blocked.

- [x] T013 [US5] Fail readiness substitution, skipped coverage and implicit permission in code/persistent/test_readiness.py and missing trace coverage in spec/ci/test_persistent.py [FR-011, FR-012, SC-005]
- [x] T014 [US5] Implement distinct evidence decisions in code/persistent/readiness.py and scenario coverage checks in spec/ci/trace.py [FR-011, FR-012, SC-005]

## Verification

- [x] T015 Recheck all inherited and new coverage, exact builds, strict validation, cleanup and local specialist reviews. Use the [recorded evidence](evidence.md) and [assessment procedure](assessment.md) for independent assessment on the selected revisions [FR-011, SC-001, SC-002, SC-003, SC-004, SC-005]
- [x] T016 After local qualification under Q8, verify coordinated assembly pins, private fetches, hosted heads, checks, findings, retries and remaining limitations. Revalidate the final pinned revisions and retain the [detached report](assessment.md#disposition) [FR-011, SC-005]
- [x] T017 Apply the standing conditional admission in Q11 only after verifying every condition on the exact reviewed revisions. Bind the detached disposition to those revisions and the [standing decision](../../openspec/changes/archive/2026-12-19-add-persistent-deployment-profile/decision.md). Retain all site holds [FR-012, SC-005]

## Dependencies and opportunities to parallelize

T001 through T004 are sequential gates. The first independently useful increment is US1. US2 requires US1. US3 and US4 share the verified US2 base. Prove independent stop and disposal before the long run. US5 can check missing evidence independently. T015 needs all five stories, followed by T016 and T017 in order. No release, merge or deployment follows automatically.

Within each story use a failing assertion before its corresponding behavior, verify new inputs before use and rerun that assertion unchanged. Parallel inspections can compare signature and role evidence in US1, chart and practice histories in US2, interval and retention totals in US3, receiver and witness records in US4 and trace and site lists in US5. Keep execution serialized where a clock, writer or checkout is shared.

## Amendment sequencing

The [companion tasks](../../openspec/changes/archive/2026-12-19-amend-015-synthetic-qualification/tasks.md) refine these existing tasks. Reopened items require fresh evidence. Prior checks remain historical. Prove 2.1–2.5 and automated drills 3.1–3.3 before 3.4. Require all amended evidence before closing T010.

## Closure · 2026-12-19

See the [completed synthetic qualification and archive](admission.md) for the exact reviewed revisions and outstanding site decisions.
