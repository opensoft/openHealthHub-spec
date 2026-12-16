# Feature 009 · Participant opt-in and revocation

**Proposed for owner ratification.** The [decision record](decision.md)
covers scope selection, the checkout exception and the verified starting points.

## Why

[008](../add-frappe-administration-screen/decision.md#t017-admission)
lets administrators see whether both sides have agreed to a route.
Each participant still needs its own way to inspect exactly which draft it
would accept, opt in independently and withdraw that permission safely.

## What Changes

- Give the source and destination separate, isolated terminal clients.
  Each can review one provisioned synthetic route and grant or revoke
  only its own opt-in. Keep both clients outside Frappe.
- Show the assigned side, tenant and route aliases, state, both decisions,
  revision and full draft digest. Require a fresh, explicit confirmation
  for each change. Make stale decisions and uncertain outcomes visible.
- Preserve separate publication and resumption by the approver. Revoking
  an active opt-in pauses the route. Regranting leaves it paused.
- Qualify both sides in two disposable synthetic tenants against the real
  Rust service. Independently verify authority, concurrent changes,
  release boundaries, isolation, redaction and cleanup.

## Capabilities

### New Capabilities

- `participant-opt-in` — review and change one side's permission on an
  exact route draft through a restricted participant client.

### Modified Capabilities

None. Preserve [Management v1](../../../specs/005-exchange-administration/contracts/management.md),
[administration controls](../add-exchange-runtime/specs/exchange-administration/spec.md),
the seven Frappe operations and the [006 disposition](../assess-openemr-read-only/006-admission.md).

## Impact

The proposed work adds local participant clients, a restricted transport
adapter and disposable qualification fixtures in the code repository.
It also needs specification evidence, traceability and eventual assembly
pins. Hand off to `spec/specs/009-participant-opt-in` after ratification.

Participant opt-in is permission for a route. Patient consent, identity,
links and clinical access checks remain independent. Exclude enrollment,
new service endpoints, shared sites, QA, real credentials or records,
deployment and changes to the existing clinical or management contracts.
Publication, admission, merge and archive require separate decisions.
