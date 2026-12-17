# Tasks for exchange upgrades

**Input** [Spec](spec.md), [plan](plan.md), [contract](contracts/upgrade.md) and
[approved change](../../openspec/changes/rehearse-exchange-upgrades/proposal.md).
Use assembly-relative paths.

## Setup

- [x] T001 Verify scope, 012 admission, three merged bases and owner conditions in spec/openspec/changes/rehearse-exchange-upgrades/decision.md [FR-001, FR-002]
- [x] T002 Confirm 002 protection, explicit selection, both constitution reviews and separate read-only analysis in spec/specs/013-exchange-upgrades [FR-001, FR-010]

## Foundation

- [x] T003 Verify strict scope, inherited inputs, signed prior release, candidate and fixture plans, isolated runtimes and removals before any suite in spec/specs/013-exchange-upgrades/evidence.md [FR-001, FR-003, FR-004, FR-009, FR-010, SC-005]
- [x] T004 Reproduce all 835 predecessor checks through code/distribution and verify removal in spec/specs/013-exchange-upgrades/evidence.md [FR-001, FR-010, SC-001, SC-005]
- [x] T005 Add failing trace regressions to spec/ci/test_trace.py then require the complete feature in spec/ci/trace.py [FR-001, FR-010, SC-005]

## User Story 1 (P1)

**Independent test** · Compare both inventories, compatible and refused plans and untouched target snapshots.

- [x] T006 [US1] Fail release and compatibility checks in code/upgrades for distinct artifacts, input substitutions, unsupported pairs and missing return proof [FR-001, FR-002, SC-001]
- [x] T007 [US1] Build and verify the signed upgrade and read-only transition plan under code/upgrades [FR-001, FR-002, SC-001]

## User Story 2 (P1)

**Independent test** · Verify migration, workload continuity, readiness and refusal of competing owners.

- [x] T008 [US2] Fail two-tenant inventory, fencing, contention, wrong generation and migration assertions in code/upgrades [FR-003, FR-004, FR-005, SC-002]
- [x] T009 [US2] Implement exclusive transition, additive journal, executable switch and complete version checks in code/upgrades and code/durable-delivery/src/bin/recovery [FR-003, FR-004, FR-005, SC-002]

## User Story 3 (P1)

**Independent test** · Interrupt each boundary and observe the actual applied effect after reopening.

- [x] T010 [US3] Fail interruption, replay, identity conflict and contradictory proof checks in code/upgrades [FR-006, FR-007, SC-003]
- [x] T011 [US3] Implement independent durable progress, reconciliation and single-effect resumption in code/upgrades [FR-006, FR-007, SC-003]

## User Story 4 (P1)

**Independent test** · Compare both return paths with practice receipts and source evidence, including missing and expired proof.

- [x] T012 [US4] Fail compatible, late, incompatible and unsafe return assertions including disclosure and cleanup in code/upgrades [FR-005, FR-008, FR-009, FR-010, SC-004, SC-005]
- [x] T013 [US4] Implement paused reversal, coordinated recovery, current peer comparison and separate resume under code/upgrades [FR-005, FR-008, FR-009, FR-010, SC-004, SC-005]

## Verification

- [x] T014 Qualify all ten scenarios through code/upgrades/qualify.py and require public checks in code/.github/workflows with failing tests first [FR-001, FR-004, FR-006, FR-008, FR-009, FR-010, SC-001, SC-002, SC-003, SC-004, SC-005]
- [x] T015 Repeat cumulative suites, strict validation, trace checks, local reviews and corrections in spec/specs/013-exchange-upgrades/evidence.md [FR-005, FR-010, SC-001, SC-002, SC-003, SC-004, SC-005]
- [x] T016 Publish three reviewed private PRs and verify hosted revisions, checks, private access and contracts/code-pin.yaml with contracts/spec-pin.yaml [FR-001, FR-010, SC-001, SC-005]
- [x] T017 Record conditional admission for the verified actual heads in spec/openspec/changes/rehearse-exchange-upgrades/decision.md [FR-010, SC-001, SC-002, SC-003, SC-004, SC-005]

## Dependencies and opportunities to parallelize

Complete setup and foundation first. The smallest testable increment is
the inert release decision. Each story then uses its predecessor, with
failing regressions before every behavior or correction. Only independent
read-only inventories and separate isolated test groups may overlap.
After admission recheck each changed head. Follow the [owner sequence](../../openspec/changes/verify-installed-peer-exchange/standing-directions.md)
and record main verification and exact restoration separately before 014.
