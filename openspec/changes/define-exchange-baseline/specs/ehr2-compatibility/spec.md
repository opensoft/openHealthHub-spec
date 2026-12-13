## ADDED Requirements

### Requirement: Preserve both native contracts
The compatibility suite SHALL pin clinical-facts 2.0 and patient-link 1.0 independently, verify both schema copies against their canonical definitions and leave the direct peers unchanged.

#### Scenario: Unexpected schema change
- **WHEN** a pin, schema byte or locked Git revision differs
- **THEN** validation fails without downgrade, mock fallback or peer configuration changes

### Requirement: Signed billing evidence
The adapter SHALL emit only versioned pointers in notifications. A notice SHALL NOT grant access to the referenced content.

#### Scenario: Final signed visit
- **WHEN** the verified clinical source confirms a final encounter
- **THEN** an authorized fresh read can supply the confirmed diagnosis once under the expected review revision
- **AND** an unsigned or unconfirmed snapshot is refused

### Requirement: Exact version lineage
The adapter SHALL preserve source identifiers and versions and the receiver SHALL hold precisely the reviews that depended on corrected or withdrawn evidence.

#### Scenario: Correction
- **WHEN** a confirmed diagnosis replaces a known version
- **THEN** the prior review is held, the replacement requires a new authorized read and submitted work receives correction or void review only

#### Scenario: Retraction
- **WHEN** a published version is withdrawn
- **THEN** a previously accepted review based on it is held and it cannot reappear in a fresh billing read
- **AND** a retry cannot apply the hold twice

#### Scenario: Revoked link
- **WHEN** billing access ends
- **THEN** only independently authorized historical pointer withdrawals may proceed and a paused link blocks all access

### Requirement: No shared side effects
Phase 1 SHALL run with disposable peer ledgers, fresh credentials, synthetic fixtures and loopback transport only. It SHALL NOT submit claims, route to a site, sign admission records or alter the current QA checkpoint.

#### Scenario: Pilot is discarded
- **WHEN** the harness exits
- **THEN** it leaves the two application checkouts, active pair, live queue and site ledgers unchanged
