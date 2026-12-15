# Implementation plan for Frappe integration

**Branch** `007-frappe-integration` · **Date** 2026-12-15 · [Spec](spec.md) · [Authority](../../openspec/changes/verify-frappe-sessions/decision.md) at `3b00cf835d7c2929974178c3ad8c7f195fba3544`

## Summary

Qualify the installed administration client on two synthetic tenants with a
running Rust service per binding. Retain 005's permission and retry contract
and 006's negative assessment. No site deployment or new route.

## Technical Context

Python 3.11, Frappe 15.128.0, MariaDB 10.11.19, Redis 7.0.15, existing
Rust exchange and PostgreSQL pilot. Use local disposable Linux containers,
private loopback, read-only images, unprivileged processes, volatile mounts
and independent deadlines. Keep the 240-second management authority and
the three-attempt budget. One installed site serves distinct ordinary users.
No external service, real credentials or shared runtime. See [decisions](research.md).

## Constitution Check

| Principle | Before design | After design |
| --- | --- | --- |
| I | Owner approved synthetic isolation | Two contained runtimes, no external routes. Require independent preflight. |
| II | Clinical responsibility remains with peers | Installed role matrix excludes facts, grants and signing. |
| III | Preserve schemas and mapping | Verify six upstream revisions and all contract copies. No new clinical interface. |
| IV | Current authority for every operation | Per-request binding and independent Rust checks. Preserve late fences and original identity. |
| V | Require red before green | [Session contract](contracts/session.md), [state model](data-model.md), acceptance and explicit admission gates. |

Both design checks pass. Runtime conformity still requires evidence.
The owner approved checkout reuse for 007 with exact restoration after each run.

## Project Structure

- `spec/specs/007-frappe-integration/` holds the decision trail and qualification.
- `code/exchange_admin/exchange_admin/` holds the client.
- `code/frappe_qualification/` holds installed fixtures, launcher and checks.
- `code/tests/` and `code/ci/` provide existing isolated Rust peer support.
- `spec/ci/` checks traceability. The assembly owns selection and pins.

## Delivery and validation

Follow [the entry sequence](quickstart.md). Verify sessions and channel
isolation first, approval next, pause and retry third, audit and cleanup last.
For each change observe a specific failing assertion before implementation.
Repeat inherited, installed and private comparisons and review locally.
Destroy the fixture on failure and keep the previous assembly pins until
authority to publish. No merge or QA changes.

## Complexity Tracking

The second runtime prevents site access to the Rust ledger and transport
keys. The installed check adds startup cost but supplies proof the simulated
context cannot. Record unsupported environments explicitly. No additional
constitutional exception is required.
