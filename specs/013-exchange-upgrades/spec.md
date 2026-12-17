# Feature specification for exchange upgrades

**Feature** `013-exchange-upgrades` · **Created** 2026-12-16 · **Status** Specified
under [ratification](../../openspec/changes/rehearse-exchange-upgrades/decision.md).
The [proposal](../../openspec/changes/rehearse-exchange-upgrades/proposal.md)
and [UP1–UP4](../../openspec/changes/rehearse-exchange-upgrades/specs/exchange-upgrades/spec.md)
govern the following independent acceptance cases.

## User scenarios and testing

### User Story 1 - Decide whether to proceed (Priority P1)

A change operator needs to know whether the current installation can safely
move to the proposed release and how to return if verification fails.

**Independent test** · Compare the reviewed plan with actual installed
evidence, then invalidate each prerequisite and compare the untouched target.

1. Given two verified releases and populated work, when the operator requests a plan, then it binds the versions, migration, recovery checkpoint, prerequisites and safe return path.
2. Given any unsupported or unverified input or unsafe return path, when planning runs, then it identifies the affected category and leaves the installation unchanged.

### User Story 2 - Upgrade without losing commitments (Priority P1)

A service operator needs to change versions with both senders stopped and
verify that each tenant keeps all existing decisions.

**Independent test** · Compare both tenants before and after a real upgrade,
substitute each component and contend for control from another process.

1. Given two tenants with settled, pending, uncertain, revoked and held work, when an approved upgrade finishes, then the new versions are verified and receipts, requests, holds, revocations and remaining retries agree with independent evidence.
2. Given an incompatible component or stale generation, when service or resume is requested, then no work passes.
3. Given two operators competing for one installation, when both try to advance, then only one generation proceeds and its plan stays unchanged.

### User Story 3 - Recover interrupted work (Priority P1)

An on-call operator needs to establish what actually happened after losing
contact with the coordinator.

**Independent test** · Stop before and after every durable action, reopen
the installation independently and compare recorded and actual progress.

1. Given a stop at a durable boundary, when recovery runs, then each effect occurs at most once and traffic stays blocked until verification and a separate approval.
2. Given disagreement or reuse of an identity for another plan, when recovery runs, then progress stops without replacing evidence or repeating migration.

### User Story 4 - Return safely after a failure (Priority P1)

A recovery operator needs to select a compatible earlier release or restore
coordinated state without losing a newly received commitment.

**Independent test** · Compare the original and recovered work against
both peers, including a delayed receipt and rejected return paths.

1. Given failed health and proven read compatibility, when the earlier release returns, then it starts paused with current commitments and separate resume produces no duplicate effects.
2. Given incompatible state or a late receipt, when reversal is requested, then direct return fails and coordinated recovery accounts for the late effect in a new generation before handback.
3. Given expired, missing or disagreeing proof, when return is requested, then both senders stay blocked and an operator sees only a safe reason without any clinical rewrite.

## Requirements

### Functional requirements

- **FR-001** Verify both releases, the installed versions, storage, settings, administration, participants, adapters, peers and recoverability before mutation.
- **FR-002** Bind a transition identity to immutable inputs, expected versions, migration, checkpoint, return rules and original expiry. Refuse unsupported pairs without mutation.
- **FR-003** Require one authorized coordinator per installation. Pause both paths, drain outstanding work and independently verify a checkpoint before changing versions.
- **FR-004** Apply a distinct, additive migration once and retain all five work states for each tenant, including request histories and retry budgets.
- **FR-005** Verify all components and their generation before service. Require fresh independent approval for resume and prevent duplicate senders.
- **FR-006** Record intent and verified outcomes independently and compare them with actual state after interruption at each durable stage.
- **FR-007** Hold ambiguous progress, conflicting plans or stale evidence for reconciliation. Reject reuse, replay and repeated effects.
- **FR-008** Permit compatible reversal only with verified earlier artifacts, readable state and accounted effects. Start paused.
- **FR-009** Require a coordinated restore with fresh generation and reconciliation against both peers for incompatible state or late effects.
- **FR-010** Refuse unsafe recovery, retain original safety limits, redact escalations and remove all synthetic resources without changing clinical or billing state.

### Key entities

The release pair identifies what changes. A plan describes one installation
and generation. The transition record names each intended and confirmed
effect. A checkpoint and independent witness establish the last accounted
work. Peer evidence confirms later effects. Resume authority is independent.

## Success criteria

- **SC-001** One supported pair has a complete plan. Every refused combination leaves the same installation contents and zero new effects.
- **SC-002** Each of two tenants retains every tracked item in all five states after upgrade. Exactly one competing operator can advance. No incompatible component serves.
- **SC-003** Interruptions on both sides of every durable action yield at most one completed effect per action. Contradictions preserve the existing record and block all senders.
- **SC-004** Both return paths start paused. One late receipt is reconciled exactly once. Independent approval permits at most one sender and no duplicate work.
- **SC-005** Every unsafe case leaves zero senders, clinical rewrites, billing effects and sensitive disclosures. Independent inventory finds zero leftover installations or backups.

## Assumptions and limits

Use the admitted private release and isolated synthetic installations.
Keep the existing clinical contracts, authority limits and retention terms.
No unattended rollback, peer modification, QA change or live traffic.

## Clarifications

### Session 2026-12-16

The [ratified design](../../openspec/changes/rehearse-exchange-upgrades/design.md)
resolves the return decision. A late receipt requires coordinated recovery even
when versions can read one another. A missing or contradictory observation
blocks both paths. All transitions finish paused. Only a fresh, independent
decision may release a sender. No further owner choice was needed.
