## Purpose

Permit a controlled version transition and a safe return to service without
discarding accepted deliveries or restoring obsolete permissions.

## ADDED Requirements

### Requirement: UP1 · Compatibility decision

The operator SHALL obtain a verified transition plan for actual source and target packages, database schemas, configuration, administration and participant interfaces, adapters and peer pins before changing the installation.

#### Scenario: Compatible candidate

- **WHEN** two distinct verified packages have a supported forward transition and populated prior state
- **THEN** the plan identifies each required migration, prerequisites, expected resulting versions, checkpoint and supported return path

#### Scenario: Unsupported transition

- **WHEN** a component is unverified, the version pair is unsupported or the available recovery path cannot preserve current evidence
- **THEN** preflight refuses before mutation, explains the incompatible category and leaves the existing installation unchanged

### Requirement: UP2 · Coordinated upgrade

The transition SHALL pause and account for in-flight work, verify a recovery checkpoint, apply a real migration once and confirm the entire installation before any approved handback.

#### Scenario: Populated upgrade

- **WHEN** two tenants contain settled, queued, uncertain, revoked and held work and an authorized upgrade starts
- **THEN** the target versions and migrated records are verified before service activation
- **AND** receipts, request histories, holds, revocations and retry budgets retain their original meaning

#### Scenario: Mixed versions

- **WHEN** one service, database, app, adapter or client remains incompatible or reports the wrong generation
- **THEN** the affected deployment cannot process work and a resume request is rejected

#### Scenario: Concurrent operators

- **WHEN** two coordinators attempt a transition on the same installation
- **THEN** only one generation can mutate state and the rejected attempt cannot change the controlling plan

### Requirement: UP3 · Interruption and replay

The system SHALL record independently verifiable progress at each durable upgrade stage and recover without repeating an applied migration or trusting an incomplete record.

#### Scenario: Loss at a boundary

- **WHEN** the coordinator stops before or after checkpoint, migration, activation, verification or handback
- **THEN** recovery verifies observed state against the last durable intent and completes each effect at most once
- **AND** traffic remains fenced until the required checks and independent approval succeed

#### Scenario: Contradictory record

- **WHEN** an interrupted migration leaves ambiguous progress or a second plan reuses the transition identity
- **THEN** the operation stops for reconciliation without overwriting evidence or starting another migration

### Requirement: UP4 · Evidence-preserving reversal

Rollback SHALL retain single-sender control and reconcile both peers under fresh authority. Direct downgrade SHALL require proven read compatibility. Incompatible state SHALL require a coordinated verified restore or remain paused.

#### Scenario: Compatible return

- **WHEN** the target fails health verification and the earlier binary can safely read the current state
- **THEN** the prior verified release is restored paused and every post-checkpoint effect remains accounted for
- **AND** a separately approved resume produces no duplicate effect or lost commitment

#### Scenario: Incompatible return

- **WHEN** the earlier binary cannot read the new state or a late practice receipt appears
- **THEN** a blind downgrade is refused and coordinated recovery reconciles the late effect under a new generation before handback

#### Scenario: No safe return

- **WHEN** a checkpoint has expired, a required peer is unavailable or a recovery proof disagrees
- **THEN** both senders stay fenced, no clinical state is rewritten and the operator receives a redacted escalation result
