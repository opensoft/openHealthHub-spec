# Implementation plan for upgrade and rollback

**Branch** `013-exchange-upgrades` · **Date** 2026-12-16 · [Specification](spec.md)
· [Ratified scope](../../openspec/changes/rehearse-exchange-upgrades/decision.md)

## Summary

Move an existing installation from 0.12.0 to 0.13.0 under a durable
fence, then prove compatible and coordinated returns on populated
disposable installations. Use only the approved synthetic profile.

## Constitution check before design

I requires the ratified scope, synthetic operation and independent
isolation. II reserves truth and review to the installed sites. III pins
facts 2.0 and link 1.0 independently, with no retired contract or OpenEMR
eligibility. IV requires fresh checks on every effect and forbids a second
sender. V requires entry before the baseline, then failing assertions
before implementation. No change to these principles is required.

## Technical context

Use the Rust service, private PostgreSQL 15.20 and Python 3.12 supervisor
on the [012 platform](../012-exchange-package/plan.md), its locked 129 crates,
offline builder and separate signer. Preserve the 768 MiB isolated target,
volatile cluster, original 240-second authority, 64 decisions and 30-second
leases. Stop on failed prerequisites. See [research](research.md),
[records](data-model.md) and the [operator contract](contracts/upgrade.md).

## Independent population oracle

Use two distinct tenant bindings with separate clusters, trust and
installed chart and practice pairs. Keep a third peer pair as a control.
For each tenant require one settled delivery with one consumed read, one
unsettled dispatch at attempt one, one queued delivery and one held delivery.
Revoke one participant grant after sealing the backup. Revocation applies
to that entire binding. Confirm four jobs, one receipt, one consumed
request, one hold, three outstanding chart notifications and zero senders.
Check the original attempts, deadlines, encrypted witness and both peer
inventories before and after migration. Never release these revoked routes.

For separate authorized return cases use a settled delivery and a sealed
checkpoint. In the late case add one independently committed practice receipt
with an unconfirmed service outcome. Require one new generation and two
confirmed receipts after recovery. Compare both peers, source acceptance,
holds and read history before separate approval. No billing, control or
clinical mutation by the upgrade. Use fresh independent runs for more cases.

## Project structure

- `spec/specs/013-exchange-upgrades` owns [tasks](tasks.md), planning, contract, [rehearsal](quickstart.md) and execution evidence. Extend `spec/ci` trace checks.
- `code/upgrades` owns the candidate package, compatibility plan, coordinator, migration, evidence and operator rehearsal. Use `code/durable-delivery/src/bin/recovery` for the Rust service and reuse `code/distribution`, `code/installed` and `code/recovery`.
- `code/ci` and `code/.github/workflows` verify public inputs. Keep proprietary fixtures local. Update the assembly plan reference and coordinated pins.

## Delivery and validation

Proceed from compatibility to upgrade, interruption and return. Test failures
first and separately verify the migration before installed use. Interrupt
each durable action, contend for ownership, present contradictory records
and stale components, and prove both safe return paths and refusal. Repeat
all inherited checks, then complete local review and verify the actual
hosted heads before applying standing conditions.

## Constitution check after design

I · Isolated offline pair, independent checks and teardown. II · Both peers
retain authority and evidence, with separate billing and control inventories.
III · Fixed versions and component generations, refused substitutions.
IV · Original deadlines, irrevocable holds on revoked bindings, no handback
without reconciliation and independent approval. V · Trace each story,
refusal and interruption through entry, red and green evidence, validation,
review and conditional admission. Runtime evidence is still required.

## Complexity tracking

Separate the database record from the external transition evidence so
one restore cannot erase both. Retain the earlier release for a verified
return. Checkout reuse is limited to the owner-approved exception with
exact restoration. No upstream change, rollout or archive.
