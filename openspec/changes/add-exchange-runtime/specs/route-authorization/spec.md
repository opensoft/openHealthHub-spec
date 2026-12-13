## ADDED Requirements

### Requirement: RA1 · Bind authority independently of the caller
Rust SHALL authenticate distinct tenant-scoped services over loopback mutual
TLS. Every event, dispatch, retry, receipt, status query, capability query and
facts request SHALL use trusted route state, identity, issuer, audience,
operation, purpose, direction, link and exact contract and mapping pins.

#### Scenario: A caller changes a binding
- **WHEN** a caller supplies another tenant, route, purpose, recipient, link, key generation or pin, or supplies an authority snapshot
- **THEN** no data, delivery or existence information is released and only a redacted denial is recorded

#### Scenario: An independent consumer is added
- **WHEN** a second synthetic relationship uses the same event reference
- **THEN** its separate grant, delivery and receipt apply only to that relationship
- **AND** neither consumer can read or affect the other's results

### Requirement: RA2 · Revalidate through release
The service SHALL verify current grants, revision, keys, expiry, revocations
and pause state for every operation and again before dispatch or release.
It SHALL deny access immediately if verification is unavailable.

#### Scenario: Authority changes mid-read
- **WHEN** a grant expires, the key rotates, a link is revoked or a pause commits before the release check
- **THEN** the old decision cannot release facts or authorize retry
- **AND** a prior approval or cached response cannot substitute for verification

#### Scenario: Administrative or authority outage
- **WHEN** Frappe is unavailable
- **THEN** eligible operations continue only if Rust can verify fresh authority and pause state independently
- **AND** losing either verification blocks delivery and disclosure without a grace period

### Requirement: RA3 · Constrain historical access
An enabled pilot route SHALL permit a historical grant only for a separately
authorized withdrawal of the exact previously published versions. Disabled or
paused routes SHALL block all delivery, including historical withdrawals.

#### Scenario: Billing grant revoked
- **WHEN** a verified historical withdrawal targets the original published version set after ordinary link access ends
- **THEN** only the authorized pointer withdrawal can proceed
- **AND** an unverified target, facts read, correction, new final or paused-route attempt is denied
