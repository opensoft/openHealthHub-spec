# Feature 007 · Verify Exchange Administration with real Frappe sessions

**Proposed 2026-12-15 · Owner ratification pending.** Brett selected option B
for this proposal and approved [checkout reuse for 007 only](decision.md).
The selection authorizes preparation. Implementation requires a decision
on this revision.

## Why

[Feature 005](../../../specs/005-exchange-administration/spec.md) exercised
the Rust service with a simulated Frappe request context. That leaves open
whether the installed app binds each real login to the right authority and
stops using it when the session ends.

## What Changes

- Install the existing Exchange Administration app in one disposable,
  version-pinned Frappe environment. Exercise the actual HTTP method from
  independent synthetic browser sessions for two tenants.
- Verify session and CSRF enforcement, server-controlled identity and scope,
  loss of access, isolation between requests and rejection of unauthorized
  actions. Require observable Rust decisions for authorized operations.
- Exercise draft, review, publish, pause, resume, retry and redacted audit.
  Keep both participant grants and emergency pause independent of Frappe.
- Check the framework's responses, logs and storage as well as the exchange.
  Prove containment, teardown and expiry on normal and interrupted runs.

## Capabilities

### New Capabilities

- `frappe-session-integration` — qualify an installed, session-bound
  administration client under the [existing administration rules](../add-exchange-runtime/specs/exchange-administration/spec.md).

### Modified Capabilities

None. The [management contract](../../../specs/005-exchange-administration/contracts/management.md),
role boundaries, peer contracts and [006 ineligibility decision](../assess-openemr-read-only/006-admission.md)
stand.

## Impact

The proposed work is limited to the administration client, its disposable
installation and test harness, qualification checks, evidence and assembly
pins. It needs isolated framework dependencies, a database and cache, generated
users and temporary credentials. The handoff is to one Spec Kit feature,
`spec/specs/007-frappe-integration`.

No shared bench, QA change, persistent site, live identity provider, new
clinical source, real data, new route, production deployment or management
privilege is in scope. Publication, admission, merge and archive remain
separate decisions.
