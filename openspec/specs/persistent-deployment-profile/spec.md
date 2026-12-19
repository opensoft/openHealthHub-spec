# Persistent deployment profile

## Purpose

Define how one persistent, private exchange must preserve independent clinical authority, delivery integrity and operator control across bounded service lifetimes. Qualification uses only isolated synthetic installations. Site acceptance remains separate.

## Requirements

### Requirement: PD1 · Distinct private profile

The system SHALL identify a separately signed profile for a dedicated Opensoft-managed private Linux amd64 VM in a site-approved region. Qualification SHALL use isolated synthetic inputs, one openChart and openPractice pair and an independent direct control. The system SHALL preserve the original 0.14.0 profile and deny all traffic until explicitly authorized.

#### Scenario: Clean start

- **WHEN** an operator supplies the approved profile, guide, platform, dependency inventory, independent trust and pinned peer contracts on a clean isolated target
- **THEN** the service reports its verified identity, starts disabled with zero admissions and exposes no public route
- **AND** the control and mediated peers have separate identities, stores, trust and outcomes

#### Scenario: Boundary violation

- **WHEN** an input selects an unapproved target, shared QA, foreign scope, a real credential, a shared ledger, an uncontrolled network path or altered inventory
- **THEN** setup stops before a grant, durable installation change or external effect and reports only a safe category

#### Scenario: Profile substitution

- **WHEN** the earlier package receives a persistent plan or a candidate receives the earlier approval, a substituted guide or a different signer
- **THEN** verification refuses it and the original signed package, deadlines, limits, pins and direct delivery remain unchanged

### Requirement: PD2 · Independent custody and rotation

The system SHALL separate the Opensoft vault and identity issuer, release signing, participant grant authority, installation and operations. Qualification SHALL use independent synthetic substitutes. The system SHALL require current role, identity, purpose, audience, scope, generation and validity for every protected action.

#### Scenario: Correct rotation

- **WHEN** a verified replacement credential takes effect for a scoped service
- **THEN** the prior identity loses authority at the transition, the new identity can exercise only its assigned role and no grant, window or budget is extended by rotation

#### Scenario: Trust failure

- **WHEN** verification cannot establish current authority because of unavailable custody, stale trust, invalid time, revocation or a foreign issuer
- **THEN** the affected operation and effect are denied immediately, a prior success supplies no grace and a separate pause or fence remains available

#### Scenario: Conflicting duties

- **WHEN** a custodian substitutes its own release approval, an editor attempts self-publication or an administrator acts for a participant
- **THEN** the system refuses the action and produces no new capability or clinical response

### Requirement: PD3 · Bounded authority across a persistent lifetime

The system SHALL limit each service instance to 240 seconds and 64 decisions, retiring it at the first boundary. Only an independently authorized successor with exclusive ownership SHALL be eligible to continue a current, published route. The system SHALL recheck both independent participant grants and current route authority on every operation and before every effect.

#### Scenario: Time and count independently exhausted

- **WHEN** elapsed authority reaches 240 seconds with decisions left or the 64th decision consumes the remaining allowance before expiry
- **THEN** no subsequent protected operation can use that instance and a restart preserves the original deadline, consumption and retirement

#### Scenario: Authorized handoff

- **WHEN** an authorized successor presents fresh proof within an open window after verified checkpoint and fencing of the outgoing sender
- **THEN** at most one sender can act, unfinished obligations retain their identities and prior revocations, holds and spent requests remain effective

#### Scenario: No implicit grant

- **WHEN** either opt-in is absent, the user lacks operation-specific permission, the publisher is missing, the window ends, a pause exists or continuity is uncertain
- **THEN** the route cannot send or release facts, including during restart, rotation or succession
- **AND** no service, monitor or administration session can publish or resume on behalf of the distinct approver

#### Scenario: Revocation races a delivery

- **WHEN** a participant revokes, the source link changes or a target is retired after queueing and before a business effect
- **THEN** the original transaction cannot proceed under stale or rebound authority and retirement cannot be reversed by provisioning the same identifier

### Requirement: PD4 · Verifiable exchange and separately authorized review

The system SHALL exchange only approved reference notifications under the pinned openChart billing purpose and SHALL settle delivery only against authentic committed practice evidence. Each practice review read SHALL have independent fresh authorization. The chart owns clinical truth. The practice owns review, holds, release and submitted history.

#### Scenario: End-to-end acceptance

- **WHEN** a committed chart notification is admitted and the intended practice confirms its native transaction
- **THEN** independent observations match the original event, message, delivery, versions, recipient, digest, one native effect and one settled receipt
- **AND** no foreign effect, direct duplicate, charge, claim, automated release, diagnosis assertion or alteration of submitted work occurs

