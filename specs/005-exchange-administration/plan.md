# Implementation plan for Exchange Administration

**Branch** `005-exchange-administration` · **Date** 2026-12-14 · [Spec](spec.md) · [P2-1 through P2-4](../../openspec/changes/add-exchange-runtime/owner-ratification.md) at 7f370b81ecaf133b2f05d955436c6be456d7cfc7.

## Summary

Add the [administration capability](../../openspec/changes/add-exchange-runtime/specs/exchange-administration/spec.md) to the running 004 synthetic pilot. One service per pinned relationship. Qualify two isolated tenants. Leave the direct control, QA and clinical profile unchanged.

## Technical Context

Reuse locked Rust, mutual TLS, in-memory run authority, encrypted PostgreSQL 15 ledger and backup, Python 3.12 and the existing disposable Docker runner. Add a small Frappe app with a POST-only method. Use a synthetic session and credential broker in isolation. A live site install is excluded. Keep the 003 30-second lease, three-attempt ceiling and 2/4-second backoff. A retry requests at most one existing eligible attempt. No availability target. Bound the HTTP and adapter channels with existing deadlines.

## Constitution Check

| Principle | Before design | After design |
| --- | --- | --- |
| I | Ratified synthetic loopback only | Separate 005 checkout, locked peers, disposable identities, no ports or mounts. Require the entry watchdog before cases. |
| II | Existing participant responsibilities remain binding | Independent opt-ins and no management endpoint for facts, billing, correction or hold release. |
| III | Two independent native contracts | Review digest covers immutable binding and mapping. No editing pins through management. |
| IV | No grace after revocation or pause | Serialize revision checks and audit, fence stale data operations, retain the 003 claim and independent receiver proof. |
| V | Test-first and separate decisions | Preserve first-failure evidence, all 165 inherited cases, new negatives, hosted checks, review and owner decision separately. |

No design exception. Runtime outcomes remain unproved until qualification. A missing preflight blocks the first execution.

## Project Structure

- `spec/specs/005-exchange-administration/` contains [research](research.md), [data model](data-model.md), [contract](contracts/management.md) and [reproduction](quickstart.md).
- `code/durable-delivery/src/bin/exchange/` owns the control listener, typed commands, revision and data gates. `code/durable-delivery/src/` owns sealed state and recovery.
- `code/exchange_admin/` contains the separate Frappe client. `code/tests/` holds the HTTPS black-box and session fixtures. `code/ci/` owns the disposable build and watchdog. `spec/ci/` checks coverage.

## Delivery and validation

Follow 5.1–5.4 in [OpenSpec tasks](../../openspec/changes/add-exchange-runtime/tasks.md). Record analysis first. Inject concurrent approvals, missing participant, UI loss, adapter interruption, late pause, audit failure and abandonment. Freeze the red checkpoint before behavioral changes. Rerun all suites, inspect diffs and verify both assembly pins together. Roll back a pilot by retiring its namespace. No route migration or live installation.

## Complexity Tracking

A separate control thread can pause while the exchange waits for a private adapter. It never shares the adapter pipe. Retry runs on the serialized delivery path to preserve ordering. Do not issue site credentials or introduce a second policy database.
