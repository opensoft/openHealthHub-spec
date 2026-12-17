# Tasks for monitoring and operator acceptance

**Input** [Specification](spec.md), [plan](plan.md), [approved scope](../../openspec/changes/verify-exchange-operations/decision.md)
and [shared gates](../../openspec/changes/verify-installed-peer-exchange/gates.md).
Paths are assembly-relative. Write failing executable tests first for every
behavior and correction, including the tooling. Verify each new input before use.

## Setup

- [x] T001 Verify 014 authority and 013 predecessor against spec/openspec/changes/verify-exchange-operations/decision.md [FR-009, FR-010]
- [x] T002 Verify the protected checkout, assembly, Spec Kit core and design in spec/specs/014-exchange-operations/plan.md [FR-002, FR-010]
- [x] T003 Check coverage and conflicts read-only before recording spec/specs/014-exchange-operations/analysis.md [FR-009, SC-005]

## Foundation

- [x] T004 Verify locked CLI, strict scope, inputs, private releases, approved labels and ordinary and abandoned isolation in spec/specs/014-exchange-operations/evidence.md before testing [FR-001, FR-004, FR-007, FR-010, SC-003]
- [x] T005 Reproduce 975 inherited checks through code/upgrades/qualify.py and record any gaps in spec/specs/014-exchange-operations/evidence.md [FR-009, FR-010, SC-005]

## User Story 1 (P1)

**Independent test** · Compare live dependencies and stopped or paused paths with an independent receiver and clock.

- [x] T006 [US1] Fail readiness, freshness, scope, authority and emergency pause assertions in code/operations/test_observation.py [FR-001, FR-002, FR-003, SC-001]
- [x] T007 [US1] Implement read-only observation, independent time and missing-sample handling in code/operations [FR-001, FR-002, FR-003, SC-001]

## User Story 2 (P1)

**Independent test** · Compare the receiving process with controlled fault times, recovery, omissions and hostile values.

- [x] T008 [US2] Fail immediate, 30-second, recovery, duplicate and privacy assertions in code/operations/test_alerts.py [FR-003, FR-004, FR-005, FR-006, SC-002, SC-003]
- [x] T009 [US2] Implement bounded counters, one incident per cause and verified clearing in code/operations [FR-003, FR-004, FR-005, FR-006, SC-002, SC-003]

## User Story 3 (P1)

**Independent test** · Run the exact guide from a clean environment and compare the undisclosed faults, native outcomes, handback and disposal.

- [x] T010 [US3] Fail cold install, guide, unsafe instruction, intervention, continuity and cleanup cases in code/operations [FR-001, FR-002, FR-007, FR-008, SC-001, SC-003, SC-004]
- [x] T011 [US3] Deliver verified procedures, isolated operator, controlled faults, broker and native assertions in code/operations [FR-001, FR-002, FR-007, FR-008, SC-001, SC-003, SC-004]

## User Story 4 (P1)

**Independent test** · Reconcile requirements to evidence and withhold claims when any input, action or observed effect is missing or changed.

- [x] T012 [US4] Fail coverage, drift, skipped action and cross-run substitutions in spec/ci/test_trace.py and code/operations [FR-009, FR-010, SC-005]
- [x] T013 [US4] Implement evidence verification in code/operations and spec/ci/trace.py and reconcile README.md, code/README.md and spec/README.md [FR-007, FR-009, FR-010, SC-004, SC-005]

## Verification

- [x] T014 Require public tests in code/.github/workflows and independently qualify the exact guide and candidate through code/operations for all thirteen scenarios [FR-001, FR-004, FR-007, FR-008, FR-009, SC-001, SC-002, SC-003, SC-004, SC-005]
- [x] T015 Repeat cumulative, strict, trace, local reviews and test-first corrections in spec/specs/014-exchange-operations/evidence.md [FR-009, FR-010, SC-005]
- [ ] T016 Verify private PR heads, hosted evidence and read-only access for contracts/spec-pin.yaml and contracts/code-pin.yaml [FR-009, FR-010, SC-005]
- [ ] T017 Record the standing decision against actual reviewed heads in spec/openspec/changes/verify-exchange-operations/decision.md [FR-009, FR-010, SC-005]

## Dependencies and opportunities to parallelize

Follow setup, foundation, then stories in order. The smallest increment is
a bounded read-only view with a separate receiver. Only independent input
checks and isolated groups with distinct resources may overlap. Requalify
the final package after changes. Verify subsequent evidence and pin commits.
Follow [the owner sequence](../../openspec/changes/verify-installed-peer-exchange/standing-directions.md)
for component merges, private verification, all mains and exact restoration.
Archive and deployment remain separate.
