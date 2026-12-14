# Feature specification · Exchange API

**Branch** `004-exchange-api` · **Date** 2026-12-14 · **Status** Isolated implementation authorized, admission pending

The owner directed 004 after the three 003 merges. Apply [API1–3](../../openspec/changes/add-exchange-runtime/specs/exchange-api/spec.md) and [P2-1 through P2-4](../../openspec/changes/add-exchange-runtime/owner-ratification.md) to the [v1 profile](../../contracts/v1/README.md). Keep direct delivery available.

## Clarifications

### Session 2026-12-14

- The [design](../../openspec/changes/add-exchange-runtime/design.md) resolves receipt timing. The handling receipt precedes the independent facts request. A hold never authorizes a read.
- Compare decision sequences across paths and exact versions within each path. Generated IDs differ between pairs.
- The owner requested publication of three 004 PRs after local checks. Keep QA unchanged and leave the PRs unmerged. No additional scope decision was needed.

## User Scenarios & Testing

### User Story 1 - Exchange a reference (Priority P1)

A publisher needs proof that a specific notification reached durable storage. A recipient acknowledges the handling decision separately. This is the prerequisite for every read.

**Independent test** Send a verified final over authenticated loopback, retry it and acknowledge twice.

1. Given a current grant, when the same event arrives twice, then both responses identify one durable delivery. Changed content under the same identity conflicts.
2. Given that delivery, when the recipient acknowledges the correct action twice, then status shows one acknowledgment. A foreign participant sees the same answer as for a missing ID.
3. Given two directions, when each participant discovers capabilities, then only its allowed operations and mappings appear.

### User Story 2 - Read current evidence (Priority P1)

The practice needs a fresh signed answer to review a confirmed visit. A notice by itself has no clinical value.

**Independent test** Request facts before and after acknowledgment. Replay the successful request and change source authority during a second read.

1. Given a confirmed final and a fresh bound request, when both sides still allow it, then the practice can verify the exact signed result once.
2. Given stale versions, an unconfirmed source, lost authority or a changed review, when reading, then no usable answer escapes.

### User Story 3 - Hold affected work (Priority P2)

The reviewer must see when previously read evidence changes, including when work was already submitted.

**Independent test** Correct a reviewed version and withdraw its replacement.

1. Given a reviewed final, when an exact replacement arrives, then hold the old review. Only a new read can support the new revision.
2. Given withdrawal, when the recipient reconciles, then hold that revision without another read. Submitted work requires correction or void review and remains unmodified.

### User Story 4 - Qualify an independent pilot (Priority P2)

An operator needs to compare like decisions without changing the control or contacting a site.

**Independent test** Run the pinned peer pair directly and a different pair through the running hub. Stop the service and repeat an operation to prove there is no substitute.

1. Given independent trust and ledgers, when both paths finish, then their decisions agree with the expected sequence and each has exact internal ancestry.
2. Given a shared credential, ledger alias, external endpoint, unavailable service or changed pin, then stop without qualification.

### Edge Cases

Reject unknown fields, duplicate nested keys, mixed pins, altered signatures, ambiguous framing, oversized input, missing ancestry, forged receipts, wrong nonce, stale reviews and reads after correction or withdrawal. Authorization failure never returns cached data.

## Requirements

### Functional Requirements

- **FR-001** Enforce mutually authenticated loopback HTTPS, current operation grants, strict formats, closed input and independent pinned contracts on all five operations.
- **FR-002** Verify native origin before mapping. Commit only opaque references before 202, preserving identity across retries and refusing conflicts.
- **FR-003** Scope status and capabilities to verified participants. Hide unauthorized existence and unqualified billing.
- **FR-004** Persist recipient, digest, action and disposition before 204. Permit retry only for a pending correction and reconcile only for an unresolved withdrawal.
- **FR-005** Consume each request ID once against one authenticated reader, purpose, acknowledged delivery, route, link, encounter and event digest.
- **FR-006** Verify signed finality, confirmation, nonce, exact current versions and review revision. Recheck permission before release. Never cache facts.
- **FR-007** Require a strictly advancing one-to-one correction by kind and reference, a prior hold and a fresh read.
- **FR-008** Withdraw the complete target set. Hold affected reviews, flag submitted work for review and prohibit automatic financial actions.
- **FR-009** Compare direct and running paths with independent native peers, disposable trust and ledgers. Stop on any isolation or [pin](../../contracts/upstreams.lock.json) failure.
- **FR-010** Enforce teardown and expiry. Preserve only aggregate evidence, the original checks and separate admission.

### Key Entities

A route binds both participants to a purpose and verified link. A delivery identifies one immutable reference event. A receipt records handling. A one-use request ties evidence to an eligible review. The source owns versions and the practice owns the review.

## Success Criteria

- **SC-001** All five operations exercise both allowed and denied calls with zero unauthorized results.
- **SC-002** Repeated sends and acknowledgments produce one delivery and one receipt effect per change. Invalid receipts never acknowledge.
- **SC-003** Each path accepts two independent current reads. Zero replayed, stale, unconfirmed or withdrawn results are usable.
- **SC-004** Both paths show the same review transitions, three successful receipts each, zero pending deliveries, zero automatic charges, submissions or submitted-work mutations.
- **SC-005** Isolation failures stop qualification. All 135 inherited runtime checks including the original 57 pass independently, with no changes to peers or QA.

## Assumptions

Only generated synthetic identities and isolated ledgers are in scope. No site, deployment, management interface or throughput guarantee. Hosted checks and the owner's admission decision are separate.
