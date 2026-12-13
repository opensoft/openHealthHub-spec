# Tasks for the exchange foundation

**Input** [Specification](spec.md) · [Plan](plan.md) · [Change](../../openspec/changes/define-exchange-baseline/proposal.md)

Retrospective. Checked boxes mean the result exists and was inspected or rerun.
They do not attest that tasks ran in this order in the original implementation.
Paths start at the assembly root. References in parentheses identify coverage.

## Setup

- [x] T001 Record assembly, component and independent contract pins in `spec/contracts/upstreams.lock.json` (FR-001).
- [x] T002 [P] Verify the synthetic scope and exclusions in `spec/openspec/changes/define-exchange-baseline/design.md` (FR-002).

## Foundation

- [x] T003 Export only locked Git objects and compare the packaged contracts in `code/tests/qualify.py` (FR-001, FR-002).
- [x] T004 Verify isolated peer creation and generated identities in the comparison fixture in `code/tests/test_comparison.py` (FR-002).

## User Story 1 (P1) - Reproduce the reference

**Independent test** Verify locks and run the 45 upstream cases without an installed site.

- [x] T005 [US1] Reproduce the native interoperability suite through `code/tests/qualify.py` and verify schema bytes on both sides (FR-001, FR-002, SC-003).
- [x] T006 [US1] Verify that the separate patient-link 1.0 revocation and receipt are incompatible with the clinical channel in `code/tests/test_comparison.py` (FR-010).

## User Story 2 (P1) - Preserve review outcomes

**Independent test** Compare both synthetic pairs through correction, withdrawal and replay.

- [x] T007 [US2] Check signed finality and denial of unconfirmed facts in `code/tests/test_comparison.py` (FR-003, SC-001).
- [x] T008 [US2] Check exact target identities and advancing versions in `code/src/main.rs` (FR-004, FR-005).
- [x] T009 [US2] Reproduce correction, prior hold, submitted review, replacement read, withdrawal and stale-read refusal in `code/tests/test_comparison.py` (FR-004, FR-005, SC-001).
- [x] T010 [US2] Replay every notice, count receipts and pending rows in `code/tests/test_comparison.py` and run the upstream restart and conflicting-replay case through the driver (FR-006, SC-001).

## User Story 3 (P2) - Reject misleading evidence

**Independent test** Run the committed examples and negative mutations without live credentials.

- [x] T011 [US3] Verify pointer-only notices against `spec/contracts/v1/event.schema.json` and reject extra fields in the checker (FR-007, SC-002).
- [x] T012 [US3] Verify bindings, mapping and digest in `code/src/main.rs` against the route and receipt schemas (FR-008, SC-002).
- [x] T013 [US3] Exercise mismatched bindings, wrong receipts, paused routes, historical grants and unresolved outcomes in `code/tests/test_comparison.py` (FR-008, FR-009, FR-010, SC-002).

## Verification

- [x] T014 Record exact suite outcomes, pin identities and offline limits in `spec/specs/001-exchange-foundation/evidence.md` (SC-001, SC-002, SC-003).

## Dependencies and opportunities to parallelize

T001 and T002 are independent. T003 and T004 precede all stories. The first
useful increment is US1. US2 and US3 can run independently with separate
temporary recipients. Serialize edits to shared files. T014 follows all suites.
Approval and deployment are outside this implementation checklist.
