# Tasks for participant opt-in

[Specification](spec.md) · [Plan](plan.md) · [Ratified scope](../../openspec/changes/add-participant-opt-in/decision.md)
Paths start at the assembly root. Record exact results in
`spec/specs/009-participant-opt-in/evidence.md`.

## Setup

- [x] T001 Verify owner revision, 002 snapshot, branches and explicit selection in the [decision record](../../openspec/changes/add-participant-opt-in/decision.md) [FR-001]
- [x] T002 Check constitution, prerequisites, 16 checklist items, traceability and analysis in `spec/specs/009-participant-opt-in/analysis.md` [FR-001, FR-009]

## Foundation

- [x] T003 Verify strict validation, all immutable sources, runtime input inventories, independent isolation and removal before tests per `spec/specs/009-participant-opt-in/quickstart.md` [FR-009, FR-010, SC-005]
- [x] T004 Reproduce the entire 008 baseline and separate validation checks in `spec/specs/009-participant-opt-in/evidence.md` [SC-005]
- [x] T005 Demonstrate failing 009 coverage in `spec/ci/test_trace.py`, then extend `spec/ci/trace.py` and rerun [FR-009, SC-005]

## User Story 1 · Review (P1)

**Independent test** Verify four isolated views, denied role expansion, cancellation and single-use prompts.

- [x] T006 [US1] Add failing isolation, scope, terminal, review and cancellation checks in `code/participant/test_participant.py` [FR-001, FR-002, FR-003, FR-004, SC-001]
- [x] T007 [US1] Implement restricted endpoints, process boundaries, review and prompt handling in `code/participant/session.py`, `code/participant/client.py` and `code/participant/transport.py`, rerun through `code/participant/run.py` [FR-001, FR-002, FR-003, FR-004, SC-001]

## User Story 2 · Grant (P1)

**Independent test** Observe both grant orders, a single race winner, reset on redraft and separate publication.

- [x] T008 [US2] Capture failing two-party, stale revision and approval cases in `code/participant/test_participant.py` [FR-004, FR-005, SC-002]
- [x] T009 [US2] Implement confirmed grant and validate exact transitions in `code/participant/session.py` and `code/participant/transport.py`, verify against Rust [FR-004, FR-005, SC-002]

## User Story 3 · Revoke (P1)

**Independent test** Withdraw on draft, active and paused routes while counting policy changes, releases and effects.

- [x] T010 [US3] Capture failing withdrawals, approval races, blocked work, regrant and emergency pause checks in `code/participant/test_participant.py` [FR-006, FR-007, SC-003]
- [x] T011 [US3] Implement revocation consequences in `code/participant/session.py` and `code/participant/transport.py`, recheck independent effects [FR-006, FR-007, SC-003]

## User Story 4 · Uncertainty and disposal (P2)

**Independent test** Disrupt a reply, exhaust capacity and close clients. Inspect authoritative state, redaction and removal independently.

- [x] T012 [US4] Capture failing refusal, ambiguity, response validation, redaction and lifetime assertions in `code/participant/test_participant.py` [FR-008, FR-009, FR-010, SC-004, SC-005]
- [x] T013 [US4] Complete bounded response, outcome, expiry and cleanup paths in `code/participant/transport.py`, `code/participant/session.py` and `code/participant/run.py`, rerun cases [FR-008, FR-009, FR-010, SC-004, SC-005]

## Verification

- [x] T014 Verify all scenarios, rerun inherited and new suites, traceability and strict validation in `spec/specs/009-participant-opt-in/evidence.md` [SC-001, SC-002, SC-003, SC-004, SC-005]
- [x] T015 Record local reviews and test-first resolutions in `spec/specs/009-participant-opt-in/evidence.md` [FR-002, FR-007, FR-009, SC-005]
- [x] T016 On publication approval verify hosted checks, private fetches and both assembly pins together in `contracts/spec-pin.yaml` and `contracts/code-pin.yaml` [FR-009, SC-005]
- [x] T017 Obtain explicit reviewed-head admission and record disposition in `spec/openspec/changes/add-participant-opt-in/decision.md` [SC-005]

## Dependencies and opportunities to parallelize

T001–T005 block every story. The first useful increment is review and
cancellation. Each story depends on its predecessor and shares files.
Run each failing case before its implementation. Verify unchanged
assertions after each change. Independent baseline groups can run alongside
one another after T003. Publication was approved for T016. The
[owner admitted T017](../../openspec/changes/add-participant-opt-in/decision.md#t017-admission)
for 009 only. QA, merge and feature 010 remain on hold.
