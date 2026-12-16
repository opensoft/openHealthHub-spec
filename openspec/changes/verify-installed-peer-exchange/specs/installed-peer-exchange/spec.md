## Purpose

Prove that a signed change traverses the exchange between installed peers
and reaches only the authorized practice, with the same clinical decisions
as a separately installed direct control.

## ADDED Requirements

### Requirement: IP1 · Installed and independent relationships

The qualification SHALL require separate installed chart, practice and administration sites, two independent tenant bindings and an isolated direct control. Each relationship SHALL have distinct trust, ledgers and independently verified clinical-facts 2.0, patient-link 1.0 and mapping pins.

#### Scenario: Fresh installation

- **WHEN** a new relationship is provisioned
- **THEN** the installed applications, migrations and independent site stores are verified before a disabled route is exposed

#### Scenario: Ineligible input

- **WHEN** a site, migration or pin is missing, a trust domain or ledger is shared, or a simulated peer replaces an installed app
- **THEN** qualification stops before a grant is issued and records no installed success

#### Scenario: Wrong relationship

- **WHEN** a caller presents a valid reference from a different tenant, purpose, destination or link
- **THEN** no effect, existence signal or factual content crosses the binding

### Requirement: IP2 · Route activation and causal proof

The exchange SHALL require a reviewed draft, independent opt-in by both sides, a separate authorized publisher and current patient access. The installed management screen SHALL exercise the assigned roles without acquiring participant authority.

#### Scenario: Independent decisions

- **WHEN** the editor submits a draft and zero or one participant grants permission, or the editor attempts publication
- **THEN** the new route stays disabled and neither an event nor a read succeeds

#### Scenario: Valid route

- **WHEN** both participants approve the exact revision and a different authorized approver publishes through the screen
- **THEN** only that relationship becomes eligible and an independent observer verifies the revision and effect

#### Scenario: No direct shortcut

- **WHEN** the hub path is interrupted while a distinct direct control runs
- **THEN** the pilot produces no unmediated receipt or facts response and the control completes independently

### Requirement: IP3 · Committed notification and receipt

The system SHALL preserve source event, message, delivery and digest associations from the native commit through the practice transaction. Notifications SHALL contain only the permitted references. Only independently confirmed acceptance SHALL settle delivery.

#### Scenario: Rolled-back signature

- **WHEN** the chart transaction rolls back
- **THEN** no eligible notification, hub outbox entry or practice effect exists

#### Scenario: Committed change

- **WHEN** a signed final arrives and the hub acknowledges ingestion before dispatch
- **THEN** the source cannot infer practice acceptance from ingestion
- **AND** after handling there is exactly one durable practice effect and one corresponding accepted receipt, with no billing action

#### Scenario: Lost acknowledgement

- **WHEN** a practice commit succeeds but its response is lost
- **THEN** the original effect is reconciled without duplication and the original identity is preserved
- **AND** unverifiable evidence leaves the delivery held and conflicting reuse cannot replace it

### Requirement: IP4 · Fresh facts and clinical ownership

The service SHALL bind each fresh read to the exact current versions, revision, purpose, link and authority through release. The chart SHALL own finality and the practice SHALL own independent review.

#### Scenario: Comparable final and correction

- **WHEN** the same synthetic story runs on the direct and hub pairs with distinct identities
- **THEN** both practices observe matching final and corrected outcomes, correct ancestry and rejection of the superseded version
- **AND** the hub stores no clinical content and the practice retains control of release

#### Scenario: Missing predecessor

- **WHEN** a correction arrives ahead of its verified predecessor
- **THEN** review stays held for that encounter while an unrelated authorized encounter can progress

#### Scenario: Authority changes during read

- **WHEN** the link or a grant ends, the key rotates, the route pauses or verification fails before release
- **THEN** the pending read releases nothing and a cached response or repeated request cannot substitute for a fresh decision

### Requirement: IP5 · Revocation and withdrawal

The exchange SHALL distinguish withdrawal of participant permission from a clinical withdrawal. Pause SHALL block every delivery. An active route with a separately authorized historical grant SHALL permit only an exact pointer withdrawal following loss of ordinary link access.

#### Scenario: Participant revokes

- **WHEN** either side revokes on an active route during dispatch
- **THEN** the same revision pauses the route and no later effect can use that permission
- **AND** a renewed opt-in alone cannot resume delivery

#### Scenario: Historical withdrawal

- **WHEN** ordinary link access ends and the chart withdraws the exact previously published versions under independent historical authority on an enabled route
- **THEN** the practice records only the permitted withdrawal and retains prior submissions unchanged
- **AND** a wrong target, ordinary facts request, paused route or missing historical grant is denied

#### Scenario: Administration outage

- **WHEN** the administration site is unavailable
- **THEN** eligible operations continue only while current authority can be verified and the direct emergency pause remains effective

### Requirement: IP6 · Independent evidence and disposal

An independent observer SHALL compare the installed chart outbox, hub journal, practice inbox, receipt and review state. Reports SHALL distinguish installed results from controls and contain only approved aggregate evidence.

#### Scenario: False success

- **WHEN** a response reports success with an absent, extra or inconsistent durable effect
- **THEN** qualification fails even if the interface looked successful

#### Scenario: Interrupted run

- **WHEN** setup, execution or teardown is interrupted
- **THEN** independent expiry removes all scoped runtimes, keys, data and temporary stores within the approved bounds
- **AND** no clinical marker, identifier, secret or raw response survives in exported evidence
