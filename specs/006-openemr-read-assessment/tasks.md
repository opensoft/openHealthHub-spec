# Tasks for 006

Use the [specification](spec.md), [plan](plan.md) and [approved change](../../openspec/changes/assess-openemr-read-only/proposal.md).
All file paths start at the assembly root.

## Setup

- [x] T001 Verify the approved release scope, base commits and checkout exception in spec/openspec/changes/assess-openemr-read-only/owner-ratification.md [FR-001]

## Foundation

- [x] T002 Record constitution, trace coverage, prerequisites and all input and isolation gates in spec/specs/006-openemr-read-assessment/evidence.md before any suite [FR-001, FR-010, SC-005]
- [x] T003 Reproduce the 201 cases and launcher checks using spec/specs/005-exchange-administration/quickstart.md [FR-010, SC-005]

## User Story 1 (P1)

Independently reject the wrong release, patient or scope before any observer use.

- [x] T004 [US1] Write failing identity, reference and grant cases in code/assessment/test_assess.py [FR-001, FR-002, FR-003, SC-001]
- [x] T005 [US1] Implement restricted reads and current binding checks in code/assessment/assess.py [FR-001, FR-002, FR-003, SC-001]
- [x] T006 [US1] Provision the source and verify two distinct authorized histories with code/assessment/source.py [FR-001, FR-002, FR-003, SC-001]

## User Story 2 (P2)

Compare identical labels against different controlled states without crediting defaults.

- [x] T007 [US2] Write failing finality, confirmation and attribution controls in code/assessment/test_assess.py [FR-004, FR-005, SC-002]
- [x] T008 [US2] Compare signed and unsigned evidence and exact clinician targets in code/assessment/assess.py [FR-004, FR-005, SC-002]

## User Story 3 (P2)

Verify a changed assertion against a stable repeat and a known withdrawn set.

- [x] T009 [US3] Write failing lineage, repeat, stale and absence controls in code/assessment/test_assess.py [FR-006, FR-007, SC-003]
- [x] T010 [US3] Classify predecessor, successor and retracted targets independently in code/assessment/assess.py [FR-006, FR-007, SC-003]

## User Story 4 (P1)

Independently lose authority between read and use and interrupt the launcher.

- [x] T011 [US4] Write failing revocation, negative disposition, output and teardown cases in code/assessment/test_assess.py, code/assessment/test_history.py, code/assessment/test_observations.py and code/assessment/test_disposition.py [FR-008, FR-009, FR-010, SC-004, SC-005]
- [x] T012 [US4] Enforce fresh decisions and bounded evidence in code/assessment/assess.py and the approved negative assessment in code/assessment/source.py, code/assessment/instance.py and code/assessment/consent.py [FR-008, FR-009, SC-004, SC-005]
- [x] T013 [US4] Enforce isolation and verified cleanup in code/assessment/source.py [FR-010, SC-005]

## Verification

- [x] T014 [P] Require all 006 mappings in spec/ci/trace.py after failing mutations in spec/ci/test_trace.py [FR-009, SC-005]
- [x] T015 Record source controls, observed gaps, reruns, strict validation and local review in spec/specs/006-openemr-read-assessment/evidence.md [SC-001, SC-002, SC-003, SC-004, SC-005]
- [x] T016 Verify both updated contracts/spec-pin.yaml and contracts/code-pin.yaml with gitlinks in one assembly revision and confirm hosted results after publication [FR-001, SC-005]
- [x] T017 Obtain independent admission and baseline 4.3 disposition in spec/openspec/changes/assess-openemr-read-only/tasks.md [FR-009, SC-005]

Brett Heap [admitted the reviewed revisions](../../openspec/changes/assess-openemr-read-only/006-admission.md)
and closed baseline 4.3 on 2026-12-15. OpenEMR 8.6.0 remains ineligible
on the tested interface. No site change, merge or archive is authorized.

The [release-backed evidence](evidence.md#controlled-observations--2026-12-15)
covers T006–T013. In addition to the offline classifiers, the tests in
`code/assessment/test_history.py` exercise the comparisons in
`code/assessment/history.py`, the binding in `code/assessment/consent.py`
and partial reports from `code/assessment/instance.py`. The source controller
in `code/assessment/fixture.php` supplies independent actions. Implementation
of these checks cannot replace missing patient-scoped Provenance or admit
this feature. T011–T012 also cover the 2026-12-15 amendment under FR-009.
Only the full controlled refusal can reproduce the ineligible outcome.

## Dependencies and opportunities to parallelize

T001–T003 block every suite except the entry probes and baseline in their stated order.
Write all story tests before implementation. Start with US1 and enforce US4 before
source exercise. US2 and US3 can be checked separately against independent controls.
T014 is independent after baseline. T015 precedes T016 and T017. Keep partial source
execution and unavailable hosted checks visible. The first useful increment is a
verified two-subject read without publication.
