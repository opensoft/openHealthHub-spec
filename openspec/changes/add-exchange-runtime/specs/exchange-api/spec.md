## ADDED Requirements

### Requirement: API1 · Enforce the pinned v1 operations
Rust SHALL expose the five operations in the [v1 profile](../../../../../contracts/v1/README.md)
over authenticated HTTPS. It SHALL enforce closed schemas, formats, mapping
digest and independent clinical-facts 2.0 and patient-link 1.0 pins. The server
SHALL reject duplicate keys and legacy clinical admission without fallback.

#### Scenario: Valid and invalid notifications
- **WHEN** an authenticated connector posts a verified pointer event to `POST /v1/events`
- **THEN** it receives 202 and its delivery ID only after durable admission
- **AND** extra content, a native signature failure, mixed pins or a downgrade yields no delivery

#### Scenario: Scoped status and discovery
- **WHEN** a verified participant reads `GET /v1/deliveries/{id}` or `GET /v1/capabilities`
- **THEN** it sees only its ID and profile-defined delivery state or its allowed profiles, directions, operations and mappings respectively
- **AND** unknown and unauthorized deliveries are indistinguishable and unqualified billing support is never advertised

#### Scenario: Receipt action and disposition
- **WHEN** the destination uses `POST /v1/receipts` with a receipt bound to the authenticated delivery
- **THEN** persistence precedes 204 and an identical repeat causes no additional effect
- **AND** retry applies only to pending corrections and reconcile only to unresolved withdrawals
- **AND** a wrong digest, recipient or change-specific action cannot acknowledge delivery

### Requirement: API2 · Fetch facts only under fresh source authority
`POST /v1/facts/read` SHALL bind one-use request ID, authenticated reader,
purpose, acknowledged delivery, route, event digest, link and encounter.
The source SHALL verify signed finality and exact current versions. The hub
SHALL preserve the native response contract without caching facts. The receiver
SHALL verify its expected review revision before accepting a result.

#### Scenario: Receipt before read
- **WHEN** the practice accepts the handling action for a confirmed final
- **THEN** only a fresh authorized request can read the permitted billing fields once
- **AND** an unsigned, unconfirmed, withdrawn, replayed, stale or mismatched request yields no usable facts

#### Scenario: Correction and withdrawal
- **WHEN** a correction advances every exact predecessor by kind and reference
- **THEN** the practice holds the affected review and requires a new read for the replacement
- **AND** an exact withdrawal holds affected work without another read and rejects stale reads
- **AND** previously submitted work enters correction or void review without automatic mutation

### Requirement: API3 · Demonstrate isolated parity
Qualification SHALL exercise a running Rust process, PostgreSQL, a synthetic
openChart source and independent openPractice receiver alongside a separate
direct control. Use pinned peer implementations, distinct temporary trust and
ledgers, loopback only and no site configuration or payer operations.

#### Scenario: Compare both paths
- **WHEN** each path processes a signed final, its correction and withdrawal
- **THEN** each yields three successful receipts and zero pending deliveries after reconciliation, with matching review decisions and exact lineage within each path
- **AND** there are no duplicate effects, automatic charges, submissions or peer checkout changes
- **AND** the 57 existing offline checks also pass independently

#### Scenario: Isolation or pin failure
- **WHEN** any endpoint is external, credentials are shared, a component pin drifts or the running path is unavailable
- **THEN** the run fails without contacting a site or substituting offline projection for a service result
