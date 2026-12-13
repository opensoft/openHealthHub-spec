## ADDED Requirements

### Requirement: Explicit opt-in route
The exchange SHALL bind the request to an enabled route, authenticated tenant, source, destination, purpose, exact profile and verified link. Authority SHALL be checked independently of caller input and rechecked before returning data.

#### Scenario: Cross-tenant or wrong-purpose access
- **WHEN** a request supplies a different tenant, recipient, link, issuer, purpose or contract pin
- **THEN** the exchange refuses it before disclosure and records a redacted outcome

#### Scenario: Authority expires
- **WHEN** access ends during a facts read
- **THEN** no cached or late response can be used for billing

### Requirement: Standalone operation
The Rust service SHALL operate with PostgreSQL independently of the Frappe management interface. It SHALL enforce current grants even when that interface is down.

#### Scenario: Admin site unavailable
- **WHEN** Frappe administration is down
- **THEN** authorized routes continue only while the service can verify valid grants and revocations
- **AND** missing authority blocks new access

### Requirement: Reliable delivery
The service SHALL keep a durable identity per source event and destination. Ingestion, receiver acceptance and business review SHALL be distinct. Replay SHALL produce no duplicate effect.

#### Scenario: Receiver commit followed by timeout
- **WHEN** an authenticated sender repeats the same scoped ID and content
- **THEN** the receiver returns the committed receipt without another effect
- **AND** conflicting content under that ID is blocked for investigation

#### Scenario: Out-of-order change
- **WHEN** a correction names an unverified predecessor
- **THEN** hold affected reviews, persist the gap and require reconciliation before success

### Requirement: Isolated administration
The service SHALL accept only authorized versioned changes and expose redacted operations to Frappe. Routes SHALL default to disabled.

#### Scenario: A draft mapping is edited
- **WHEN** an administrator saves an unapproved or conflicting revision
- **THEN** the running policy remains unchanged and no new delivery is enabled
