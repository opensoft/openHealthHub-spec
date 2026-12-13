## ADDED Requirements

### Requirement: ADM1 · Separate drafting from approval
Frappe SHALL submit scoped, versioned requests to Rust with authenticated
actor identity. It SHALL have no direct ledger or clinical database access,
signing authority or clinical read grants. New routes SHALL start disabled.
Publishing or resuming SHALL require both participants' grants, an independent
tenant approver and an atomic check of the reviewed digest and prior revision.

#### Scenario: Draft and publish
- **WHEN** a tenant editor saves a draft
- **THEN** traffic stays disabled until a distinct authorized approver publishes that exact revision with both opt-ins
- **AND** a self-approval, stale edit, changed digest, missing grant or different tenant cannot change effective policy

### Requirement: ADM2 · Permit emergency pause without broad access
The Rust management API SHALL let a scoped operator pause immediately without
Frappe and request a bounded retry of an eligible delivery. Operators SHALL
NOT resume, change mappings, bypass a hold or grant access by retrying.
Auditors SHALL have read-only access to scoped redacted outcomes.

#### Scenario: Pause during an outage
- **WHEN** an operator pauses through Rust while Frappe is down
- **THEN** pending deliveries, historical sends and late reads are blocked at their next authorization boundary
- **AND** an operator retry or recovery of the UI cannot lift the pause

#### Scenario: Least privilege
- **WHEN** operators request cross-tenant retries or auditors attempt writes or clinical reads
- **THEN** the service denies the operation without disclosing payloads or changing policy
- **AND** an eligible same-tenant retry retains its original identity and requires current authority

### Requirement: ADM3 · Bound synthetic storage and evidence
The hub SHALL persist no facts. It SHALL protect temporary references, ledgers
and backup material with encryption and separate key custody. Runtime credentials,
test records and backups SHALL expire at teardown or 24 hours from run creation,
whichever is first. Redacted audit and evidence exports SHALL expire within 30
days of creation. No role SHALL extend these test limits.

#### Scenario: Review the audit trail
- **WHEN** an authorized action, rejected attempt, restore or policy transition occurs
- **THEN** audit records include only time, run and role aliases, revision, operation, outcome and counts
- **AND** policy changes commit atomically with their audit event
- **AND** logs, administration and exports contain no payloads, clinical identifiers, secrets or raw requests

#### Scenario: Normal teardown and abandoned run
- **WHEN** the harness exits normally or stops before cleanup
- **THEN** teardown or an independent expiry mechanism removes all temporary data and keys by the earlier deadline
- **AND** a retired run cannot be replayed from old evidence or backups
- **AND** a controlled clock test proves retained audit and export deletion by day 30
