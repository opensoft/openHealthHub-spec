# 011 · Service restart and recovery

**Proposed for ratification.** Follows [010](../verify-installed-peer-exchange/proposal.md). The [shared gates](../verify-installed-peer-exchange/gates.md) apply.

## Why

The installed path must survive process loss without repeating a receiver
effect or restoring stale authority. A clean end-to-end run cannot prove recovery.

## What Changes

- Run the Rust service as a separately restartable process with a bounded worker pool, durable PostgreSQL state and independent recovery records.
- Stop the source, service, worker and receiver at defined transaction boundaries. Recover missed sends and ambiguous receipts without inventing progress.
- Rehearse coordinated restore and reversal to a single sender. Require reconciliation, fresh authority and independent approval before resuming.

## Capabilities

### New Capabilities

- `exchange-recovery` — restart, fenced restore and safe handback across the installed relationship.

### Modified Capabilities

None. Existing clinical, delivery, management and participant contracts remain in force.

## Impact

Extend the service lifecycle and recovery tooling under `code/`.
Preserve the [delivery rules](../add-exchange-runtime/specs/durable-delivery/spec.md)
and [management controls](../../../specs/005-exchange-administration/contracts/management.md).
Durability is across process and database restarts within the run's retention limits.

One Spec Kit handoff to `spec/specs/011-exchange-recovery` after approval and its predecessor gate.
Qualification stays inside disposable synthetic environments. No QA change, live access,
deployment, admission, merge or archive is authorized by this proposal.
