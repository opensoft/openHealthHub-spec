# Tasks for route authorization

**Input** [Spec](spec.md), [plan](plan.md) and [RA1–RA3](../../openspec/changes/add-exchange-runtime/specs/route-authorization/spec.md).
All paths are relative to the assembly.

## Setup

- [x] T001 Verify the decision and baseline against `spec/openspec/changes/add-exchange-runtime/owner-ratification.md` and `contracts/spec-pin.yaml`. [FR-001, SC-004]
- [x] T002 Check the constitution, upstream pins and task coverage for `spec/specs/002-route-authorization/plan.md`. [FR-002, SC-004]

## Foundation

- [x] T003 Create an isolated crate manifest in `code/route-authorization/Cargo.toml` with a separate lockfile. [FR-007]
- [x] T004 Record a failing loopback, expiry and disposable trust preflight in `code/route-authorization/tests/isolation.rs`. [FR-001, FR-007, SC-004]
- [x] T005 Implement the authenticated transport, address and lifetime checks in `code/route-authorization/src/transport.rs` and `code/route-authorization/src/lib.rs`. [FR-001, FR-007, SC-004]

## User Story 1 (P1)

**Independent test** Verify the eligible role for every operation and deny alternate routes.

- [x] T006 [US1] Write failing role and binding tests in `code/route-authorization/tests/authorization.rs`. [FR-001, FR-002, FR-003, SC-001]
- [x] T007 [US1] Enforce route, profiles, opt-ins, approval and permissions in `code/route-authorization/src/lib.rs`. [FR-001, FR-002, FR-003, SC-001]

## User Story 2 (P1)

**Independent test** Invalidate an admitted read before release and assert zero effects.

- [x] T008 [US2] Write failing outage, pause, key, revision and expiry tests in `code/route-authorization/tests/authorization.rs`. [FR-004, FR-005, SC-002]
- [x] T009 [US2] Recheck current authority and fence pending actions in `code/route-authorization/src/lib.rs`. [FR-004, FR-005, SC-002]

## User Story 3 (P2)

**Independent test** Compare historical authorization to exact published versions.

- [x] T010 [US3] Write failing historical permit and forbidden-read tests in `code/route-authorization/tests/authorization.rs`. [FR-006, SC-003]
- [x] T011 [US3] Require independently scoped prior publication evidence in `code/route-authorization/src/lib.rs`. [FR-006, SC-003]

## Verification

- [x] T012 Record isolated results, 57 regression outcomes and scope limits in `spec/specs/002-route-authorization/evidence.md`. [SC-001, SC-002, SC-003, SC-004]
- [x] T013 Obtain separate review, hosted checks and admission before advancing the feature in `spec/openspec/changes/add-exchange-runtime/tasks.md`. [Owner admission on 2026-12-14](../../openspec/changes/add-exchange-runtime/002-admission.md). [SC-004]

## Review corrections before T013

- [x] T014 Exercise blocked egress, isolated trust and abandoned process cleanup before running synthetic cases in `code/route-authorization/isolated.py` and the hosted path `code/ci/validate.py`. [FR-007, SC-004]
- [x] T015 Add failing regressions for rebinding, historical permit reuse, grant changes, duplicate identities, shared retirement and fragmented TLS in `code/route-authorization/tests/`. [FR-001, FR-002, FR-003, FR-004, FR-005, FR-006, SC-001, SC-002, SC-003]
- [x] T016 Correct the authority and transport under `code/route-authorization/src/`, rerun all checks and record aggregate evidence. [FR-001, FR-002, FR-003, FR-004, FR-005, FR-006, FR-007, SC-001, SC-002, SC-003, SC-004]
- [x] T017 Add hosted PR checks in `code/.github/workflows/` and `spec/.github/workflows/`. Keep admission separate. [SC-004]

## Dependencies and opportunities to parallelize

T001–T005 precede the role checks. Capture all story failures before implementing
the guard. Prove US1, US2 and US3 in order. Keep edits to shared files sequential.
The original offline suite may run independently. Stop before 003.
