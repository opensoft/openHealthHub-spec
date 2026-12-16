# Feature specification for exchange recovery

**Feature** `011-exchange-recovery` · **Created** 2026-12-16 · **Status** Specified
under the [owner decision](../../openspec/changes/recover-exchange-service/decision.md).
[Scope](../../openspec/changes/recover-exchange-service/proposal.md) and
[RC1–RC5](../../openspec/changes/recover-exchange-service/specs/exchange-recovery/spec.md)
govern every story.

## User scenarios and testing

### User Story 1 - Resume committed work (Priority P1)

As an exchange operator I need to recover after losing a process so eligible
work reaches its intended practice. Lost acknowledgements must not lose work.

**Independent test** · Compare durable records before and after stopping the
source, service, worker and database in a populated disposable exchange.

1. Given a pending source or hub change, when stopped before commit, then no
   change, dispatch or acknowledgement survives.
2. Given a committed change, when stopped before sending or replying, then
   restart recovers the original identities and at most one effect.
3. Given missing current authority, pause state, ledger or recovery proof, when
   restarting, then effects remain unavailable.

### User Story 2 - Resolve uncertain delivery (Priority P1)

As a reviewer I need a single effect and an accountable outcome even when
a receiver or worker stops. This lets unrelated work continue safely.

**Independent test** · Stop either side of receiver commit and compete with a
late completion. Compare the receiver's own records to the delivery ledger.

1. Given a stale lease or generation, when a worker returns, then its completion
   is refused and the successor establishes the outcome separately.
2. Given a lost reply, when a receipt is proven, then reuse it. When absence is
   proven, only an eligible retry may proceed. Otherwise hold.
3. Given stalled or exhausted work, when competing work arrives after restart,
   then preserve attempt history and progress only eligible encounters.

### User Story 3 - Reconcile a restored exchange (Priority P1)

As an independent approver I need the service to account for intervening actions
so an old copy cannot undo a pause, retirement, revocation or a consumed read.

**Independent test** · Restore from before each change and compare independent
current evidence with restored state. Try original, stale and distinct approvers.

1. Given a stale snapshot, when restored, then old workers, credentials and
   consumed requests remain invalid and committed effects are counted once.
2. Given an expired copy, missing peer, conflicting evidence or absent witness,
   when asked to resume, then remain paused with a redacted discrepancy.
3. Given complete reconciliation and fresh grants, when a distinct authorized
   approver approves the current revision, then resume eligible work only.

### User Story 4 - Reverse the delivery path safely (Priority P1)

As an operator I need to switch to the direct route and back without overlap
or extending the original operational limits.

**Independent test** · Observe both directions, lose the coordinator mid-transfer,
then exhaust time and decision budgets and abandon all copies.

1. Given a verified checkpoint and drained or held work, when separately
   approved, then only the successor sends beyond the checkpoint.
2. Given interruption or late old traffic, when either sender attempts entry,
   then unresolved work stays stopped and the old sender stays fenced.
3. Given expired time or exhausted decisions, when restarted or restored, then
   no extra mutation is admitted.
4. Given an abandoned backup and restored copy, when the supervisor disappears,
   then an independent observer verifies bounded removal of both and all keys.

### Edge cases

Conflicting receipts, missing predecessors, an unavailable witness, a late
acknowledgement at lease equality, partial activation, reversal during a pause,
expired backups and a grant withdrawn between scheduling and effect fail closed.

## Requirements

### Functional requirements

- **FR-001** Distinguish rolled-back work from committed source and hub work across independent process and database stops.
- **FR-002** Recover original bindings once, checking both current grants, pause, generation, retirement and recovery evidence before effects.
- **FR-003** Bound concurrency, serialize each relationship and encounter, reject stale owners and preserve a 30-second lease.
- **FR-004** Preserve three attempts and 2- then 4-second delays, hold gaps or exhaustion and permit unrelated authorized progress.
- **FR-005** Resolve each uncertain outcome independently before retry. Require committed proof of the exact receipt or confirmed absence.
- **FR-006** Start restore paused in a higher independent generation. Preserve consumed reads, high-water evidence, withdrawal, revocation and held items.
- **FR-007** Reconcile all ledgers and require fresh authority and a distinct current approver. Report discrepancies without sensitive data.
- **FR-008** Drain or hold admitted work, fence the sender and activate only one successor beyond an approved checkpoint in either direction.
- **FR-009** Preserve original deadlines, creation and decision counts through restart, restore and handback.
- **FR-010** Remove every scoped copy, key and process within original limits even on abandonment. Export sanitized results only.

### Key entities

A commitment binds one event to its original destination. A lease grants
temporary processing ownership. An independent witness records monotonic
progress. A checkpoint accounts for each effect or hold. A handoff transfers
exclusive sending authority after reconciliation.

## Success criteria

### Measurable outcomes

- **SC-001** All four stop targets recover every eligible commitment once with zero uncommitted dispatches.
- **SC-002** Zero stale completions or duplicate effects across both receiver stop boundaries, lease expiry and retry exhaustion.
- **SC-003** Every stale restore starts paused with zero restored access, reused requests or self-approved resumes.
- **SC-004** Both transitions complete with at most one active sender at every observation and zero effects during a gap.
- **SC-005** Zero extra decisions at 64 or 240 seconds. No scoped remnants after cleanup or the original 24-hour limit and no redacted exports beyond 30 days.

## Assumptions

Use only isolated synthetic installations and current pinned contracts. No
live transition or backup import. The [shared gates](../../openspec/changes/verify-installed-peer-exchange/gates.md)
and [010 installed path](../010-installed-peer-exchange/spec.md) remain mandatory.

## Clarifications

### Session 2026-12-16

- The [design](../../openspec/changes/recover-exchange-service/design.md) places independent progress outside the backup and requires a new generation for restore. An ordinary restart stays in the current generation.
- The [management bounds](../005-exchange-administration/contracts/management.md) apply across all restarts. Expiry and lease equality are closed boundaries.
- The [standing decisions](../../openspec/changes/verify-installed-peer-exchange/standing-directions.md) preserve every evidence gate. A missing response proves neither success nor absence. Reuse only the installed peers' own committed evidence.
