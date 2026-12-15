## Purpose

Determine which assertions a pinned OpenEMR read interface can substantiate
before considering it as a source for the exchange. An assessment conveys no
authority to publish an event or use a clinical fact.

## ADDED Requirements

### Requirement: OA1 · Bound the source and reader

The assessment SHALL identify the exact release and its independent issuer,
use a disposable source with generated patients, and read only the intended
subject under an explicit current binding. It SHALL refuse uncertain bindings,
unverified builds, broader grants and destinations outside the isolated run.

#### Scenario: Distinct subjects on the pinned source

- **WHEN** a reader observes two independently bound synthetic patients in their respective contexts
- **THEN** it correlates each encounter, assertion and every returned provenance target to the correct issuer and patient
- **AND** it never creates a patient link from demographics

#### Scenario: Direct reads supply no target

- **WHEN** the pinned OpenEMR 8.6.0 installation returns the precise patient-scope refusal on a bound Provenance read
- **THEN** the observer records the refusal only for that subject and checkpoint and credits no target
- **AND** it MUST NOT infer attribution, widen the grant, substitute controller data or retry with a different identity

#### Scenario: Invalid input or ambiguous identity

- **WHEN** the build differs, a reference points to another issuer or patient, the link changes, or the reader receives write or bulk privileges
- **THEN** the affected assessment stops without releasing any facts or treating a result as supported

### Requirement: OA2 · Distinguish signed evidence from a visible encounter

The assessment SHALL compare unsigned and signed observations and evaluate
signed finality, clinician confirmation and attribution to the specific
assertion version separately. Each supported claim MUST have a distinguishing
source observation.

#### Scenario: Status is constant across signing

- **WHEN** an unsigned encounter and its signed successor both appear finished or carry the same version label
- **THEN** neither the label nor the status establishes a signature or a revision
- **AND** a generic author or organization without exact attestation cannot establish clinician confirmation

#### Scenario: Verification defaults to confirmed

- **WHEN** a diagnosis with no recorded verification and one with explicit clinician confirmation both appear confirmed
- **THEN** the shared value alone cannot establish the clinician's decision
- **AND** the report identifies any independent evidence binding that decision to the exact revision or marks it unproven

#### Scenario: Explicit attestation

- **WHEN** the source distinguishes signing and identifies the responsible clinician, encounter and confirmed fact revision
- **THEN** credit only the precise assertions demonstrated by those reads and their controls

### Requirement: OA3 · Establish correction and withdrawal lineage independently

The assessment SHALL compare an initial assertion, its correction and an
explicit withdrawal. Correction requires an exact predecessor and a distinct
successor for the same assertion. Withdrawal requires the precise previously
published targets and explicit source evidence of retraction.

#### Scenario: Ordered source changes

- **WHEN** a known synthetic revision is corrected, read twice and then withdrawn
- **THEN** assess the predecessor, successor and withdrawn set against the controlled history
- **AND** the repeated read supplies no new change and no retired revision is released

#### Scenario: Absence or changed snapshot

- **WHEN** an item disappears from search, is inaccessible, becomes inactive, has only a later timestamp or lacks an exact predecessor
- **THEN** no correction or withdrawal is inferred from those observations alone

### Requirement: OA4 · Bound decisions and report limitations

The assessment SHALL verify authorization on every read, check again before
release, and distinguish source permission loss from loss of a hub link.
It SHALL report each capability as supported, unsupported or unproven for
the tested version and interface. It MUST produce no trusted exchange
event, route, claim or persisted clinical content.

#### Scenario: Permission ends during observation

- **WHEN** a synthetic source permission ends after a successful read, or the independent link is withdrawn before a result is used
- **THEN** a subsequent result cannot qualify using earlier authority
- **AND** record the observed behavior and timing of each decision point separately

#### Scenario: Completed assessment with an ineligible source

- **WHEN** the verified 8.6.0 release supplies both authorized histories and all six paired checkpoints, rejects all 36 mismatched local bindings, and refuses all six Provenance reads per patient with the exact patient-scope denial
- **AND** the other four clinical comparisons reproduce the controlled counterexamples, both loss decisions deny use, the unaffected grant remains valid, all three measurements are bounded and cleanup is verified
- **THEN** the assessment SHALL conclude ineligible for trusted clinical use while direct clinical evidence remains incomplete
- **AND** the report MUST keep provenance unproven with reason `patient-scope-denied`, record zero readable targets and grant no clinical authority

#### Scenario: A negative assessment is not inferred from failure

- **WHEN** an input, observation or control is missing, mixed, inconsistent or unverified, or permission remains effective after confirmed loss
- **THEN** the run MUST NOT count as a completed ineligibility determination
- **AND** no outcome may qualify a source or authorize publication, and failed cleanup suppresses the result

#### Scenario: Missing or incomplete observation

- **WHEN** a required exercise is missing, transport fails, or any control is invalid
- **THEN** the claim remains unproven and the report identifies the missing evidence
- **AND** the run cannot count as a completed instance assessment without the required source exercises

#### Scenario: Controlled counterexample

- **WHEN** a completed comparison demonstrates that a field cannot distinguish the required states
- **THEN** mark that inference unsupported for this surface and retain only its redacted reason

#### Scenario: Completion or interruption

- **WHEN** the run exits, fails or is abandoned
- **THEN** dispose of generated identities, clinical fixtures, ledgers and backups at teardown or within 24 hours, whichever comes first
- **AND** retain only redacted audit and test evidence for at most 30 days