#### Scenario: Lost or ambiguous receipt

- **WHEN** only an ingestion acknowledgement is available, a response is lost or a native lookup is unsupported, unauthorized, incomplete or contradictory
- **THEN** the original delivery remains unresolved without automatic resend, fallback, invented evidence or peer writes by the observer
- **AND** only independently verified matching committed proof can settle it without a second effect

#### Scenario: Explicit retry after established absence

- **WHEN** an operator requests retry with independently proven absence, an expired lease, satisfied backoff, remaining attempt budget and fresh authority
- **THEN** the eligible delivery uses its original identity, respects the three-attempt ceiling and cannot bypass a hold, pause or conflicting predecessor

#### Scenario: New review request

- **WHEN** the intended practice makes a fresh, authorized read for the exact patient link, purpose and versions
- **THEN** release requires a fresh nonce, consent, current link, lineage, finality, source identity, review revision and independently pinned facts 2.0, link 1.0 and mapping
- **AND** any failed, stale or replayed check returns no facts even after a successful delivery and the hub stores no facts

#### Scenario: Historical withdrawal

- **WHEN** an event refers to a revoked relationship
- **THEN** only an independently authorized withdrawal for the exact previously published identity can proceed and pause overrides even that grant

#### Scenario: Ineligible source or version

- **WHEN** OpenEMR 8.6.0 on the assessed interface, clinical 1.0, a substituted mapping or an unapproved peer is offered
- **THEN** the system refuses admission without a clinical read or substitute response

### Requirement: PD5 · Measured endurance and attended operation

For 015 synthetic qualification the system SHALL demonstrate one fully automated, uninterrupted 1,440-second installed simulation of 24 modeled hours with independently measured real time and outcomes. It SHALL exercise three consecutive 480-second windows using three distinct simulated operators and fresh independent synthetic authority. Separate automated operator-response scenarios SHALL pass. Execution SHALL require no human interaction, human attendance, scheduling, manual approval, operator browser, real operator enrollment or live signature. Owner ratification and independent review SHALL remain outside execution. A future site window SHALL be limited to eight attended hours and require its own decision.

#### Scenario: Full day of measured work

- **WHEN** one frozen isolated installation completes 1,440 continuous real seconds under one independent monotonic origin with one simulated hour per 60 real seconds
- **THEN** the observer verifies 288 consecutive non-overlapping five-real-second intervals, each representing five modeled minutes, 96 per shift, with one timely independent health sample and at least one new complete mediated sequence in each interval
- **AND** each sequence begins and completes inside its own interval with a distinct committed source event, authorized delivery, one verified native practice effect, authentic settled receipt, separately authorized fresh practice read and independently verified disjoint direct comparison
- **AND** the record reports actual and modeled shift bounds separately, turnover, grants and denials, backlog, throughput, latency, saturation, capacity refusals, decision counts, resource peaks, cleanup and elapsed time using bounded redacted evidence

#### Scenario: No artificial endurance credit

- **WHEN** the observer detects changed scale, altered service or safety time, a clock discontinuity, early finish, stitched or replayed evidence, idle substitution, skipped or late work, missed observation, unproved cleanup, expired authority, installation restart or changed inputs
- **THEN** the supervisor denies work, fences the sender, preserves unresolved outcomes, verifies cleanup and invalidates the whole simulation
- **AND** it supplies zero partial credit, permits no catch-up or resumed timeline and requires a new complete qualification after correction

#### Scenario: Shift change or loss of attendance

- **WHEN** a simulated window opens at real offset 0, 480 or 960 seconds
- **THEN** the path starts paused and requires fresh independently verified source and destination opt-ins, separate approval to open, distinct operator control, observer, stop and backup availability bound to that installation, session, role, generation and exact window
- **AND** the previous authority expires at its boundary, with independently verified reconciliation, pause, exclusive fencing, retirement and stale-key denial before successor action, and final closure at 1,440 seconds
- **AND** missing or withdrawn simulated authority, lost observation, conflicting duties or failed turnover immediately denies further work and triggers fencing and failure without offline grace
- **AND** synthetic decisions convey no site rights and a real site's loss of required attendance still requires immediate denial, fencing and new authority before any future work

#### Scenario: Feasible native cadence

