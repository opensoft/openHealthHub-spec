## ADDED Requirements

### Requirement: DD1 · Commit before acknowledging
The test source SHALL commit its event reference and identity alongside the
change and recover missed after-commit sends. The hub SHALL commit ingestion,
authorized destination records and outbox state together in PostgreSQL before
returning 202. A retry SHALL preserve the original event, message and delivery
identities and exact digest for that binding.

#### Scenario: Crash at commit
- **WHEN** the source or hub stops before commit or after commit before sending its response
- **THEN** no uncommitted change escapes and a restart sweep recovers each committed change once per destination
- **AND** an identical retry receives the original delivery ID without another outbox entry

#### Scenario: Conflicting identity
- **WHEN** concurrent submissions reuse an identity with different immutable content or binding
- **THEN** only one valid record can commit and the conflict returns 409 without replacing it
- **AND** affected work is held for reconciliation

### Requirement: DD2 · Order work and fence stale workers
Workers SHALL serialize delivery by relationship and encounter. Each attempt
SHALL use an expiring lease and a generation checked at commit. Retries SHALL
be bounded and reauthorized.

#### Scenario: Lease expires during a send
- **WHEN** a worker loses its lease or recovery generation and reports success late
- **THEN** it cannot advance state and the current worker reconciles with the receiver before another send

#### Scenario: Missing predecessor or exhausted budget
- **WHEN** a correction lacks verified ancestry or the configured attempt budget is exhausted
- **THEN** the affected work remains held and visible for scoped reconciliation
- **AND** unrelated encounters can progress without skipping the missing revision

### Requirement: DD3 · Preserve effects through ambiguous receipt delivery
The pilot receiver SHALL atomically persist its inbox identity, handling
effect and receipt. The hub SHALL verify the scoped receiver, action, delivery
and event digest before durably recording the receipt. Only accepted is
terminal success. A retry or reconcile disposition SHALL NOT release a hold.

#### Scenario: Receiver commits but the response is lost
- **WHEN** the worker cannot determine whether acceptance committed
- **THEN** it queries authenticated inbox evidence and recovers an existing receipt without repeating the effect
- **AND** only verified absence permits a fresh attempt using the same identity

#### Scenario: Uncertain or conflicting receipt
- **WHEN** evidence is missing due to an outage, conflicts or would regress a completed delivery
- **THEN** the system refuses the transition, preserves prior evidence and requires reconciliation

### Requirement: DD4 · Restore behind an independent fence
Restoration SHALL invalidate earlier leases and credentials and start paused
under a new external recovery generation. Reconcile source, hub, receiver,
consumed request IDs and independent high-water records before any resume.

#### Scenario: Restore a backup taken before a receiver commit and revocation
- **WHEN** a disposable ledger is restored behind the source and recipient
- **THEN** replay remains disabled, the committed effect is recovered once and revoked access remains denied
- **AND** an old worker, used read ID or restored grant cannot authorize any new effect

#### Scenario: Evidence cannot be reconciled
- **WHEN** either peer is unreachable, a sequence is incomplete or a digest disagrees
- **THEN** affected routes remain paused even if an approver requests resume
- **AND** only matching evidence, fresh authority and a separately approved resume can reopen them
