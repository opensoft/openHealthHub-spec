# Design · Service restart and recovery

## Context

The [proposal](proposal.md) applies [DD1–DD4](../add-exchange-runtime/specs/durable-delivery/spec.md)
to [installed peers](../verify-installed-peer-exchange/design.md). A service
process, a durable store and an independent recovery witness have different
failure domains. Killing a worker proves less than losing the database.

## Goals / Non-Goals

Recover committed work exactly once per binding across process restarts and
coordinated restore. Retain at-least-once transport. No permanent installation,
cross-site failover, extended authority or production recovery objective.

## Decisions

### Separate the service lifetime from a test harness

Use a separately supervised Rust executable, bounded workers and a real
PostgreSQL data directory that survives a process restart within the disposable
run. Preserve independent site stores. Keep an external monotonic recovery
generation, high-water evidence, pause and revocation state outside the backup
set. A counter restored beside the database cannot distinguish an old copy.
Protect decision budgets and consumed requests against restart. Treat a
missing or inconsistent witness as a reason to remain closed.

### Recover from records, not elapsed time

After an ordinary restart, verify binding, generation, grant and pause state
before eligible work. Recover the source outbox and inspect receiver evidence
before retrying an uncertain effect. Preserve the three-attempt ceiling,
30-second lease and 2- then 4-second backoff. Reject stale commits and protect
other encounters from a blocked predecessor. Observe the original commit,
receipt and effect counts using a reader independent of worker status.

### Coordinate restore and sender handback

On restore, advance the external generation, invalidate old workers and
credentials, and start paused. Compare source, hub, practice, consumed reads
and the independent high-water record. A committed withdrawal or revocation
survives a stale snapshot. A mismatch stays held until independently resolved.
Require fresh authority and a distinct approver. Never roll back one ledger
and assume the others followed.

For the isolated reversal drill, stop new admissions, drain or explicitly
hold every in-flight event, reconcile through a common checkpoint and fence
the old sender. Verify that the new sender starts only after the approved
handover. The reverse transition uses the same procedure. When evidence is
ambiguous leave both paused. A live handover is outside scope.

## Risks / Trade-offs

- Artificial exceptions can skip durability boundaries. Use process stops
  with independent commit observations on either side of each boundary.
- A restore could renew a lease or extend a retention clock. Compare against
  the independent generation, original creation and authority deadlines.
- Double dispatch may appear successful. Count business effects and settled
  receipts separately from network attempts.

## Migration Plan

Build disposable checkpoints on populated 010 fixtures. Rehearse ordinary
restart, stale restore and reversal under the [required cases](specs/exchange-recovery/spec.md).
On failure fence all workers, retain only redacted discrepancies and destroy
the run. No recovery record is imported into another environment.
