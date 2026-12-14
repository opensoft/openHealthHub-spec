# Feature Specification · Route authorization

**Feature branch** `002-route-authorization` · **Created** 2026-12-13 · **Status** In development

**Input** [Owner decision](../../openspec/changes/add-exchange-runtime/owner-ratification.md)
and [RA1–RA3](../../openspec/changes/add-exchange-runtime/specs/route-authorization/spec.md).
The scope is a synthetic authorization boundary. Delivery, HTTP operations,
database recovery and the administration interface have separate handoffs.

## User Scenarios & Testing

### User Story 1 - Restrict each participant to its relationship (Priority P1)

A practice may share a source and event reference with another practice. It
must see only operations authorized for its own relationship.

**Independent test** Create two disposable relationships. Attempt each operation
with the assigned service and with a service from another relationship.

1. Given an approved active pilot and valid grants, when the designated service requests an allowed operation, then that operation alone is eligible.
2. Given another tenant or mismatched binding, when it asks about the same reference, then it receives the same denial as an unknown route.

### User Story 2 - Stop work on loss of authority (Priority P1)

An operator needs a pause or revocation to block work already in progress
even if the management application is unavailable.

**Independent test** Start a read and change policy before the release check.
Prove the release callback never runs under stale authority.

1. Given a started read, when authority changes or cannot be checked, then a late release is refused.
2. Given an unavailable management UI, when current grants and pause state remain verifiable, then eligible work continues.

### User Story 3 - Permit only exact historical withdrawals (Priority P2)

A practice must be able to learn of a specific retraction after ordinary
link access ends without regaining access to facts.

**Independent test** Revoke ordinary access and grant historical withdrawal
for one published set. Change one version and attempt again.

1. Given the scoped historical grant, when a verified withdrawal names exactly the recorded versions, then it can be handled.
2. Given changed versions, a read, another event or a paused route, then the grant cannot authorize the operation.

### Edge Cases

Reject a missing opt-in, self-approval, caller-supplied policy, wrong recipient,
unverified identity, stale generation, unknown route, an expired test run or
a repeated target. Changing policy away and back must invalidate prior work.

## Requirements

### Functional Requirements

- **FR-001** Authenticate each service against disposable trust and bind issuer, subject, audience, key generation, validity and role independently of request data.
- **FR-002** Match tenant, route, source, destination, link, direction, billing purpose, profile, facts, link and mapping pins. Deny unknown bindings and caller-supplied authority uniformly.
- **FR-003** Limit events, dispatches, retries, receipts, status, capabilities and reads to their designated service and relationship. Require both opt-ins and independent approval for pilot use.
- **FR-004** Check current authority and pause state on entry and again at the final action. Reject expired grants, revoked links, rotated keys, changed revisions or recovery generations and unavailable checks immediately.
- **FR-005** Permit a scoped operator to pause without management UI availability. A pause or disabled route blocks every operation. An operator cannot resume through retry.
- **FR-006** Limit historical access to independently authorized pointer withdrawals of an exact, previously published target set on the same relationship and event. Deny reads, corrections, new finals and unknown or duplicate targets.
- **FR-007** Use generated test trust and loopback only. Store no facts or credentials on disk. Dispose of synthetic state at teardown or within 24 hours and retain no runtime exports.

### Key Entities

A participant is an authenticated service. A relationship binds a route to two
parties, a purpose and a verified link. An authorization attempt covers one
operation. A publication records the original event and exact target versions.

## Success Criteria

- **SC-001** All seven operations accept their eligible controls, and no cross-relationship or altered-binding attempt succeeds.
- **SC-002** Zero stale final actions occur across expiry, outage, pause, revocation, revision, recovery and key changes.
- **SC-003** Only exact authorized historical withdrawal traffic succeeds after ordinary revocation. No facts can be read.
- **SC-004** No external connections or persistent test records. Teardown and expiry deny reuse. All 57 baseline checks remain green.

## Clarifications

### Session 2026-12-13

Derived from RA1–RA3 and the approved design. No additional owner choice was needed.

- A registered peer can act only in its registered direction. Operator pause and retry confer no clinical reads or ability to publish a route.
- Unavailable or stale authority includes an unavailable pause store. Revalidate even on the same authenticated connection.
- Historical authority permits only handling the verified withdrawal. No unrelated status lookup, discovery or ordinary access survives.
- Only synthetic reference metadata is needed. A future live trust store or ledger would require its own evidence.

## Assumptions

The synthetic test authority provisions separate role identities. Each test
owns its clock, isolated trust and in-memory publications. The signed native
peer implementation and HTTP transport adapter remain feature 004 work.
