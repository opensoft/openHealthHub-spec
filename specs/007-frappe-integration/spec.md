# Feature specification · Frappe integration

**Branch** `007-frappe-integration` · **Date** 2026-12-15 · **Status** [Synthetic qualification admitted](../../openspec/changes/verify-frappe-sessions/decision.md#t017-admission)

Source [FS1–FS6](../../openspec/changes/verify-frappe-sessions/specs/frappe-session-integration/spec.md)
and [owner decision](../../openspec/changes/verify-frappe-sessions/decision.md).

## User Scenarios & Testing

### User Story 1 - Work under my own session (P1)

As a tenant editor I can use a real login to see only my own route and lose access as soon as my authority ends.

**Independent test** Given two tenants, log in independently and review disabled routes. Alternate and overlap sessions and repeat after errors. Missing, invalid and expired sessions, cross-session tokens, disabled accounts and attempted overrides produce no dispatch. A valid unrelated login continues working.

### User Story 2 - Publish only the reviewed route (P1)

As an approver I can publish an editor's exact draft only with both current participant grants.

**Independent test** Given a new draft, deny self-approval, altered digest, stale revision and absent or lost consent. Race valid approvals. Observe exactly one change independently. No session can grant consent or read clinical information.

### User Story 3 - Stop and reconcile work (P1)

As an operator I can pause immediately, including during an administration outage, and retry only eligible work.

**Independent test** Pause in the app and directly during an outage. Verify the pause survives restart. Only an independent authorized approval resumes. Observe one effect for eligible original work. Uncertain results never trigger automatic repetition.

### User Story 4 - Inspect and retire the run (P1)

As an auditor I see only permitted decisions. As a custodian I can verify destruction after interruption.

**Independent test** Audit a permitted and a denied action, attempt a write and inspect generated errors and stored outputs. End the run normally and by interruption. Verify cleanup, export expiry and refusal of retired sessions.

### Edge Cases

An absent or conflicting channel, reused worker, duplicate business field, unknown service result, late reply, stale approval, changed grant, held delivery or missing containment evidence must never confer authority. An unrelated tenant must remain usable.

## Requirements

### Functional Requirements

- **FR-001** Require a verified disposable installation and independently observed route state for a successful real login and review.
- **FR-002** Require a protected submission from a current enabled mapped account. Refuse guests, alternate credentials, invalid tokens and ended sessions before dispatch.
- **FR-003** Resolve the current user, scope and role for each request. Reject duplicate, extra or ambiguous input, missing bindings and cross-tenant reuse even after errors.
- **FR-004** Permit an editor to draft from disabled. Only a distinct approver can publish or resume the current reviewed revision and digest with both independent grants.
- **FR-005** Exclude participant decisions, signing, remapping, clinical and ledger access from every administration role.
- **FR-006** Let operators pause with or without the app. Fence pending, historical and late work across restart until independently resumed.
- **FR-007** Retry only eligible original work within its budget. Deny foreign, held, uncertain, completed or exhausted work without disclosure. Reconcile missing replies before further action.
- **FR-008** Expose only non-cacheable approved results and scoped seven-field read-only audit. Prevent raw request, session, credential and clinical disclosure in responses, diagnostics and retained records.
- **FR-009** Prove independent confinement, isolated volatile storage, fresh trust and retirement on normal and interrupted runs. Require real installation evidence.
- **FR-010** Destroy temporary state by teardown or 24 hours from creation, whichever comes first. Expire retained redacted audit and test exports by day 30 and deny replay.

### Key Entities

An enabled account has one current assignment to a synthetic tenant, route and management role. A login belongs to a run. A decision applies to one reviewed revision. A retry refers to one existing delivery. A scoped audit describes outcomes only.

## Success Criteria

- **SC-001** Across two tenants all seven permitted actions are witnessed and zero invalid sessions or ambiguous requests reach the exchange.
- **SC-002** Exactly one concurrent approval wins. Zero unauthorized policy changes, participant grants or clinical reads occur.
- **SC-003** Zero releases cross a pause. One eligible retry produces exactly one receiver effect and none occur for held or unauthorized work.
- **SC-004** Zero forbidden values appear in audited outputs, including on errors. An auditor changes no state.
- **SC-005** Normal and abandoned runs meet both deadlines, leave no reusable credentials and accept zero retired sessions.

## Assumptions

One disposable installation, two tenant bindings and generated identities suffice. The scope covers browser session behavior through HTTP. No graphical interface, site deployment, new clinical route or real identity provider is included.
