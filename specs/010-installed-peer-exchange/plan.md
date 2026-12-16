# Implementation plan for installed peer exchange

**Branch** 010-installed-peer-exchange · **Date** 2026-12-15 · [Spec](spec.md)
· [Ratified packet](../../openspec/changes/verify-installed-peer-exchange/decision.md)
· [Standing directions](../../openspec/changes/verify-installed-peer-exchange/standing-directions.md)

## Summary

Qualify the native chart → Rust → practice path and reverse facts read
on disposable sites. Compare against a separately installed direct
relationship. Include management, participant decisions, outage and
historical withdrawal. No upstream change, live service, QA, new public
contract, clinical automation or deployment.

## Technical Context

Use the [research decisions](research.md), [state model](data-model.md)
and [interface](contracts/installed.md). Linux amd64 containers, Python
3.11 Frappe 15.128.0, MariaDB 10.11.19 and Redis 7.0.15 sit beside the
existing Rust and PostgreSQL 15 pilot and the sandboxed 008 browser.
Use two tenant bindings, one independent direct comparison and separate
administration. Fresh service per independent run. Stage before the
240-second grant, never exceed 64 decisions, retain the native transport
and Rust deadlines and use the 600-second independent expiry ceiling.

## Constitution Check

| Principle | Before design | After design and required evidence |
|---|---|---|
| I | Approved packet and Q2 checkout exception, only synthetic work | Independent sites, loopback and watchdog preflights, deny shared inputs, compare disposal inventories |
| II | Native peers own signing and review | Real transactions and review status, observe no charge, submission or prior change |
| III | Distinct contracts and immutable mapping | Check all copies and migration, 2.0 only after retirement, fresh reads and negative version cases |
| IV | Two participants, separate publisher and live authority | Recheck at effect and release. Q6 scoped confirmation, conditional historical evidence, pause precedence |
| V | Prior merged admission and explicit selection required | Entry proof before 535 baseline checks, red then green, 17 installed scenarios, independent review, hosted exact heads and conditional admission |

Both design reviews pass at the planning level. Runtime compatibility,
isolation, installed behavior and release remain unproven until measured.

## Project Structure

- Keep records in `spec/specs/010-installed-peer-exchange` and trace
  validation in `spec/ci`. OpenSpec governs scope and owner decisions.
- Place the launcher, site setup, relays, observer and executable cases in
  `code/installed`. Reuse `code/frappe_qualification`, `code/participant`
  and the Rust pilot in `code/tests`. Keep private code outside Git.
- Extend only the necessary private authorization and observer paths in
  `code/durable-delivery/src/bin/exchange` and its existing adapters. Keep the old control available.
- Pin both component commits and digests together in the assembly.

## Delivery and validation

Follow the [quickstart](quickstart.md). First prove installation and
independent activation. Then prove atomic delivery and receipt, fresh
review and correction, withdrawal, outage and cleanup. Run failing checks
before each behavior and fix. Inspect partial setup and abandonment
independently. Reject any skipped scenario. Complete local reviews,
private hosted pin verification and exact-head checks. Apply Q4 only on
complete evidence. Dispose of scoped resources on failure, retain the
verified predecessor, and restore 002 exactly. No archive.

## Complexity Tracking

Separate sites prevent shared effects from masquerading as delivery.
The local observer authorized under Q6 is needed because the practice
lacks an exact receipt lookup. The independent direct control, existing
SQLite suite and installed path provide different evidence. No principle
waived. Treat any missing proof as a hold.
