# Feature Specification: Durable Delivery

**Feature Branch** `003-durable-delivery` · **Created** 2026-12-14 · **Status** [Admitted under T017](../../openspec/changes/add-exchange-runtime/003-admission.md) · Merge on hold

**Input** Start Phase 2 feature 003 from the verified mains. Prove the entry gates before tests and record failures before implementation. Keep QA unchanged and leave the work unmerged.

[Approved scope](../../openspec/changes/add-exchange-runtime/owner-ratification.md) · [DD1–DD4](../../openspec/changes/add-exchange-runtime/specs/durable-delivery/spec.md) · [002 admission](../../openspec/changes/add-exchange-runtime/002-admission.md)

## User Scenarios & Testing

### User Story 1 - Recover a committed change (Priority: P1)

A source needs to know that an accepted change will reach exactly the authorized recipients even if a participant stops before replying.

**Why this priority** Losing or substituting an acknowledged change makes every later decision unreliable.

**Independent test** Stop on both sides of the source and hub commitments. Restart and resend, including simultaneous submissions.

1. Given a change interrupted before commitment, when recovery runs, then no uncommitted reference escapes. After commitment the same sweep recovers one original delivery per approved destination.
2. Given concurrent copies, when the content and route agree, then all copies retain the original identities. A different binding or content produces a conflict, preserves the original and holds affected work.

### User Story 2 - Respect encounter order (Priority: P1)

A dispatcher needs a missing revision or a slow worker to hold only the affected work.

**Why this priority** Applying corrections in the wrong order can conceal a withdrawal.

**Independent test** Advance a controlled clock during delivery, with a second encounter ready.

1. Given an expired assignment, when the first worker reports late, then it cannot advance work. Its replacement must check the recipient first.
2. Given a missing or changed predecessor, a pause or an exhausted budget, when a worker asks for work, then the affected delivery cannot bypass the hold and an independent encounter can proceed.

### User Story 3 - Resolve an uncertain outcome (Priority: P1)

A recipient needs one handling decision even when its answer disappears.

**Why this priority** A second handling decision could duplicate review work.

**Independent test** Lose a reply after the recipient commits, then reconcile twice.

1. Given a committed effect, when the reply is lost, then authenticated evidence recovers the original receipt without repeating that effect.
2. Given ambiguity, when evidence is unavailable, contradictory or for another action, then the work stays held. Only verified absence allows another attempt. A late answer cannot undo acceptance.

### User Story 4 - Resume safely after restoration (Priority: P1)

An independent approver needs proof that restoring older records cannot undo a revocation or replay an effect.

**Why this priority** A backup predates decisions made after it was taken.

**Independent test** Restore an earlier copy after recipient acceptance, revocation and use of a read identifier.

1. Given that older copy, when recovery starts, then routes are paused, old workers and credentials lose authority, and used identifiers stay spent.
2. Given complete matching source and recipient histories, when reconciliation finishes, then missing accepted work is recovered once. Only current grants and separate approval may reopen it.
3. Given incomplete, unavailable or conflicting evidence, when approval is requested, then the route remains paused.

### Edge Cases

A second destination requires its own authorization. A correction cannot skip a version. An unrelated tenant may use the same source-local identifier. An outage is never proof of absence. Teardown invalidates backups as well as workers.

## Requirements

### Functional Requirements

- **FR-001** Commit a change and its source identity together. Recover missed sends only after commitment. (DD1)
- **FR-002** Acknowledge only after all approved destination records and pending work commit together. Preserve the event, message, delivery and digest on identical retries. (DD1)
- **FR-003** Reject conflicting identities, including races and binding changes. Preserve the first immutable record and hold affected work. (DD1)
- **FR-004** Enforce ordered, verified predecessors within a relationship and encounter while allowing independent work. (DD2)
- **FR-005** Bound attempts and waiting time, check current authority for every operation, and exclude stale workers at commitment. (DD2)
- **FR-006** Commit the recipient's identity, effect and receipt together. Recover ambiguity from authenticated evidence before any resend. (DD3)
- **FR-007** Verify recipient, action, delivery, digest and scope before recording an outcome. Only acceptance completes delivery. Preserve holds and prior evidence. (DD3)
- **FR-008** Restore paused with independently advanced authority. Compare both peers, the hub, independent history, revocations and consumed requests. (DD4)
- **FR-009** Require complete agreement, fresh authority and a distinct authorized approver for resumption. Deny stale replay and fail closed during outages. (DD4)
- **FR-010** Use only isolated synthetic references and disposable trust. Encrypt temporary records, separate keys from backups, enforce expiry independently, and preserve direct delivery and existing contracts. (P2-4)

### Key Entities

A source change identifies an encounter revision. A delivery binds that change to one route and recipient. An assignment grants time-limited work. A receipt records the handling decision. Independent history establishes what restoration must recover.

## Success Criteria

- **SC-001** Across every before/after commitment fault, zero uncommitted changes escape and each authorized destination has exactly one original delivery.
- **SC-002** No stale attempt advances work, no encounter skips a missing revision and unrelated work progresses. An individual delivery receives at most three attempts.
- **SC-003** Losing the reply and repeating recovery yields one effect and one accepted receipt. Every conflicting or unavailable result prevents blind resend.
- **SC-004** All stale restore, missing evidence, revoked authority and self-approval cases remain blocked. A matching restore recovers each effect exactly once.
- **SC-005** All 93 inherited cases remain passing. No live connection, stored fact or shared change occurs. Disposable records and keys expire by teardown or 24 hours, whichever comes first. Redacted exports expire by day 30.

## Assumptions and dependencies

Use the admitted [route authority](../002-route-authorization/spec.md) and [pinned profile](../../contracts/v1/README.md) with synthetic participants only. The attempt budget is an isolated exercise limit. Peer-facing endpoints, live operations and administration remain separate. No billing, site, QA or direct-path change is authorized.
