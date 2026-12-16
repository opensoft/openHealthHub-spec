# Implementation plan for independent participant opt-in

**Branch** `009-participant-opt-in` · **Date** 2026-12-15 · [Specification](spec.md)
· [Ratified authority](../../openspec/changes/add-participant-opt-in/decision.md)
at `0541cc0549bfbcc6c694eea64fd5dd61be0b8fa7`.

## Summary

Provide each side with independent review and explicit grant or withdrawal
outside Frappe. Keep the seven existing operations and clinical contracts
unchanged. No enrollment, real identity, shared site, QA or deployment.

## Technical Context

Use [the existing runtime](research.md) on Linux amd64. Python terminal
and decision processes communicate through private bounded pipes with
a fixed transport to Rust and disposable PostgreSQL. Two tenants and four
assignments. TLS deadline at most five seconds. Maximum 240 seconds per
service and 64 decisions including reviews. Use independent fresh fixtures
to stay within the budget. No polling, new package or persistent store.

## Constitution Check

| Rule | Before design | After design and required proof |
| --- | --- | --- |
| I | Owner approved only isolated synthetic use | Separate processes and fixed bindings, verify closed channels, denied egress and disposal |
| II | Peers retain clinical responsibility | Decisions affect permission only, observe receiver counts and no new clinical rights |
| III | Preserve versioned contracts | Verify all peer copies and mapping before tests and keep exact management wire |
| IV | Require current authority at effects | Race same revisions, revoke during work, verify holds, approval and no duplicates |
| V | Entry before tests and tests before changes | Map PI1–PI6 to cases and retain red to green, local review and separate hosted evidence |

Both design checks pass for scope. Runtime proof remains mandatory.

## Project Structure

Record [model](data-model.md), [interface](contracts/participant.md),
[research](research.md) and [procedure](quickstart.md) in
`spec/specs/009-participant-opt-in`. Group client, adapter, transport,
launcher and cases under `code/participant/`. Reuse `code/tests/pilot.py`
and existing exchange sources unchanged. Extend `spec/ci/trace.py` with
a failing coverage check first. Keep assembly selection explicit.

## Delivery and validation

After prerequisites and independent entry checks reproduce 008. Start
with confinement and review. Add prompt binding, grant and withdrawal,
then ambiguity, limits and independent observations. Require a failing
assertion before each implementation. Test both participant orders, both
tenants and inherited interfaces. Record strict validation, separate local
reviews, limitations and subsequent owner decisions. Roll back by ending
the disposable run, verifying removal and retaining the verified 008 pins.

## Complexity Tracking

Use the approved 009-only checkout exception and restore 002 after each
run. The extra adapter process confines the participant interaction even
though the provisioned credentials can authorize other operations. No
constitutional exception or earlier hosted waiver applies.
