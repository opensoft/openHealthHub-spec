# Feature 008 · Frappe administration screen

**Ratified 2026-12-15.** The [owner record](decision.md) distinguishes
scope selection and checkout permission from ratification of this change.

## Why

[007](../verify-frappe-sessions/proposal.md) proved that installed Frappe
sessions can reach the correct Rust service over HTTP. Administrators still
need a screen that shows what they are authorizing and tells them when an
operation's outcome is unknown.

## What Changes

- Add one role-aware screen to the installed Exchange Administration app.
  An editor drafts and reviews, an approver reviews, publishes and resumes,
  an operator reviews, pauses and retries, and an auditor reads redacted decisions.
- Show the reviewed revision, digest, route state and independent grant
  indicators where authorized. Make stale state, uncertain results and
  loss of session safe, explicit and keyboard accessible.
- Use a pinned, isolated browser with real synthetic Frappe logins for two
  tenants. Verify actions through the screen against independent Rust
  observations and receiver counts. Check recovery, confinement, disclosure
  and cleanup, including interrupted runs.

## Capabilities

### New Capabilities

- `frappe-administration-screen` — operate and inspect one assigned synthetic
  route through the seven existing management operations in a browser.

### Modified Capabilities

None. Preserve [Management v1](../../../specs/005-exchange-administration/contracts/management.md),
[installed session controls](../verify-frappe-sessions/specs/frappe-session-integration/spec.md)
and the [006 disposition](../assess-openemr-read-only/006-admission.md).

## Impact

The change affects the Frappe app, its bounded HTTP adapter, disposable
browser and site qualification, evidence, traceability and assembly pins.
It requires a verified browser and automation driver in addition to the
pinned 007 environment. Hand off to `spec/specs/008-frappe-administration-screen`
only after the owner's decision.

No shared bench, QA, site rollout, live credentials, new clinical source,
patient records, contract changes, participant controls, new management
privileges or deployment. Publication, admission, merge and archive need
separate decisions.
