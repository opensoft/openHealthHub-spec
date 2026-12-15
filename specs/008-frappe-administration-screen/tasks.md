# Tasks for the Frappe administration screen

**Input** [Specification](spec.md), [plan](plan.md), [ratified scope](../../openspec/changes/add-frappe-administration-screen/decision.md)

## Setup

- [x] T001 Verify the ratified revision, checkout and constitutional authority in `spec/openspec/changes/add-frappe-administration-screen/decision.md` [FR-001, FR-010]

## Foundation

- [x] T002 Record completed read-only analysis, prerequisites, input pins and ordered independent expiry and isolation gates in `spec/specs/008-frappe-administration-screen/evidence.md` before any suite [FR-010, SC-005]
- [x] T003 Reproduce the 349 inherited runtime cases and separate launcher, structure and trace checks using `spec/specs/008-frappe-administration-screen/quickstart.md` [FR-002, FR-010, SC-005]
- [x] T004 Add failing driver input, sandbox receipt and cleanup cases in `code/frappe_qualification/test_screen.py`, then implement the bounded launcher in `code/frappe_qualification/screen_run.py` [FR-010, SC-005]

## User Story 1 (P1)

**Independent test** Use generated logins across tenants, roles, expired sessions, history and both viewport widths.

- [x] T005 [US1] Capture failing browser and direct compatibility cases in `code/frappe_qualification/browser.js` and `code/frappe_qualification/test_screen.py` [FR-001, FR-002, FR-008, SC-001, SC-004]
- [x] T006 [US1] Serve the installed role-bound screen from `code/exchange_admin/exchange_admin/screen.py` with local assets and verify login, denial, keyboard, history and logout in the browser [FR-001, FR-002, FR-008, SC-001, SC-004]

## User Story 2 (P1)

**Independent test** Compare the approved revision and cancellation with independent service observations and race two approvals.

- [x] T007 [US2] Show failures for draft, grant display, stale review, cancellation and competing confirmation in `code/frappe_qualification/screen_cases.py` [FR-003, FR-004, SC-002]
- [x] T008 [US2] Implement exact review and confirmed publication in `code/exchange_admin/exchange_admin/screen.js` and prove the independent result [FR-003, FR-004, SC-001, SC-002]

## User Story 3 (P1)

**Independent test** Exercise operator pause, authorized recovery and attempt limits on preprovisioned routes.

- [x] T009 [US3] Capture failing pause, resume, retry, outage, ambiguity and duplicate action checks in `code/frappe_qualification/screen_cases.py` [FR-004, FR-005, FR-006, FR-007, SC-002, SC-003]
- [x] T010 [US3] Implement operator actions, resume and safe uncertainty in `code/exchange_admin/exchange_admin/screen.js` and compare independent receiver counts [FR-004, FR-005, FR-006, FR-007, SC-001, SC-002, SC-003]

## User Story 4 (P2)

**Independent test** Compare two tenants and inspect audit, browser, site and receiver evidence under faults.

- [x] T011 [US4] Demonstrate failing read-only audit and disclosure checks in `code/frappe_qualification/browser.js` and `code/frappe_qualification/screen_cases.py` [FR-009, SC-001, SC-005]
- [x] T012 [US4] Render bounded inert audit and verify isolation, overlap and fault handling in `code/exchange_admin/exchange_admin/screen.js` [FR-002, FR-007, FR-008, FR-009, SC-001, SC-003, SC-004, SC-005]

## Verification

- [x] T013 [P] Require the new coverage first in `spec/ci/test_trace.py`, then update `spec/ci/trace.py` and verify rejection of incomplete mappings [FR-010, SC-001, SC-002, SC-003, SC-004, SC-005]
- [x] T014 Recheck the full installed and inherited suites, cleanup, strict validation and traceability in `spec/specs/008-frappe-administration-screen/evidence.md` [FR-010, SC-001, SC-002, SC-003, SC-004, SC-005]
- [x] T015 Record local reviews and test-first resolution of findings in `spec/specs/008-frappe-administration-screen/evidence.md` [FR-009, FR-010, SC-005]
- [x] T016 With publication approval verify hosted checks and private fetches, both gitlinks and `contracts/spec-pin.yaml` and `contracts/code-pin.yaml` together, and review the resulting assembly [FR-010, SC-005]
- [x] T017 Record explicit owner admission on reviewed revisions and outstanding limitations in `spec/openspec/changes/add-frappe-administration-screen/decision.md` [FR-010, SC-005]

## Dependencies and opportunities to parallelize

T001–T004 precede the first independent increment, authorized login and sign-out.
Stage each story with failing tests first. Use separate synthetic fixtures
to exercise stories independently. T013 can run alongside stories after
the baseline. T014–T017 run in sequence. Publication was authorized for T016.
[T017 admission](../../openspec/changes/add-frappe-administration-screen/decision.md#t017-admission) covers the reviewed 008 revisions only. No QA changes, merge or start of 009.
