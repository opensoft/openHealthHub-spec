## Purpose

Let an operator restart, restore or reverse a synthetic exchange without
losing committed work, repeating an effect or reviving obsolete authority.

## ADDED Requirements

### Requirement: RC1 · Durable restart

The service SHALL survive independent source, worker, Rust and database process restarts within the same disposable lifetime. It SHALL reconstruct committed work from durable records and verify current authority before any further effect.

#### Scenario: Stop before commit

- **WHEN** the source or hub stops immediately before committing
- **THEN** no rolled-back change escapes and no uncommitted work is acknowledged

#### Scenario: Stop after commit

- **WHEN** the source stops after commit before sending, or the hub stops after persistence before responding
- **THEN** restart recovers each eligible commitment once for its original destination and retains all original identities

#### Scenario: Unverified restart

- **WHEN** the database or current pause, authority or recovery record cannot be verified
- **THEN** the affected service remains unavailable for effects without using a cached grant

### Requirement: RC2 · Bounded workers and uncertain outcomes

Workers SHALL serialize each relationship and encounter, enforce the existing lease, generation and retry limits across restarts and reconcile uncertain attempts before retrying.

#### Scenario: Stale worker

- **WHEN** a worker returns after its 30-second lease expires or a newer generation takes over
- **THEN** the old completion cannot advance state and a successor must independently establish the receiver outcome

#### Scenario: Ambiguous acceptance

- **WHEN** the practice process stops on either side of its transaction commit
- **THEN** a confirmed acceptance recovers the same receipt with one effect and a confirmed absence alone enables an eligible retry
- **AND** an unreachable or inconsistent receiver keeps work held

#### Scenario: Backlog and ordering

- **WHEN** attempts exhaust the three-attempt budget or a predecessor is missing while other work arrives
- **THEN** no restart resets the 2- and 4-second backoffs or attempt count
- **AND** the affected item remains held and an unrelated authorized encounter can progress within the bounded pool

### Requirement: RC3 · Independent restore barrier

Restoration SHALL begin paused under a new external generation. It SHALL reconcile the source, hub, practice, consumed read identities and independent high-water evidence before a separate approval can resume work.

#### Scenario: Stale backup

- **WHEN** a backup predates a receiver commit, consumed request, pause or revocation
- **THEN** the committed effect is accounted for once, the old request cannot be reused and revoked authority stays invalid
- **AND** no previous lease or credential can authorize a new effect

#### Scenario: Inconsistent evidence

- **WHEN** a peer is unavailable, a checkpoint differs, a backup expires or the independent witness is absent
- **THEN** the affected route remains paused even on a resume request and the discrepancy is visible without sensitive data

#### Scenario: Complete reconciliation

- **WHEN** all committed and held work has been accounted for and both sides have current authority
- **THEN** only a distinct authorized approver acting on the current revision can resume and held items remain ineligible

### Requirement: RC4 · One sender at handback

An operator SHALL be able to reverse the isolated hub path to the approved direct path and back without two active senders. Cutover SHALL require a verified common checkpoint, explicit handoff and separately authorized activation.

#### Scenario: Clean transition

- **WHEN** work has drained or been explicitly held and the prior sender is fenced
- **THEN** the new sender begins only beyond the reconciled checkpoint and each eligible event has one effect across both paths

#### Scenario: Interrupted transition

- **WHEN** the coordinator disappears between fencing and activation or a late old sender attempts delivery
- **THEN** no overlapping sender is admitted and unresolved work remains stopped until the handoff is reconciled

### Requirement: RC5 · Nonrenewable limits

Restarts and restores SHALL retain original creation times, consumed decisions, retirement, expiry and disposal obligations. The exercise SHALL preserve only approved redacted evidence.

#### Scenario: Budget boundary

- **WHEN** a service restarts at its 64-decision or 240-second limit
- **THEN** no additional mutation is authorized by the restart or by restoring an earlier counter

#### Scenario: Orphaned recovery

- **WHEN** the recovery supervisor disappears with a backup and restored copy present
- **THEN** the independent watchdog removes both copies and verifies no keys, runtimes or scoped storage remain beyond the original limits
