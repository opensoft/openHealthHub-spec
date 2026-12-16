## Purpose

Enable operators to detect service failures, exercise documented recovery
procedures and judge a specific release using bounded independent evidence.

## ADDED Requirements

### Requirement: OP1 · Distinct health signals

The package SHALL expose a local read-only operator view separating process liveness, dependency readiness, route state and observation age. Neither the view nor its loss SHALL grant access or prevent an authorized emergency pause.

#### Scenario: Idle or paused

- **WHEN** the service is alive with an idle approved route, a disabled route or an intentional pause
- **THEN** the view distinguishes all three from a blocked dependency and generates no false queue-stall alert

#### Scenario: Lost dependency

- **WHEN** authority or storage becomes unavailable while the service process remains alive
- **THEN** the view identifies impaired readiness and affected operations fail closed
- **AND** the observer cannot restore authority or initiate retry, grant or release

#### Scenario: Missing observer

- **WHEN** two consecutive five-second observations are absent
- **THEN** the independent receiver marks the view stale and reports lost observation without inferring healthy service or zero work

### Requirement: OP2 · Bounded alerts and privacy

Within the disposable rehearsal the system SHALL sample every five seconds, distinguish stalls from expected inactivity and limit metrics, alerts, reports and diagnostics to finite approved categories and aggregate counts.

#### Scenario: Incident opens

- **WHEN** an authority, storage or cleanup failure or an unresolved receipt is observable
- **THEN** the next sample reports the condition and repeated samples create one open incident per cause

#### Scenario: Stalled work

- **WHEN** eligible queued work has made no progress for 30 seconds
- **THEN** the first sample at or after the boundary reports the stall and no earlier sample reports it

#### Scenario: Incident clears

- **WHEN** a dependency recovers or a held result is reconciled
- **THEN** one healthy sample cannot clear the alert and the second consecutive verified healthy sample clears it

#### Scenario: Sensitive marker

- **WHEN** a synthetic identifier, clinical marker, credential or malformed value reaches an error path
- **THEN** no such marker, raw message or unbounded label appears in monitoring, audit, reports or exports and foreign scope remains hidden

### Requirement: OP3 · Usable runbooks

An independent operator or clean runner SHALL reproduce the documented lifecycle using the packaged procedures and declared inputs alone. Each procedure SHALL identify the role, preconditions, expected result, stop condition, reversal and escalation.

#### Scenario: Cold rehearsal

- **WHEN** the operator starts with a verified bundle and a clean target
- **THEN** installation, configuration, independent participant opt-in, publication, ordinary exchange and a separate authorized review complete using documented interfaces

#### Scenario: Unannounced fault

- **WHEN** an independent controller injects an undisclosed receipt loss, service outage or authority failure
- **THEN** the operator distinguishes the cause from symptoms, pauses where needed, reconciles or escalates and verifies the effect count independently

#### Scenario: Change and reversal

- **WHEN** the operator follows the upgrade, restore, rollback, resume and removal procedures
- **THEN** the approved generation alone can serve after handback and the independent inventory confirms disposal

#### Scenario: Unsafe instruction

- **WHEN** a procedure requires undeclared source files, elevated clinical authority or an unverified override
- **THEN** the rehearsal fails and records the gap without performing the unsafe action

### Requirement: OP4 · Release evidence

The readiness record SHALL bind the exact candidate, guide, manifest, repositories and input versions to independent results for all approved features. It SHALL report missing proof, external limitations and decisions separately from passing checks.

#### Scenario: Complete candidate

- **WHEN** the final package and guide match the rehearsed hashes
- **THEN** the owner receives a trace from each requirement to observed results, including cumulative regressions, installed peers, recovery, upgrade, monitoring and teardown
- **AND** the record identifies local and hosted scope separately and conveys no deployment authority

#### Scenario: Candidate changes or proof is missing

- **WHEN** an artifact is rebuilt, a required action is skipped or an effect cannot be verified
- **THEN** the affected readiness claim stays open until the exact candidate is requalified or the owner resolves the scope explicitly
- **AND** a prior waiver, passing fixture or successful merge cannot supply missing installed evidence