- **WHEN** the same candidate undergoes a separate, zero-credit installed timing trial before qualification
- **THEN** independently verify 12 consecutive complete five-second intervals including a bounded writer succession and two independently authorized planned early handoffs at real offsets 20 and 40 seconds under the same workload and safety rules
- **AND** measure setup, per-interval start and finish, transition cost, smallest positive margin, terminal verification and removal on actual clocks, with no pre-committed effect, cached receipt or preauthorized read
- **AND** insufficient margin, a missed transition or any omitted proof blocks qualification without reducing the workload or relaxing a deadline

#### Scenario: Authority, clinical and clock isolation

- **WHEN** a simulated role or successor asks to act, including immediately before an effect or release
- **THEN** verify current independent control and trust, scope, purpose, role permissions, both participant decisions, route, consent, immutable link, identity, generation, nonce, lineage, finality, versions and pinned mapping as applicable under PD1–PD4
- **AND** deny on stale, shared, revoked, replayed or foreign authority, any substituted profile or simulated identity outside its isolated run, and retire each writer at the first of 240 real seconds, 64 decisions or any earlier cutoff with no restart reset
- **AND** any duplicate, unauthorized disclosure, foreign effect, prohibited clinical or billing mutation, changed direct path, QA access or use of a real participant or credential fails qualification

#### Scenario: Automated alert, acknowledgement and escalation

- **WHEN** separate fault drills inject dependency loss, missing observations, an eligible stall, missing primary acknowledgement and forged or replayed responses
- **THEN** the independent read-only receiver uses five-real-second deadlines, reports dependency loss at the next sample and unknown work after two consecutive misses, and raises a single incident per cause on the first sample at or beyond 30 real seconds of eligible inactivity
- **AND** verify exactly one authentic primary acknowledgement for the responsive case, no escalation after it, and one escalation to a distinct backup at the next unacknowledged sample with verified backup receipt in the unavailable case
- **AND** reject forged, wrong-recipient, stale or replayed acknowledgements, keep a failed escalation held, require two consecutive healthy samples to clear the cause and never infer resume from clearance or delay safety denial until an alert

#### Scenario: Automated independent pause and recovery

- **WHEN** separate automated scenarios remove Frappe, suppress pause confirmation, interrupt a sender or storage, restore a checkpoint or present a stale writer
- **THEN** verify an independently authorized pause without Frappe and external fencing on unconfirmed pause, with independently observed cessation and zero stale-writer effects
- **AND** time each qualifying recovery from the first independent failure observation through response, restoration, reconciliation and usable verified pause in at most 3,600 real seconds under PD7
- **AND** compare the common checkpoint, original source, hub and practice histories, consumed requests, revocations and receipts, proving zero lost acknowledged effects and zero duplicates
- **AND** hold both candidate senders on ambiguity, missed deadline or contradictory proof, with no invented receipt, upstream write, automatic resend or fallback, and require separate fresh authorization and exclusive ownership for any exercised return

#### Scenario: Automated closure and disposal

- **WHEN** normal completion, fault, cancellation, abandonment, lost observer or interrupted handback occurs
- **THEN** revoke authority, independently confirm pause or fencing, retain pending obligations as unresolved, verify cessation, reject old keys and prove removal of each disposable instance, secret, journal, backup, replica and other copy by teardown or 86,400 real seconds from oldest creation, whichever comes first
- **AND** independently verify sanitized export expiry within 30 real days of creation, including separate real-deadline boundary and abandonment checks under PD8, with no age reset by preparation, replacement, restore, simulation or copying
- **AND** any missing reconciliation or destruction proof, leaked marker, unbounded telemetry, raw identifier or retained clinical fact at the hub fails the corresponding gate

#### Scenario: Evidence cannot become human or site proof

- **WHEN** reviewing the run, its fault scenarios or any proposed release or site disposition
- **THEN** distinguish actual elapsed measurements, modeled units, synthetic authorities, exact candidate inputs, independent evidence, failures and unresolved gaps, and accept only the compressed simulation classification for a complete passing result
- **AND** reject any representation as actual 24-hour endurance, human attendance, real operator competence, long-duration capacity, site readiness, owner acceptance, installation or activation authority
- **AND** retain all PD9 local, installed, independent, hosted and site decisions separately

### Requirement: PD6 · Independent alerts and stop authority

The system SHALL report bounded, redacted health, readiness and route state to an independent read-only receiver at five-second intervals. Qualification SHALL verify operator acknowledgement and escalation without relying on the administration interface.

#### Scenario: Unavailable dependency or missing samples

- **WHEN** authority, storage, service, receipt resolution or disposal fails
- **THEN** the next sample surfaces the cause and two consecutive missed samples mark work unknown without inventing zero counts or delaying immediate denial

#### Scenario: Stall and recovery

