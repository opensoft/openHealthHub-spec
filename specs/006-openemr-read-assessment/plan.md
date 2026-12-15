# Implementation plan for 006

**Branch** `006-openemr-read-assessment` · 2026-12-14 · [Specification](spec.md) ·
[Approved scope, amendment and checkout authority](../../openspec/changes/assess-openemr-read-only/owner-ratification.md)

## Summary

Assess the [OA1–OA4 read surface](../../openspec/changes/assess-openemr-read-only/specs/openemr-read-assessment/spec.md)
against a disposable released source. No new adapter, site, grant, deployment or route.

## Technical context

Linux amd64, Python standard library controller and observer, PHP 8.4.1 or later,
OpenEMR 8.6.0 and MariaDB on a private socket. Use Docker with network disabled,
fresh trust, no host mounts or ports and volatile state. Bound execution to ten
minutes. Two synthetic subjects suffice for the unchanged control. Record relative
decision times. Qualification uses unittest and the existing [005 procedure](../005-exchange-administration/quickstart.md).

## Constitution check

| Principle | Before design | After design |
| --- | --- | --- |
| I | Decision A authorizes isolated assessment | Independent preflight and watchdog required before execution |
| II | Source owns clinical state | Separate control history, no clinical action by reader |
| III | Both independently pinned contracts remain unchanged | Verify all peer copies, mappings and exact source inputs |
| IV | No runtime route or delivery | Compare current authority at read and use, deny uncertain evidence |
| V | Red evidence precedes implementation | Map tests per story, rerun all inherited checks, separate review and admission |

## Project structure

Use `spec/specs/006-openemr-read-assessment` for [research](research.md),
[model](data-model.md), [read contract](contracts/assessment.md), procedure and
evidence. Use `code/assessment/` for source provisioning, observation, classification,
unit tests and disposable execution. Extend `spec/ci/trace.py` with mutation tests.
The assembly carries references and both pin updates.

## Delivery and validation

Resolve all gates before suites. Start with source identity, then compare signing
and history under independent controls, then measure revocation and bound output.
Write failures first for each story. Follow [quickstart](quickstart.md). No migration.
Remove the disposable namespace on interruption and retain the previous pins on
any admission failure. Restore 002 after local qualification.

## 006 amendment implementation

Keep the original observer and the clinical evidence predicate intact.
Count each validated denial in the receiving patient context. Validate both
counts and all independent observations on the host. Only after verified
teardown may the CLI distinguish a reproduced negative assessment from
incomplete execution. Test incomplete observations, permission loss, release
drift, failed teardown and the exact negative case first. Follow the
[report contract](contracts/assessment.md#negative-assessment-of-860).
No change to authority, input pins, shared templates or exchange behavior.

## Complexity tracking

The 006 checkout exception changes only placement. Preserve original Git state
and private file inventory outside the worktree. No constitution waiver.
