# Tasks for 007 · Frappe integration

**Input** [Spec](spec.md), [plan](plan.md) and [FS1–FS6](../../openspec/changes/verify-frappe-sessions/specs/frappe-session-integration/spec.md).
All paths are assembly-relative. Record evidence under `spec/specs/007-frappe-integration/evidence.md`.

## Setup

- [x] T001 Verify ratified revision and checkout exception in spec/openspec/changes/verify-frappe-sessions/decision.md [FR-001]
- [x] T002 Record Spec Kit selection, constitutional review, prerequisites and coverage in spec/specs/007-frappe-integration/analysis.md [FR-001, FR-009]

## Foundation

- [x] T003 Verify all pins, immutable installations and independent containment and expiry preflights in spec/specs/007-frappe-integration/evidence.md before any suite [FR-009, FR-010, SC-005]
- [x] T004 Reproduce the inherited cases and separate launcher checks in spec/specs/007-frappe-integration/evidence.md [FR-005, FR-006, SC-003]
- [x] T005 Show a failing 007 coverage mutation in spec/ci/test_trace.py before extending spec/ci/trace.py and proving rejection [FR-001, SC-001]

## User Story 1 (P1)

**Independent test** Verify the installed method using two isolated sets of cookies and an independent dispatch count.

- [x] T006 [US1] Write failing installed-session and input isolation cases in code/frappe_qualification/scenarios.py [FR-001, FR-002, FR-003, SC-001]
- [x] T007 [US1] Bind the installed client in code/exchange_admin/exchange_admin/session.py and exercise the disposable installation through code/frappe_qualification/run.py [FR-001, FR-002, FR-003, FR-009, SC-001]

## User Story 2 (P1)

**Independent test** Compare a racing approval with independent snapshots and the scoped audit.

- [x] T008 [US2] Write failing role, opt-in and approval cases in code/frappe_qualification/scenarios.py [FR-004, FR-005, SC-002]
- [x] T009 [US2] Exercise scoped forwarding and independent checks in code/frappe_qualification/controller.py [FR-004, FR-005, SC-002]

## User Story 3 (P1)

**Independent test** Stop the app, pause directly, restart, retry eligible work and observe receiver counts.

- [x] T010 [US3] Write failing outage, pause, retry and lost reply cases in code/frappe_qualification/scenarios.py [FR-006, FR-007, SC-003]
- [x] T011 [US3] Exercise restart, original work and uncertain outcomes in code/frappe_qualification/controller.py [FR-006, FR-007, SC-003]

## User Story 4 (P1)

**Independent test** Check exact audit fields, protected outputs and cleanup under interruption.

- [x] T012 [US4] Write failing disclosure, retired-session and cleanup cases in code/frappe_qualification/scenarios.py and code/frappe_qualification/test_run.py [FR-008, FR-009, FR-010, SC-004, SC-005]
- [x] T013 [US4] Enforce response projection, inspect ephemeral records and verify custody in code/frappe_qualification/site.py and code/frappe_qualification/run.py [FR-008, FR-009, FR-010, SC-004, SC-005]

## Verification

- [x] T014 Repeat inherited and installed cases, evidence and negative checks in spec/specs/007-frappe-integration/evidence.md [SC-001, SC-002, SC-003, SC-004, SC-005]
- [x] T015 Verify strict OpenSpec and traceability, review both component branches and record findings and retests in spec/specs/007-frappe-integration/evidence.md [SC-001, SC-004]
- [x] T016 When authorized publish, update contracts/spec-pin.yaml and contracts/code-pin.yaml with both gitlinks, review assembly and verify hosted private reads [FR-009, SC-005]
- [ ] T017 Obtain and record independent admission in spec/openspec/changes/verify-frappe-sessions/decision.md on the reviewed revisions [SC-001, SC-002, SC-003, SC-004, SC-005]

## Dependencies and opportunities to parallelize

Complete T001–T005 first. Capture all story failures before the shared channel.
Then deliver US1 as the smallest increment, US2 before US3, and US4 before
final verification. The shared fixture and evidence file make task writes
sequential. Independent suites can run concurrently in separate namespaces.
