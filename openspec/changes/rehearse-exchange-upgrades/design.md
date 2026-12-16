# Design · Upgrade and rollback

## Context

The [proposal](proposal.md) starts with a populated installation of the
[012 package](../package-exchange-runtime/design.md). A schema change,
a service restart and a Frappe migration can finish at different times.
An old binary cannot safely interpret every new state.

## Goals / Non-Goals

Prove upgrade and reversal between two independently identifiable releases
on disposable targets. Preserve all commitments, holds and revocations.
Exclude unattended rollback, live upgrades and any relaxation of clinical
or peer compatibility.

## Decisions

### Plan the transition as one unit

Use the actual earlier package and a distinct candidate with a real,
versioned additive migration for the upgrade journal. Repackaging identical
bytes under another version provides no migration evidence. Pin both
manifests, their supported configuration and schema ranges, the Frappe app,
adapters, participant clients and database prerequisites. Classify each
transition as compatible, recoverable through a checkpoint, or refused.
Unsupported combinations never reach a migration step.

### Keep an independent transition record

Record preparation, pause and drain, verified checkpoint, migration, binary
switch, validation and handback under a single transition identity. Persist
intent before an effect and its verified outcome afterwards. Exclude raw
clinical data, credentials and native messages. Only one coordinator owns
a generation. Recovery compares actual state with the journal and refuses
a concurrent or incompatible plan. Blindly replaying a migration can repeat
effects across databases.

### Choose rollback by compatibility

Retain the verified earlier artifacts. Switch binaries back only when both
schema and configuration remain readable and all new effects are accounted
for. Otherwise require [coordinated recovery](../recover-exchange-service/design.md)
with a new generation and independent high-water evidence. Prove refusal
of unsupported downgrade using an incompatible manifest. Prevent serving
while any participant's version, authority or checkpoint remains unknown.
Keep recovery and approval separate.

## Risks / Trade-offs

- A mixed stack may expose partial changes. Require a single readiness
  decision covering every process and reject stale clients at their boundary.
- A rollback can lose a late receipt. Interrupt at each durable transition
  and compare receiver and source evidence with the preserved journal.
- Recovery material ages during a drill. Reject expired checkpoints and
  preserve the original deletion deadline across copies.

## Migration Plan

Populate two tenants with settled, pending, uncertain, revoked and held
work. Rehearse successful upgrade, interruption, compatible downgrade and
coordinated restore using the [transition cases](specs/exchange-upgrades/spec.md).
Start paused after a transition and require a separate resume decision.
Destroy both installations and temporary backups at the end.
