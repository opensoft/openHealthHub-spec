# 013 · Upgrade and rollback

**Proposed for ratification.** Follows [012](../package-exchange-runtime/proposal.md). The [shared gates](../verify-installed-peer-exchange/gates.md) apply.

## Why

A working fresh installation does not show that an operator can upgrade an
existing ledger or reverse a failed change. Restoring old files alone can
lose a receipt or revive a revoked grant.

## What Changes

- Require a compatibility decision for the installed and candidate packages, schemas, configuration and client versions before a change.
- Rehearse a real version transition on populated disposable installations, including a held delivery and a revocation. Interrupt every durable stage.
- Verify rollback to the earlier binary where compatible and controlled recovery where it is not. Reconcile both peers before handback.

## Capabilities

### New Capabilities

- `exchange-upgrades` — versioned upgrades and evidence-preserving rollback of the packaged exchange.

### Modified Capabilities

None. Existing clinical, delivery, management and participant contracts remain in force.

## Impact

Add an upgrade plan, a durable migration journal, compatibility checks and
rehearsal tooling. Cover the service, database, Frappe app, adapters and clients.
Preserve [independent recovery](../recover-exchange-service/proposal.md) and
never replace either upstream peer's clinical schema or change its release policy.

One Spec Kit handoff to `spec/specs/013-exchange-upgrades` after approval and its predecessor gate.
Qualification stays inside disposable synthetic environments. No QA change, live access,
deployment, admission, merge or archive is authorized by this proposal.
