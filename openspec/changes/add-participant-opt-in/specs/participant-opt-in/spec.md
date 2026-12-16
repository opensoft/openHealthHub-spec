## Purpose

Give each synthetic participant independent control over its own opt-in
for a specific route draft, with visible consequences and verifiable
limits on what either side can authorize.

## ADDED Requirements

### Requirement: PI1 · Bind one client to one participant
Each client SHALL be bound at launch to a single run, tenant, route,
service and side. It SHALL offer only review, grant and revoke over a
restricted channel. The interactive process SHALL have no reusable peer
credential, signing facility, direct service connection or access to
another participant's channel. Frappe SHALL retain its seven operations.

#### Scenario: Separate participants and tenants
- **WHEN** source and destination clients run independently for each of two synthetic tenants
- **THEN** each sees its assigned context and can affect only its own opt-in
- **AND** a wrong, swapped, missing, expired or previous-run binding cannot disclose policy or change it

#### Scenario: Attempts to exceed the assigned role
- **WHEN** a caller supplies a different scope, target, peer, role, policy value, extra field, duplicate field or unsupported operation
- **THEN** the restricted channel rejects the request before dispatch
- **AND** neither client can draft, publish, pause directly, resume, retry, audit, submit, read clinical data or acknowledge delivery
- **AND** no Frappe role can grant or revoke for either side

### Requirement: PI2 · Review before one explicit decision
The client SHALL show trusted synthetic tenant and route aliases, the
participant's side, state, both grant indicators, exact revision and
full draft digest or an explicit absence of a draft. It SHALL explain
the effect of the proposed action and require one explicit confirmation
bound to this session, context, operation and complete review. Review
alone SHALL never change permission.

#### Scenario: No draft or no applicable change
- **WHEN** the route is disabled or the requested bit already has the desired value
- **THEN** the client offers no such mutation and sends none
- **AND** a disabled route shows no draft and neither grant

#### Scenario: Confirmation is cancelled or reused
- **WHEN** input is cancelled, interrupted, repeated, malformed or ends, the session changes, or a fresh review replaces the previous one
- **THEN** the old confirmation cannot authorize a change
- **AND** a confirmed action sends at most one mutation and excludes further actions while pending

### Requirement: PI3 · Require both current grants and independent approval
Rust SHALL remain authoritative for the exact revision, digest and
authenticated party. An accepted grant or revocation SHALL increment
the revision once, preserve the digest and the other party's decision,
and commit with its audit event. Both grants SHALL be necessary and
insufficient by themselves to activate a route.

#### Scenario: Each side grants in turn
- **WHEN** either party grants a draft and the other subsequently reviews and grants the new revision
- **THEN** the draft stays inactive through both decisions
- **AND** only a distinct authorized approver can publish the current revision and digest with both grants present

#### Scenario: Concurrent decisions on one revision
- **WHEN** both parties confirm grants against the same revision and digest
- **THEN** exactly one grant succeeds and the losing request has no policy effect
- **AND** the losing party must review and confirm again even if the digest is unchanged

#### Scenario: Draft replaced during review
- **WHEN** the editor redrafts before a pending confirmation reaches the service
- **THEN** the new draft has a different digest and neither grant
- **AND** stale decisions and publication of the previous draft fail without carrying permission forward

### Requirement: PI4 · Withdraw permission without implicit reactivation
Either participant SHALL be able to revoke its current grant. An accepted
revocation on an active route SHALL pause it atomically. The service SHALL
enforce the changed authority at the next authorization boundary and
preserve previously committed effects and their delivery identities.

#### Scenario: Revocation during active work
- **WHEN** either side revokes while work is pending or in flight
- **THEN** the route pauses and the revoker's grant clears in the same transition
- **AND** pending delivery, retry, historical withdrawal, late read and release cannot pass their next authorization check under the old authority
- **AND** no committed effect is undone or duplicated and ambiguous delivery stays subject to reconciliation

#### Scenario: Regrant after revocation
- **WHEN** either side revokes on a draft or paused route, or regrants after an active route was paused
- **THEN** a draft stays draft and a paused route stays paused
- **AND** resumption requires both current grants and a distinct approver's fresh approval
- **AND** link, patient consent, retirement, hold and delivery checks still apply

#### Scenario: Revocation competes with publication or resume
- **WHEN** a participant and an approver act on the same eligible revision
- **THEN** at most one transition commits and the losing action cannot overwrite the winner
- **AND** a refused revocation never claims a stop and the independent operator pause remains available under its existing authority

### Requirement: PI5 · Distinguish confirmed, refused and uncertain outcomes
The client SHALL report success only after a validated, correlated service
response proves the exact expected transition. It SHALL discard invalid or
obsolete reviews, never follow redirects, retry or replay automatically,
and require a fresh review and confirmation before a subsequent mutation.

#### Scenario: No trustworthy review
- **WHEN** a review is denied, late, incomplete, oversized, malformed or inconsistent with the policy contract
- **THEN** no actionable policy, untrusted text or previous decision remains on offer

#### Scenario: Mutation response lost or inconsistent
- **WHEN** a mutation may have reached Rust and a valid result cannot be established, including a timeout after commit
- **THEN** the client shows an unknown outcome, clears the pending authority and makes no claim that access stopped or started
- **AND** a new review reports current state without attributing it to the earlier attempt
- **AND** a late reply cannot change a later session or review

#### Scenario: Verified refusal or expiry
- **WHEN** Rust definitively denies a stale or unauthorized decision, or the session expires before dispatch
- **THEN** the client reports the refusal or expiry without exposing service details
- **AND** a failed or uncertain revocation directs the participant to the independent operator pause procedure if urgent

### Requirement: PI6 · Prove isolation, bounded use and disposal
Qualification SHALL exercise separate real client processes against the
existing Rust service over mutually authenticated loopback through the
restricted adapter. It SHALL independently verify outcomes, confinement,
redaction and cleanup within the inherited limits.

#### Scenario: Independent evidence for both sides
- **WHEN** both tenants exercise grants, revocations, denials and competing operations
- **THEN** independent policy, scoped audit and receiver observations agree with each expected transition, refusal and effect count
- **AND** the other tenant is unaffected and the participant path works with Frappe unavailable
- **AND** retained operational evidence contains only permitted redacted fields, with no raw transcripts, identifiers, digests, credentials or payloads

#### Scenario: Authority or journal exhausted
- **WHEN** trust expires, the run reaches its authority deadline of at most 240 seconds or the service loses capacity to record a decision within its 64-entry journal
- **THEN** no further participant mutation succeeds and no client action extends authority, bypasses retirement or restarts a run

#### Scenario: Normal and interrupted termination
- **WHEN** a client exits or qualification completes, fails or is abandoned
- **THEN** the client loses its channel and pending confirmation, and no prior session can be reused
- **AND** independent cleanup removes runtime material, keys and backups at teardown or within 24 hours of run creation, whichever is earlier
- **AND** redacted audit and test exports expire within 30 days of creation
