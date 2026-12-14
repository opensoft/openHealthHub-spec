# Feature specification · Exchange Administration

**Branch** `005-exchange-administration` · **Created** 2026-12-14 · **Status** Proposed for qualification

Source [ADM1–ADM3](../../openspec/changes/add-exchange-runtime/specs/exchange-administration/spec.md), [ratification](../../openspec/changes/add-exchange-runtime/owner-ratification.md) and [004 admission](../../openspec/changes/add-exchange-runtime/004-admission.md). The owner directed 005 after all three 004 merges. The only authorized users and records are disposable synthetic fixtures.

## User Scenarios & Testing

### User Story 1 - Approve the exact route (P1)

As a tenant editor I can prepare a route without enabling it. A separate approver can review the binding, both grants and current revision before publication.

**Independent test** Start disabled. Save a draft, collect participant choices and race two approvals. Exactly one may publish. Reject a self-approval, stale revision, altered digest, absent opt-in and another tenant's request without changing effective policy.

### User Story 2 - Stop and recover safely (P1)

As a scoped operator I can pause even if the administration app is unavailable. Only the independent approver may resume a valid route. I can request another attempt for eligible work without creating a second delivery.

**Independent test** Withhold an in-flight read, pause directly and release the reply. A stale read, queued send, historical withdrawal and unauthorized retry must fail. The second tenant stays usable. Restore the UI and prove the pause remains. Recheck both grants and retry the original eligible delivery once.

### User Story 3 - Inspect decisions without clinical access (P1)

As an auditor I can inspect my route's outcomes without seeing underlying records or changing them.

**Independent test** Compare allowed and rejected actions against the seven-field allowlist, including malformed input. Reject writes and clinical access. Simulate a failed audit append and verify rollback.

### User Story 4 - End a disposable run (P1)

As a test custodian I need an interrupted run to expire independently. No restored copy may extend access.

**Independent test** Observe protected backup, teardown, abandonment and controlled clock boundaries. Neither an expired credential nor a restored copy can grant access.

### Edge Cases

Changed grants between review and commit, concurrent pause and reply, expired operator, unknown or ambiguous work, unavailable verification, full audit capacity, prior-run requests, clock rollback and restored history all fail closed. Recovery of the client alone changes no state.

## Requirements

### Functional Requirements

- **FR-001** Bind a scoped administration request to a verified identity, tenant, route, version and role independent of caller claims. Never grant the client ledger, signing or clinical privileges.
- **FR-002** Begin disabled. Bind the draft to the exact trusted route, run and revision. A changed draft invalidates pending grants.
- **FR-003** Require both independent participant grants and a distinct current approver for publication and resume. Compare the prior revision and reviewed digest atomically.
- **FR-004** Allow immediate operator pause independently of the UI and fence pending, historical and late operations, including across resume. Deny on loss of authority.
- **FR-005** Allow one scoped retry request only for eligible original work within the existing budget. Preserve identity, ordering, holds, backoff and receipt checks.
- **FR-006** Expose only scoped redacted outcomes to auditors. No administrative grant permits a clinical read, remapping or participant impersonation.
- **FR-007** Record accepted, rejected and recovery decisions. Commit each policy mutation together with its audit event.
- **FR-008** Limit audit, logs and evidence to time, run alias, role alias, revision, operation, outcome and counts. Exclude request content, credentials, sensitive locations, identifiers and facts.
- **FR-009** Keep no facts. Encrypt temporary references, ledgers and backups with keys kept separately. Retire runtime, credentials, backup and keys at teardown or by 24 hours from creation, including abandoned runs.
- **FR-010** Never extend deadlines by restore or operator action. Expire audit and evidence within 30 days from creation and reject retired-run replay.

### Key Entities

A route belongs to one synthetic tenant. An editor owns a draft, participants control independent grants and an approver owns the approval decision. An operator acts on a route or one delivery. A run bounds every decision, audit event and recovery copy.

## Success Criteria

- **SC-001** Across two tenants no invalid publication succeeds and exactly one simultaneous approval of the same revision wins.
- **SC-002** Zero post-pause releases or cross-tenant effects occur. The eligible delivery retains one identity and no duplicate effect.
- **SC-003** Every sampled accepted, denied and restored outcome uses only the seven allowed fields. Zero unauthorized writes or clinical responses succeed.
- **SC-004** All teardown and expiry probes pass immediately before and at the boundaries, including abandoned execution and old-run replay.
- **SC-005** All 165 inherited cases and new acceptance cases pass. Traceability, isolated qualification, private pins and hosted checks have separate evidence.

## Assumptions

Only fixed, pinned relationships qualify. No new clinical profile, QA change, deployment, live Frappe site, real credential or site approval. Preserve existing direct delivery, mappings, recovery rules and clinical control. Separate owner admission is required.
