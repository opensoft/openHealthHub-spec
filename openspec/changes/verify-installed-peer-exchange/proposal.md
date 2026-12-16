# 010 · Installed peer exchange

**Proposed for ratification.** Follows [009](../add-participant-opt-in/decision.md). The [shared gates](gates.md) apply.

## Why

The native comparison uses temporary SQLite ledgers, while the installed
Frappe tests exercise administration. Neither proves that a committed
openChart change reaches an installed openPractice site through Rust.

## What Changes

- Install the pinned applications in separate Frappe sites with separate databases. Use a third site for the administration app.
- Compare a native control with a separately provisioned hub route. Trace signing, notification, receipt, fresh facts, correction and withdrawal through the actual site ledgers.
- Exercise the existing screen, independent participant clients and separate approver. Verify denied and ambiguous outcomes against durable state for two tenants.
- Prove that pausing the hub prevents a hub effect while the independent direct control still works.

## Capabilities

### New Capabilities

- `installed-peer-exchange` — a verifiable round trip between installed peers using the running exchange.

### Modified Capabilities

None. Existing clinical, delivery, management and participant contracts remain in force.

## Impact

Add local site adapters, observers and a qualification launcher under `code/`.
Use the [peer lock](../../../contracts/upstreams.lock.json) and
[Exchange API](../../../specs/004-exchange-api/contracts/exchange.md). Preserve the
pinned upstream revisions and direct delivery. A missing supported integration
surface blocks the affected proof and requires an owner decision before any peer change.

One Spec Kit handoff to `spec/specs/010-installed-peer-exchange` after approval and its predecessor gate.
Qualification stays inside disposable synthetic environments. No QA change, live access,
deployment, admission, merge or archive is authorized by this proposal.
