# Tasks for the offline exchange package

**Input** [Spec](spec.md), [plan](plan.md), [approved change](../../openspec/changes/package-exchange-runtime/proposal.md)
and [contract](contracts/package.md). All paths are relative to the assembly.

## Setup

- [x] T001 Confirm ratified package inputs, 011 admission and all three bases in spec/openspec/changes/package-exchange-runtime/decision.md [FR-001, FR-005]
- [x] T002 Verify checkout preservation, both constitution reviews, artifacts, read-only analysis and trace design under spec/specs/012-exchange-package [FR-001, FR-005, FR-010]

## Foundation

- [x] T003 Verify all inherited gates, builder lock, empty targets, independent trust, isolation and teardown in spec/specs/012-exchange-package/evidence.md before any suite [FR-001, FR-002, FR-003, FR-004, FR-005, FR-006, FR-010, SC-005]
- [x] T004 Reproduce the 721 checks through code/recovery and reconcile observations and removals in spec/specs/012-exchange-package/evidence.md [FR-005, FR-007, FR-010, SC-003]
- [x] T005 Require 012 in spec/ci/test_trace.py with a failing regression first, then implement and verify spec/ci/trace.py [FR-001, FR-010, SC-001]

## User Story 1 (P1)

**Independent test** · Compare complete release bytes and reject substitutions without relying on embedded verification.

- [x] T006 [US1] Write failing inventory, trust, exclusion and clean-build assertions in code/distribution [FR-001, FR-002, FR-003, SC-001]
- [x] T007 [US1] Implement the offline build, manifest, guide, detached signature and verification under code/distribution [FR-001, FR-002, FR-003, SC-001]

## User Story 2 (P1)

**Independent test** · Inspect a valid inert plan and compare target state after every refusal.

- [x] T008 [US2] Write failing configuration, trust, unsafe target, role, bounds and disclosure checks in code/distribution [FR-004, FR-005, SC-002]
- [x] T009 [US2] Implement closed schema, reference resolution, inert example and read-only preflight in code/distribution [FR-004, FR-005, SC-002]

## User Story 3 (P1)

**Independent test** · Provision two separate releases from the same verified bytes with separate trust and real installed peers.

- [x] T010 [US3] Write failing offline install, missing dependency, disabled state and authorized peer checks in code/distribution [FR-005, FR-006, FR-007, SC-002, SC-003]
- [x] T011 [US3] Implement isolated setup, migration, supervision and installed exchange in code/distribution using the code/durable-delivery service [FR-003, FR-005, FR-006, FR-007, SC-003]

## User Story 4 (P1)

**Independent test** · Interrupt durable steps, repeat on populated state, restart and inspect only owned cleanup.

- [x] T012 [US4] Write failing repeat, conflict, interruption, restart and ownership tests in code/distribution [FR-008, FR-009, FR-010, SC-004, SC-005]
- [x] T013 [US4] Implement scoped recovery, controlled restart and removal in code/distribution [FR-008, FR-009, FR-010, SC-004, SC-005]

## Verification

- [x] T014 Qualify all eleven scenarios and rerun inherited, new and hosted-compatible checks with failing validation tests first in code/distribution and code/.github/workflows [FR-001, FR-002, FR-007, FR-010, SC-001, SC-002, SC-003, SC-004, SC-005]
- [x] T015 Record local panel reviews and red then green results for every correction in spec/specs/012-exchange-package/evidence.md [FR-001, FR-003, FR-004, FR-007, FR-008, FR-009, FR-010]
- [x] T016 Publish the three private PRs, coordinate both contracts pins and gitlinks in one assembly commit and verify hosted results in spec/specs/012-exchange-package/evidence.md [FR-001, FR-002, FR-010, SC-001]
- [x] T017 Record conditional admission on reviewed revisions in spec/openspec/changes/package-exchange-runtime/decision.md only with complete evidence [FR-010, SC-005]

**Required after admission** under the [standing directions](../../openspec/changes/verify-installed-peer-exchange/standing-directions.md).
Verify the ordered merges, the two final component pins, all three mains
and exact 002 restoration. These results are pending at admission. Record
them on [assembly PR 13](https://github.com/opensoft/openHealthHub/pull/13)
after verification. Do not begin 013 until they pass.

## Dependencies

T001–T005 precede story work. Each story builds on the previous one.
Within each pair require the failing behavior before the implementation.
Recheck modified artifacts and preflights. Independent inventories and
disposable groups can run concurrently within resource limits. T014–T017
are ordered. No later step excuses missing earlier evidence.