- **WHEN** eligible queued work has made no progress for 30 seconds
- **THEN** the first sample at or beyond the boundary raises one incident per cause, idle or paused time does not count and two consecutive verified healthy samples are required to clear it
- **AND** alert clearance does not resume delivery

#### Scenario: Independent stop and escalation

- **WHEN** Frappe is unavailable or primary acknowledgement fails during an incident
- **THEN** the operator can pause independently, unconfirmed pause triggers external fencing, and an independent observer verifies cessation and escalation to the backup responder
- **AND** the monitor cannot issue commands or release data

### Requirement: PD7 · Recovery to verified pause

Each qualifying recovery drill SHALL reach independently verified pause within 3,600 elapsed seconds of the first independent failure observation. The system SHALL preserve every acknowledged effect, prevent duplicates and refuse resumption until independent reconciliation and fresh approval.

#### Scenario: Timed cold recovery

- **WHEN** a process, storage or host failure forces a restart or clean-target recovery from an approved checkpoint
- **THEN** the clock includes response, restore, comparison and verification and stops only with usable state and authority checks, the former writer fenced, the correct generation paused and all acknowledged effects accounted for
- **AND** a process start, healthy dashboard or later resume cannot substitute for the measured endpoint

#### Scenario: Time exceeded or proof missing

- **WHEN** elapsed time exceeds 3,600 seconds or the witness, original receipt, peer histories, consumed requests or revocation evidence disagree
- **THEN** the drill fails and the affected binding remains held, including both possible senders, without a time-based override

#### Scenario: Verified return or rollback

- **WHEN** a failed upgrade or proposed handback requires a prior compatible generation or the direct path
- **THEN** drain or hold all work, compare a common checkpoint with both peers, reject stale workers and prove exclusive ownership before a distinct approver authorizes resume
- **AND** preserve unrelated direct traffic and never silently change the path of an uncertain delivery

### Requirement: PD8 · Explicit data lifetimes

The system SHALL maintain a data-class inventory and distinguish verified site policies from synthetic fixtures. Qualification SHALL destroy disposable state at teardown or within 24 hours of creation, whichever occurs first, and expire redacted test and audit exports within 30 days.

#### Scenario: Site policy gaps

- **WHEN** a class lacks a current approved policy, purpose, owner, clock, storage boundary, destruction method, verification record or applicable exception disposition
- **THEN** record the gap and block affected site acceptance without inferring a schedule from the rehearsal or copying patient information into the record

#### Scenario: Turnover and abandoned removal

- **WHEN** the endurance run spans the deadline of any disposable ledger, key, backup, replica or temporary copy, or the operator disappears
- **THEN** an independent watchdog verifies removal by the original deadline including setup time and rejects use of expired material
- **AND** a restart, backup or restore cannot reset age, pending effects cannot be discarded as settled and failed disposal invalidates qualification

#### Scenario: Private marker and retention boundary

- **WHEN** marker-bearing inputs traverse ordinary, error, backup, monitoring and export paths
- **THEN** no clinical facts persist at the hub or in its backups and no sensitive fields, raw messages or unbounded labels enter logs, reports or alerts
- **AND** only sanitized aggregate evidence may leave isolation and expired exports are independently verified absent

### Requirement: PD9 · Separate release and site decisions

The release record SHALL distinguish exact-build qualification, independent assessment, site acceptance, disabled installation and route activation. The record SHALL identify Brett as sponsor, Opensoft as operations coordinator and each participant as the authority to nominate its own decision makers.

#### Scenario: Complete or substituted evidence

- **WHEN** a reviewer checks a candidate
- **THEN** the record binds its binary, configuration, signer, guide, trust, profile, repository and peer revisions to independent local, installed, controlled and hosted results, including skipped cases and remaining risks
- **AND** changed inputs or missing evidence reopen the affected decision and prevent a transferable readiness claim

#### Scenario: External analysis unavailable

- **WHEN** a review tool cancels, skips or supplies incomplete evidence
- **THEN** seek verified SonarCloud results, investigate, retry where possible and report the actual outcome without counting a skip or cancellation as a pass
- **AND** only an unavailable optional check can use separately approved, independently verified equivalent coverage and no required gate, unresolved finding, review thread or required scenario is waived

#### Scenario: Installation and activation remain separate

- **WHEN** the rehearsal succeeds but a site, region, nominee, custodian, operational contact, policy, approved window, tested reversal or explicit target decision is absent
- **THEN** the site remains blocked and neither the rehearsal nor owner sponsorship authorizes an installation
- **AND** an installation approval alone permits no route activation, which requires a distinct site decision, both current participant grants, separate publication, fresh link and consent checks and an independently verified stop path
