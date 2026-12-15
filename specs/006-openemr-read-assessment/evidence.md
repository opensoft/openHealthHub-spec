# Local qualification · 006

## Entry order on 2026-12-14

1. Verified the [three main commits and checkout authority](../../openspec/changes/assess-openemr-read-only/owner-ratification.md) after the PowerShell placement check. Preserved all original 002 changes before establishing clean base trees. Verified both assembly gitlinks, recomputed both recursive tree hashes and all 11 shape hashes with `python3 -B scripts/validate-pins.py`. Continued the approved proposal on the matching spec branch.
2. Confirmed constitution 1.0.0, all 10 Spec Kit manifest hashes and explicit [006 selection](quickstart.md). Ran specify, clarify, plan, tasks and [read-only analysis](analysis.md) in order. Rechecked prerequisites including tasks and the requirements checklist. Locked OpenSpec 1.12.0 strict checks passed for the change and all three changes.
3. Recomputed the [input review](../../openspec/changes/assess-openemr-read-only/input-review.md) values against the selected checkout. Both tree hashes, shape, lock and mapping matched. All six private bare heads, four peer gitlinks and four packaged schema comparisons against two canonical digests passed. No alternate object stores.
4. Rehashed the 231252857-byte OpenEMR release before reading it. Verified 8.6.0, Composer lock and installed inventory digests, all 187 production package identities and references. The autoloader platform check and 40 non-development Composer checks passed, with 33 root extensions declared. Debian trixie amd64 base `sha256:ab3b3c8c5159eebfca4376430132d53c4d425f869c765ecbe47177a030da575d`, PHP 8.4.28, MariaDB 11.8.9 and Composer 2.8.8. Local dependency image `sha256:e6694f17bc6597c9168a9b6f816c10c7a76cb9ae714aa6b16dc6f39fed6c2680`. SHA-256 of `dpkg-query -W` across 229 packages is `eee48bc4c2b755788c933063d5b5b5cc5f4df2247f1f3d054609d11193aa1868`.
5. Before any suite, `python3 -IB code/ci/delivery.py --preflight` passed. Repeated the preflight and retention probes in the exact source image. Docker's default init initially prevented PID 1 watchdog verification. Stopped and specified `--init=false` as in the delivery launcher. Both runs then verified loopback, absent IPv4/IPv6 egress, read-only root, unprivileged execution, fresh trust rejecting old signatures, tmpfs, 24-hour and day-30 boundaries. Abandonment exited 137 at the independent five-second deadline, normal teardown exited 0 and both namespaces were absent. No acceptance cases preceded this correction.

## Baseline before new tests

Ran [the 005 procedure](../005-exchange-administration/quickstart.md) on unchanged code
9a69fe0 after entry commit 7d270bc. Private profile 1 + 45 + 8, locked Rust
4 + 31 + 4 and delivery 44 passed. The native exchange launcher passed with
no skips permitted. The initial output filter omitted its lowercase count lines.
Counted 19 protocol, 11 native and 31 + 3 administration cases directly in the
selected test classes. Total 201. Both one-case launcher checks passed separately.

## Tests first

Before production edits, set OPENEMR_ARCHIVE to the verified release and ran
`python3 -IB -m unittest discover -s code/assessment -v`. Each of 35 cases
failed separately at the missing assess or source module, including the instance
case. This establishes missing implementation only. Per-behavior checks require
the actual assertions to run. In spec, `python3 -IB ci/test_trace.py` showed
seven prior passes and two new failures because the invalid story and unmapped
task for 006 were silently accepted.

## Comparison and review controls

The 15 observer, ten comparison and five report cases passed after implementing
the first comparison boundary. The remaining five were still red for the source
launcher. Then 34 standalone cases passed. All nine trace mutations passed.
Local review added three regressions before correction. One unverified provenance
target and generic verdict combinations were accepted, and a failed grant lookup
escaped unsanitized. Two failures and one error turned green after requiring a
fresh same-subject versioned target, typed result combinations and bounded errors.
The standalone suite now passes 37 cases. No synthetic comparison qualifies the
source. The hosted command excludes the opt-in release exercise.

## Pinned source run and remaining boundary

At code `70c612b0f088255f04ec928861bde9776588f2d6` the count-only run
installed the archived application via its Installer, using private MariaDB on
a Unix socket. The initial installation stopped at PHP state storage on the
read-only root. A regression required a private session directory on tmpfs.
A separate regression removed a collection request in favor of the known
synthetic resource. Both now pass. The controller used the release's
PatientService and EncounterService to create two distinct generated subjects
and two visits. No site database or patient data was imported. The controller
has no route to the exchange. The observer never wrote clinical state.

The source returned a CapabilityStatement over loopback TLS. OpenID discovery
matched the expected issuer, authorization, token and registration endpoints.
An ungranted read of a specific generated patient was denied. An initial public
registration specifying an unsupported optional method failed. A failing test
preceded its removal. Registration then succeeded with the requested patient
read scopes and no request for offline, bulk, user, system or write privileges.
A PKCE authorization request returned HTTP 307 to the exact local login form.
The launcher did not follow the redirect or supply clinician authority. The
[documented patient authentication and consent step](https://github.com/openemr/openemr/blob/0900a6230f1186322dd5c68cb807a58e9eca5aea/Documentation/api/AUTHENTICATION.md)
has not been implemented in the fixture flow. Registration, discovery and a
negative read do not establish authorized patient access.

| Capability | Instance verdict | Missing control |
| --- | --- | --- |
| Subject binding | Unproven | Two independently granted patient reads with verified references |
| Finality | Unproven | Same visit before and after signing plus an unchanged visit |
| Confirmation | Unproven | Explicit clinician confirmation versus default verification |
| Provenance | Unproven | Clinician and precise assertion revision on a real response |
| Correction | Unproven | Demonstrated predecessor and successor and a stable repeat |
| Withdrawal | Unproven | Explicit retraction and exact controlled set |
| Permission | Unproven | Prior success, confirmed permission loss, first decision and unaffected subject |
| Local link | Unproven | Actual authorized observation followed by link termination and timed recheck |

No source or link duration was measured. Unit tests exercise positive, negative
and ambiguous outcomes independently. They cannot establish limitations of the
product. No trusted event, route, clinical decision, claim or persisted raw record
was produced. The host verified removal. The source image passed the independent
abandonment probe. A full authenticated interruption remains unexercised.

## Local review and validation

Reviewed the three local branches against origin/main. No hosted 006 PR exists.
The 35 initial cases grew to 46 after review and source integration. The complete
run with OPENEMR_ARCHIVE passed 45 controls and failed the one instance assertion
`controlled patient reads incomplete`. The standalone run omits that exercise.
The reporting path intentionally returns non-success when the data is incomplete.
Twenty single-fault in-memory comparisons each produced an isolated assertion
failure without an import error. They covered release, issuer, audience, subject,
link, write and bulk scope, loss during a read, references, constant status and
default verification, incomplete and stale attestation, predecessor, repeat,
ambiguous withdrawal, outage, missing evidence, unsafe output and interruption.
These later checks supplement the initial red record. They do not replace it.

The remaining implementation starts at synthetic patient enrollment, interactive
consent and a patient-scoped read using the approved issuer. Complete the real
transition and timing exercises only after two authorized reads succeed. No
provider impersonation, alternate grant or inferred authorization is in scope.
Leave T006, source qualification, hosted verification and T017 open. No admission,
baseline 4.3 closure, deployment or merge.

The final inherited rerun on code 70c612b passed 201/201. Counts were 54
private profile, 39 Rust, 44 delivery, 19 protocol, 11 native and 34
administration. The two independent launcher checks also passed. Nine trace
mutations, 15/15 mapped identifiers for 006, both assembly path checks, naming,
manifest and phase 1 validation passed. Strict OpenSpec validation passed for
006 and for all three changes. Neither hosted checks nor independent admission
has run for this local checkpoint. The assembly must reference both local
component commits together. The image and report limitations above remain.

## 2026-12-15 · Consent entry record

The [renewed exception](../../openspec/changes/assess-openemr-read-only/owner-ratification.md#second-one-time-checkout-exception-for-006)
applies to the existing Linux assembly. Verified prior 002 contents and modes,
including all pending files and the ignored selection. Confirmed all three
main tips against the prior base and selected matching clean 006 branches at
assembly b43c372, spec 5d34bf7 and code 70c612b.

Before testing, repeated the prerequisite and checklist review, checked
constitution 1.0.0, 10 core files, 15 mapped identifiers, 17 tasks, all 11
shape digests, both pins and recursive trees, and all three strict OpenSpec
changes. Reviewed the approved design and analysis. T006 still requires two
independent patient grants. The six private heads, four gitlinks, canonical
schema comparisons, lock and mapping all matched. Rechecked the exact 8.6.0
release and image above, 187 Composer packages, 40 platform requirements and
the runtime inventory. Delivery preflight and the matching probes in the
source image verified loopback, blocked egress, fresh trust, expiry, normal
teardown and independent removal after abandonment before any suite.

The inherited baseline passed before implementation (54 private, 39 Rust, 44
delivery, 19 protocol, 11 native and 34 administration, plus two launcher checks).
The first release-backed test run reported 45 passes, eight missing-module
errors and two failures. The new assertion expected authorized patients and
got interaction-required. The existing full clinical assessment remained
incomplete. A ninth consent test for individual action cards also failed on
the missing module before implementation.

## 2026-12-15 · Patient authentication and consent

Local code `dc88eaff3600987a9bb791d1d99910c5f4554e68` supersedes the
login-only result above for T006. The [read contract](contracts/assessment.md)
and [quickstart](quickstart.md) describe the conditions and commands.

The fixture controller enrolled two synthetic patients through OpenEMR's
[portal service](https://github.com/openemr/openemr/blob/0900a6230f1186322dd5c68cb807a58e9eca5aea/src/Services/PatientAccessOnsiteService.php).
It used generated identities and a private database under the independent
watchdog. Each patient used the release's own login and consent forms over
loopback TLS. No administrative identity was substituted for a patient.
The reader performed GETs only, without database access. The controller
created the fixtures and registered the disposable public client.

| Check | Observed result |
| --- | --- |
| Discovery and denial before grant | Pinned issuer and endpoints matched. Both patient reads were refused before consent. |
| Decline | A separate patient interaction returned a state-matched denial without a code. |
| Approve | Fresh patient contexts returned two independent authorization codes and distinct scoped grants. The client checked the exact callback and state and exchanged each code using its own PKCE verifier. |
| Read | Each grant matched the enrolled patient. Each Patient ID, Encounter ID and Encounter subject matched the known history. No demographic matching or collection search. |
| Local link | The first link ended after receipt and before use. The next decision refused the observation and the second patient's control read succeeded. |
| Cleanup | The launcher verified removal before crediting results. Only bounded counts, flags, verdicts and relative time leave the worker. |

### Test-first corrections and local review

- A source run stopped on the Condition consent card. Reproduced the rejected three-category form before accepting those exact choices. The scope check still refuses missing, duplicate, unrelated and broader choices.
- A later run rejected the source's scope response. A failing regression established the 8.6.0 envelope difference. Kept the four clinical read scopes mandatory and refused additional access.
- Added failures for missing aggregate evidence and a held observation on an ended link. An additional review case showed the original reader accepted another visit of the same subject. Bound both the reader and transport to the expected encounter before I/O.
- Tested expiry across the read, misplaced bearer use, signup versus permission, public callback state, refusal, patient role, typed counts and incomplete observations. No authorization or source response is fabricated for the instance case.

### Disposition

The full release-backed run passed 62 of 63 cases. All 61 standalone checks
and the new consent case passed. An independent fresh instance also passed the
targeted consent command. The existing full-assessment assertion remains red.
Patient and encounter identity and the local link decision are supported within
this synthetic exercise. Source permission withdrawal and its timing, signed
finality, confirmation, precise provenance, correction and withdrawal remain
unproven. Declining an initial grant does not measure revocation of an active
one. No clinical content was published or routed. No site or QA change, hosted
publication, owner admission, archive or merge occurred.

### Validation on the committed code

The inherited rerun passed 201 of 201 (54 private, 39 Rust, 44 delivery,
19 protocol, 11 native and 34 administration), plus the two separate launcher
checks. The final aggregate CLI run confirmed two distinct histories, denial
and verified removal. Its local-link refusal took less than one millisecond at
the reported resolution. No source revocation duration was recorded. The CLI
reported incomplete and returned non-success as required.

Nine trace mutation tests, all 15 identifiers across 17 tasks, two feature
path tests, phase 1, repository naming and the manifest passed. Strict OpenSpec
validation passed for the selected change and all three changes. The source
exercise remains local. Assembly verification of both component commits
is separate from hosted validation, T017 and baseline 4.3 disposition.

## Remaining controls · 2026-12-15 entry

Under the [remaining 006 checkout authority](../../openspec/changes/assess-openemr-read-only/owner-ratification.md#remaining-006-checkout-authority)
verified the preserved 002 inventory and three origin main refs. Selected
clean 006 assembly d147d34, spec cbd4a2d and code dc88eaf. Before testing
rechecked 1.0.0, prerequisite paths, checklist, analysis, ten core hashes,
15 identifiers, 17 tasks, the assembly pins, 11 shape hashes and three
strict OpenSpec changes. Reverified all six private heads, four gitlinks,
both schema copies for each peer, lock, mapping and the original release,
Composer inventory, runtime image and platform inputs. Both preflights
passed including independent watchdog expiry and removal, read-only root,
blocked egress, loopback, isolated trust and custody clocks.

The inherited rerun passed 54 private cases, 39 Rust, 44 delivery,
19 protocol, 11 native and 34 administration (201), plus both launcher
checks. Before implementation the release run passed 62 of 72. The two
new instance assertions found no scoped clinical counts and no permission
clock. The existing completion check stayed red. Five boundary and two
comparison tests lacked the reader controls and history module. A further
receipt test rejected a valid expanded result, giving eight isolated
test errors in the fast suite. Authentication and consent still passed.

## Controlled observations · 2026-12-15

Implemented T006–T013 against the same verified 8.6.0 archive. The CLI
controller used the generated installer identity through the source's API
password check, required signing, issue and administrative privileges, and
selected the one fixture facility as the primary organization. All application
state was disposable. The observer held only the four approved patient read
scopes. No release patches, wider grant, alternate identity, search or exchange
publication were used to obtain evidence.

The controller used the [signature service](https://github.com/openemr/openemr/blob/0900a6230f1186322dd5c68cb807a58e9eca5aea/library/ESign/Api.php),
[issue service](https://github.com/openemr/openemr/blob/0900a6230f1186322dd5c68cb807a58e9eca5aea/src/Services/PatientIssuesService.php)
and [grant service](https://github.com/openemr/openemr/blob/0900a6230f1186322dd5c68cb807a58e9eca5aea/src/Services/TrustedUserService.php).
The reader compared both histories at all [six checkpoints](contracts/assessment.md).
The independent comparison history stayed unsigned, with no verification
recorded and the original diagnosis. All observations below are specific to
the patient-authorized interface in this release.

| Scenario | Controlled observation and limit |
| --- | --- |
| OA1 · distinct histories | Supported for two authorized patients, distinct visits and distinct linked diagnoses. Each subject and encounter reference matched its known binding. Zero provenance targets could be read. Full OA1 stays open. |
| OA1 · uncertain audience, subject or grant | Real unauthenticated requests and declined consent failed. Wrong build, changed authority, excess scope, conflicting types, duplicate members and incorrect targets use offline negative controls. No demographics were used for linking. |
| OA2 · signing | Unsupported inference from status or version. The encounter remained finished with version 1 across an independently checked signature. |
| OA2 · verification | Unsupported inference from verification alone. Both missing source verification and explicit source confirmation projected as confirmed in the same terminology system. |
| OA2 · attribution | Unproven. Both histories received the exact patient-access refusal at every checkpoint. Neither an organization nor a clinician and revision could be observed. Positive attestation comparisons are offline only. |
| OA3 · correction and repeat | Unsupported inference from version. The corrected text marker changed on the same assertion and repeated unchanged. The projected version stayed 1. There was no distinct predecessor and successor pair in that field. No code was inferred from free text. |
| OA3 · withdrawal and absence | Unsupported inference from version. Explicit entered-in-error was visible but the label remained 1 and could not identify the exact retired revisions. A missing resource never substitutes for a retraction. Exact synthetic target sets and absence cases are offline controls. |
| OA4 · separate losses | Supported for the measured decisions. The first request after verified revocation was denied. The unaffected patient's independent grant stayed usable. Ending a separate local link blocked use of an observation already held. |
| OA4 · incomplete observation | Both real runs reported missing provenance, retained the independent results and withheld completion. Offline faults covered transport, controller failure, interruption, unexpected output and unverified teardown. |
| OA4 · cleanup | Under the normal isolation settings, a separate interruption harness added only a checkpoint and pause in the in-memory worker after both grants and initial reads. The launcher propagated the interrupt, and an independent Docker query confirmed the namespace absent. This probe supplied no clinical evidence. The independent watchdog and retention probes also passed. |

### Blocking source behavior

All twelve direct Provenance reads in the six paired comparisons returned
HTTP 400 with the release's exact patient-scoped access refusal. The
[direct route](https://github.com/openemr/openemr/blob/0900a6230f1186322dd5c68cb807a58e9eca5aea/apis/routes/_rest_routes_fhir_r4_us_core_3_1_0.inc.php#L1279)
passes the patient binding. The
[shared reader](https://github.com/openemr/openemr/blob/0900a6230f1186322dd5c68cb807a58e9eca5aea/src/Services/FHIR/FhirServiceBase.php)
requires a declared patient access model that the
[Provenance service](https://github.com/openemr/openemr/blob/0900a6230f1186322dd5c68cb807a58e9eca5aea/src/Services/FHIR/FhirProvenanceService.php)
does not supply. Reject unrelated errors and malformed successes.
Do not infer missing authorship from denied access. A different release
or read scope would require separate review and an owner decision.

### Local review and rerun

The initial failing tests are at code 43e55fc. Follow-up tests at 14b47fc
distinguished generated title markers, the exact denial and incomplete
receipts. Local review of e521473 covered architecture, runtime cost, privacy,
tests, static quality, contracts, integrity, reliability and maintainability.
The red review checkpoint ec47233 had four failures and ten errors before
the fixes. Code 1586a04 now checks terminology and references in memory,
rejects duplicate members and non-boolean attestation, measures all three
intervals, bounds partial reports, suppresses diagnostics and streams the
verified archive into the payload. The tests also check the exact action
sequence, target ambiguity, cleanup predicate, label, removal and recheck.
A provenance failure no longer masks the four other clinical assertions.

On 1586a04 all 83 offline cases passed. With the verified archive, 87 of
88 passed, none skipped. Only test_disposable_source failed, as required
by the missing target. A separate CLI run returned 2 with no stderr
and the same verdicts. Across both runs baseline reads took 30–31 ms,
post-loss decisions 23–24 ms and local checks under one millisecond at
the reporting resolution. Both runs confirmed teardown.
These results do not establish exchange eligibility, a deployment latency
guarantee, or evidence about a live site.

The final inherited rerun on code 1586a04 passed all 201 cases (54 private,
39 Rust, 44 delivery, 19 protocol, 11 native, 34 administration) and both
launcher checks. All 15 identifiers and 17 tasks mapped, nine trace mutation
tests and both path tests passed. Naming, manifest, phase 1, prerequisites,
strict validation of the selected change and all three OpenSpec changes
passed. The local assembly references both components together. Hosted
verification, T017 admission and baseline 4.3 disposition remain open.
The local rerun does not close the failed instance gate or authorize
publication, QA changes or merge.

## Direct-read refusal and identity controls · 2026-12-15 entry

Rechecked [checkout authority](../../openspec/changes/assess-openemr-read-only/owner-ratification.md#remaining-006-checkout-authority)
and preserved all three 002 commits and 13 pending files. The three origin
main references still matched the approved baseline. Started with clean
006 assembly cdcdbe1, spec 8bdc589 and code 1586a04. Before testing verified
the explicit selection, constitution 1.0.0, prerequisites, five checklist
items, read-only analysis, ten core hashes, all 15 identifiers and 17 tasks.
Both gitlinks and tree digests, all 11 shape files, lock, mapping, six peer
heads, four links and both copies of each schema matched. Strict OpenSpec
passed on the selected change and on all three changes. Reverified the
release and runtime digests, 187 packages and 40 platform checks. The exact
source image and delivery preflights passed including loopback, no external
routes, fresh trust, bounded retention, independent expiry and removal.
The approved release, patient grant and direct-read paths stay fixed.

### Paired identity checks and explicit refusal

The inherited entry rerun passed 201 cases and both launcher checks.
Before implementation, the release run passed 81 of 92, with four assertion
failures and seven errors. The new checks found no local mismatch count,
an indistinct missing-control result for the actual denial and supported
identity even after an ambiguous reference. The existing completion gate
also failed. The missing comparison and receipt interfaces accounted for
the errors. A further offline check reproduced the missing reason code.
Tests were committed at 3c2a74e. Two additional failures at 979887e
covered a late contradictory patient result and a nonstandard reason type.

On a1d02a0 all 88 offline tests passed. With the verified archive enabled
93 of 94 passed with no skips or errors. The full qualification assertion
in `test_disposable_source` was the only failure. All six paired checkpoints
exercised the [identity checks](contracts/assessment.md#paired-identity-and-refusal-checks)
on real disposable responses. All 36 wrong bindings were rejected locally.
There were no requests for another patient's record.

Each of the twelve authorized direct reads of Provenance returned the
exact patient-access refusal. The aggregate records unproven provenance
with `patient-scope-denied`. This distinguishes a completed attempt from
an unavailable control. It cannot establish any source attestation. Both
positive and negative reference checks used only the original four patient
read permissions. The [8.6.0 scope reference](https://github.com/openemr/openemr/blob/0900a6230f1186322dd5c68cb807a58e9eca5aea/Documentation/api/AUTHORIZATION.md#L71-L95)
distinguishes reads from searches. The search example in the
[release guide](https://github.com/openemr/openemr/blob/0900a6230f1186322dd5c68cb807a58e9eca5aea/Documentation/api/FHIR_API.md#L1084-L1090)
does not demonstrate patient-authorized diagnosis provenance. No search,
release substitution or grant expansion was attempted.

A separate CLI run confirmed all 36 rejected bindings, the same eight
outcomes, zero targets, verified removal and exit 2 with empty stderr.
Across both runs the successful reads took 27–45 ms, post-revocation
requests took 22–24 ms and local decisions took less than 1 ms. The local
command used by the hosted offline workflow also passed with the opt-in
instance omitted. Hosted coverage was still unverified at this point.

Additional offline check, excluded from suite totals. Using the six records
per history from `test_history.Comparisons`, enumerate all 4,096 Boolean
masks over the twelve actor fields twice. Set true positions to
`Provenance.SCOPE_DENIED` and false positions first to missing and then to
one stable organization tuple. All 8,188 mixed sequences stopped. The four
uniform cases across the two runs gave the expected outcomes,
including the repeated all-refused case. This is classification evidence
only.

The [OpenSpec tasks](../../openspec/changes/assess-openemr-read-only/tasks.md)
remain open for 2.2, 3.1, 3.3 and 3.4. Neither the new reason nor the
synthetic pairing checks supply the required Provenance target. No admission,
baseline 4.3 disposition or live eligibility is inferred.

The final inherited rerun on a1d02a0 passed all 201 cases, comprising 54
private comparisons, 39 Rust cases, 44 delivery cases, 19 protocol cases,
11 native cases and 34 administration cases. Both launcher checks passed.
The local review of the new checks covered the direct-read response,
both subject and parent comparisons, a mismatch after revocation, rejected
receipt variants and the unchanged completion predicate. The previous
panel review applied to its recorded revision. No independent admission
has occurred on these revisions.

## Owner-approved negative assessment · 2026-12-15 entry

Brett Heap approved the [006 amendment](../../openspec/changes/assess-openemr-read-only/owner-ratification.md#006-amendment--negative-assessment-of-openemr-860).
The prior failed direct-evidence check remains part of the record. This rerun
will measure whether the complete experiment reproduces ineligibility.

Before the first test, verified the Linux placement, three origin main refs
and the preserved 002 inventory. Selected only 006 on assembly 9a6f06d, spec
1c5291a and code a1d02a0. Verified both component pins and digests, 11 shape
files, lock, mapping and all six private heads, four links and two schema
copies per peer. Recomputed the archive, release, runtime and dependency
checks including 187 packages and 40 platform requirements. Both isolation
preflights passed, including loopback, no external routes, fresh trust,
retention boundaries and independent watchdog removal. Checked constitution
1.0.0, ten shared hashes, five checklist items and prerequisites. After
updating the scope, decision, plan and task descriptions, completed
[read-only analysis](analysis.md#amendment-analysis--2026-12-15) and strict
OpenSpec validation for the selected change and all three changes.

## Verified negative assessment of 8.6.0

**OpenEMR 8.6.0 is ineligible as a trusted clinical source on the tested
patient-authorized interface.** This completes the amended assessment only.
The [owner decision](../../openspec/changes/assess-openemr-read-only/owner-ratification.md#006-amendment--negative-assessment-of-openemr-860)
keeps every clinical evidence requirement in force.

### Tests and observations on 2026-12-15

After the entry checks, the 201 inherited cases and both launcher checks
passed. With the amended specification at 92d6619, the first run of the new
tests against a1d02a0 ran 103 cases with three failures and seven errors.
The earlier reporter lacked the separate outcome and subject counts and
accepted a denial label alone. Two additional focused cases reproduced
acceptance of a duplicate verdict and a numeric cleanup receipt. All failing
tests were committed in 53f946c before the implementation in 2c0b268.

On 2c0b268 all 99 offline cases passed. Enabling the verified release ran
105 tests with zero failures, errors or skips. A separate installation
through the [command line](quickstart.md#disposable-source-procedure)
independently reproduced the same outcome and exited 0. Both runs verified
cleanup, reported `assessment_complete=true`, `disposition=ineligible`,
`clinical_eligible=false` and `report.complete=false`. Exit 0 means the
controlled negative finding was reproduced. It carries no clinical authority.

| Requirement | Result on both disposable installations |
| --- | --- |
| OA1 | Two distinct, authorized histories. All 36 mismatched bindings rejected locally. Six exact patient-scope refusals per patient. Zero readable Provenance targets. |
| OA2 | Constant fields failed to distinguish signing and explicit confirmation. Provenance remained unproven with reason `patient-scope-denied`. No clinician or revision was inferred. |
| OA3 | Correction, repeated read and withdrawal were exercised with an unchanged control. Constant labels established neither succession nor the withdrawal set. |
| OA4 | The first decision after source withdrawal and the separate link check both denied use. The other patient retained access. No clinical event was published. |

The successful pre-withdrawal reads took 44–54 ms. The first post-withdrawal
decisions took 26–30 ms. Both local link decisions took less than one
millisecond at the measured resolution. These observations are local to the
fixtures. No deployment timing guarantee follows.

Explicit revision-bound clinical attestation was never observed. Positive
classifier controls, alternate response patterns and ambiguous or missing
predecessors remain offline evidence. A separate offline sweep varied the
two refusal counts independently from 0 through 12 with all other controls
fixed. Of 169 pairs, 168 were rejected and only six per subject reproduced
the negative outcome. No patient-scoped target was supplied by those checks.

### Local review and validation of the amendment

A separate interruption after both subjects authenticated propagated the
cancellation and removed the disposable instance. Local review checked
the typed refusal counters, receipt fields, rejection of duplicate keys,
cleanup and the distinction between assessment and direct evidence. The
clinical predicate, history comparison, fixture controller, router and
shared clinical contracts match the pre-amendment revision byte for byte.
The earlier panel review covered its recorded revision only.

The final rerun on 2c0b268 passed 201 inherited cases across 54 private
comparisons, 39 Rust cases, 44 delivery cases, 19 protocol cases, 11 native
cases and 34 administration cases. Both launcher checks passed separately.
The 105 assessment cases bring the total to 306. Trace validation covered
all 15 identifiers, 17 tasks and four stories. Nine trace tests, two path
tests, naming, manifest, Phase 1 and prerequisite checks passed. Strict
OpenSpec passed for the selected change and for all three changes.

[OpenSpec 2.2 and 3.1](../../openspec/changes/assess-openemr-read-only/tasks.md)
are complete under the amendment. T016 and OpenSpec 3.3 still require hosted
verification of the paired revisions. T017, OpenSpec 3.4 and baseline 4.3
await independent admission and explicit baseline disposition. No publication,
clinical use, QA change, merge or archive is authorized by this result.

## Publication review · 2026-12-15 entry

Brett Heap approved publication of all three 006 PRs for hosted checks,
leaving admission, QA, merge and hosted Codex review requests on hold.
Before testing, confirmed the three unchanged main revisions and verified
the checkout inventory. Selected the matching 006 branches at assembly
a33e76c, specification a37ce36 and code 2c0b268. Both pin pairs, 11 shape
files, all peer heads, links, schemas, lock and mapping matched. Rechecked
constitution 1.0.0, the ten core hashes, OpenSpec context, Spec Kit
prerequisites, all five checklist items, 15 identifiers and 17 tasks.
Strict OpenSpec passed for the change and all three changes. Verified the
release, 187 dependencies, 40 platform requirements, image and package
inventory. The assessment and delivery preflights verified loopback,
blocked egress, fresh trust, expiry boundaries, watchdog termination and
removal of abandoned state.

### Local panel review and regressions

The local pre-PR panel examined the three 006 revisions above against their
verified main bases. The review covered boundaries, clinical integrity,
performance, privacy, test coverage, static quality, API behavior, reliability
and maintainability. This was a local review, outside T017.

After the 201-case baseline and both launcher checks passed, the tests in
18bd58d reproduced three incorrect acceptances. The offline observer allowed
an assertion target without the expected encounter. Both HTTP layers accepted
an incomplete response with a parseable body. Six subcases needed the new
encounter argument and four initial-read subcases surfaced exceptions without
bounded reasons. These were observed before the fixes in be9b121.

A simulated two-millisecond baseline broke the old interrupted-read test.
The corrected test supplies a deterministic clock and checks that the actual
elapsed value survives. Omitting the clinical-row check in memory left the
old generic-verdict test green. The new test starts with a complete control,
then detects the omission independently for each of the five capabilities.
The observer cases now vary the patient, encounter, resource kind and revision
individually. A partial response receives no refusal credit. Initial identity
and transport failures retain distinct reasons with no observations or clocks.

The reproduction instructions now export the release path for both commands.
Two older timing summaries are consolidated into ranges. Checks for both
documentation conditions failed before editing and passed afterward.

### Reproduction on be9b121

All 103 offline cases passed. With the verified archive selected, 109 cases
passed with no skips, including the six installation cases. The separate CLI
run exited 0 with no diagnostic output. Both installations confirmed the
ineligible outcome, 36 rejected local bindings, six refusals per patient,
no Provenance targets, an incomplete direct evidence report and verified
cleanup. Successful reads took 61–66 ms, post-loss decisions took 40–48 ms
and local denials took less than 1 ms. The direct evidence, exact attestation,
lineage and paired comparison predicates were unchanged.

The full inherited rerun also passed on be9b121. The 54 private comparisons,
39 Rust, 44 delivery, 19 protocol, 11 native and 34 administration cases
give 201 inherited and 310 total cases. Both launcher checks passed
separately. The trace and path test suites, strict validation of the
selected change and all three changes, and Spec Kit prerequisites passed.

### Observer boundary

A separate disposable exercise instrumented the Python observation interval
in memory. An audit hook counted socket connections, opens under the source
and data directories or database socket, and subprocess launches by category
only. The first probe compared the argument list to a tuple and stopped
without a usable result. After correcting that comparison, a fresh run
observed 67 connections to the TLS front, 67 to its loopback backend and
the five expected PHP controller transitions. It observed no other
connections or subprocesses and no direct source or database file opens
by the observer. The same negative outcome and teardown were verified.

The reader receives its binding and scoped HTTP transport. The synthetic
controller invokes the release services separately. Both operate under the
same unprivileged OS identity inside the disposable environment. The
measurement verifies the observed paths and provides no guarantee of OS
isolation between these roles. Neither the instrumentation nor the
controller can supply a missing patient-authorized target.

## T016 · Hosted validation of the published revisions

Brett Heap authorized the three 006 pull requests for hosted checks. All
three target main and remain open. The initial paired assembly changes
both gitlinks, commit pins and tree digests in one commit. GitHub's tree
identifiers and all 74 code entries, 112 specification entries and 42
assembly entries matched the local revisions.

| PR | Verified revision | Project workflow |
| --- | --- | --- |
| [openHealthHub-spec #7](https://github.com/opensoft/openHealthHub-spec/pull/7) | [8d9a4ca757fd](https://github.com/opensoft/openHealthHub-spec/commit/8d9a4ca757fd1c6609ce03be109c8e0c2bdfa98b) | [OpenSpec and traceability](https://github.com/opensoft/openHealthHub-spec/actions/runs/49582069241/attempts/1) |
| [openHealthHub-code #5](https://github.com/opensoft/openHealthHub-code/pull/5) | [be9b121d95ba](https://github.com/opensoft/openHealthHub-code/commit/be9b121d95ba19107dd6e9217e97ef7eee6df01f) | [Preflight, delivery, exchange and Rust](https://github.com/opensoft/openHealthHub-code/actions/runs/49582070961/attempts/1) |
| [openHealthHub #7](https://github.com/opensoft/openHealthHub/pull/7) | [d1d14441b067](https://github.com/opensoft/openHealthHub/commit/d1d14441b06752e95d3bdfeb10b4264fc4e9920c) | [Private fetch and pin checks](https://github.com/opensoft/openHealthHub/actions/runs/49582113832/attempts/1) |

All project workflows passed. The specification job covered 15 identifiers,
17 tasks, four stories, nine trace tests and strict validation of all three
OpenSpec changes. The assembly used the approved read-only GitHub App.
The log confirmed both private checkout commits, both matching gitlinks,
two recomputed tree digests and 11 pinned shape files. The skip path did
not run.

The code run passed independent isolation and abandoned-run cleanup before
the acceptance jobs. Its logs show 103 offline assessment cases, 39 Rust,
44 delivery, 19 exchange and 34 administration cases. The GNU timeout
check and the two launcher checks also passed. The installation class was
skipped as designed. The six installation cases, 54 private comparisons
and 11 native cases depend on the separately verified local inputs.

SonarCloud cancelled all three analyses. Its [code summary](https://github.com/opensoft/openHealthHub-code/pull/5#issuecomment-7740961088)
reports failure without a cancellation reason. The code check returned
50 annotations, including 22 at failure level and 28 warnings. No analysis
is treated as a pass. Sourcery skipped all three private repositories on
its public-only plan. Neither limitation has been accepted for 006.

This records the runs on the revisions above. Revalidate the specification
and assembly after committing this evidence. No hosted Codex review was
requested. T017 and baseline 4.3 require separate decisions. The clinical
exclusion remains in force. No QA change, merge or archive.

## 006 review follow-up · 2026-12-15 entry

Before testing, confirmed all three main revisions, 002 inventory and
published heads. Selected 006 at assembly 61ae555, code be9b121 and
specification d2d55d0. The 12 scope and implementation artifacts, constitution,
ten core hashes, five checklist items, explicit prerequisites, all 15 identifiers
and all 17 task mappings checked out. Strict OpenSpec passed for this change
and all three changes. Recomputed both pins and tree digests, 11 shape hashes,
six private heads, four gitlinks, schemas and copies, lock, mapping, release,
187 dependencies, 40 platform requirements and image inventory. Both isolation
preflights passed, including loopback, blocked egress, new trust, retention
limits, normal cleanup and watchdog removal after forced expiry. T017 is
still open. The review work falls under OA4 and T011–T015.

### Local review of all three PRs

Reviewed [specification #7](https://github.com/opensoft/openHealthHub-spec/pull/7),
[code #5](https://github.com/opensoft/openHealthHub-code/pull/5) and
[assembly #7](https://github.com/opensoft/openHealthHub/pull/7) locally
against their respective main revisions. The PR panel covered architecture,
resource use, privacy, test coverage, static quality, contracts, data
integrity, reliability and maintainability. It examined the changed Python
and PHP paths, acceptance tests, OpenSpec and Spec Kit records, workflow
coverage and both component pins. There were no unresolved hosted threads
on the original heads.

The already requested hosted reviews reported no major findings on
[specification d2d55d0](https://github.com/opensoft/openHealthHub-spec/pull/7#issuecomment-7741387850),
[code be9b121](https://github.com/opensoft/openHealthHub-code/pull/5#issuecomment-7741396134)
and [assembly 61ae555](https://github.com/opensoft/openHealthHub/pull/7#issuecomment-7741381411).
Those receipts apply only to those commits. The follow-up review is local.
No hosted review or automated check supplies admission.

### Review findings and tests first

After all 201 inherited cases and both launcher checks passed, 40189a8
reproduced a conflicting grant reported as a missing control and an
operator exit converted into a controller refusal. The private-storage and
observer tests also lacked their implementation. An independent disposable
launch confirmed that the worker used the shared temporary root directly.
The two assessment-image preflight tests in 2ad6eac then failed because
the command was absent.

Implementation f609bf9 preserves ambiguous identity with zero history or
clock credit and propagates operator exits. A failed fixture still ends
the affected exercise. The launcher uses a fresh owner-only working
directory under the private volatile mount. The [preflight command](quickstart.md#assessment-image-preflight)
and [observer measurement](contracts/assessment.md#observer-check) are
now reproducible from the repository. On follow-up, both controller-file
cases in d4dc94d failed. Revision 838e4f7 added those paths to the
measurement. All four observer tests passed. The local recheck found no
remaining issue with those corrections.

The review also identified exception assertions that could pass on
fixture construction. A local syntax-tree check counted 16 such assertions
on be9b121. The revised tests each isolate the operation under test.
Report assembly and HTTP request preparation were split into smaller
functions. A local comparison of 1,745 complete, partial and altered
receipt variants found identical classifications before and after the
reporting refactor. The image, release, clinical eligibility decision,
patient scopes and peer contracts did not change.

### Local validation after review

The final 838e4f7 release run passed 120 cases with zero skips, comprising
114 offline tests and six installation tests. The separate CLI reproduced
the ineligible outcome and exited 0. Both installations denied all 12
Provenance reads, rejected all 36 mismatched local bindings, supplied zero
targets and removed the disposable worker. The successful reads took
48–53 ms, the next requests after grant loss took 32–45 ms and local
denials took less than one millisecond. No clinical authority resulted.

The inherited rerun passed 54 private comparisons, 39 Rust cases, 44 delivery
cases, 19 exchange cases, 11 native and 34 administration cases, plus both
separate launcher checks. The final observer-file extension touched only
the assessment and its tests. Total local runtime qualification was 321
cases. The assessment-image preflight independently verified expiry at
137, normal exit at 0 and removal of both namespaces. No worker remained.

Recheck the project workflows on the updated heads. The T016 record
above identifies the original published revisions. SonarCloud and Sourcery
limitations remain open for this feature. T017 and explicit baseline 4.3
disposition remain pending. No deployment, merge or archive is authorized.

## Follow-up to SonarCloud annotations · 2026-12-15

Brett Heap chose option C in the project conversation. Address the nine
annotations and repeat local review before admission. This grants no
exception for third-party checks. T017 and baseline 4.3 remain open.

### Inputs before regression testing

Started from assembly 0d86883, specification 4b693bd and code 838e4f7
on the three matching 006 branches. Checked the explicit feature selection,
five checklist items, ten core files, 12 planning and OpenSpec artifacts,
15 requirement and outcome identifiers and 17 task mappings. Strict
validation passed for the assessment and all three changes. Both gitlinks,
both tree digests, 11 shape files, six peer heads, four peer gitlinks,
both schemas and their copies, lock and mapping matched. The pinned
8.6.0 release, 187 production packages, 40 platform checks and dependency
image inventory matched the [original inputs](#entry-order-on-2026-12-14). Both preflights
passed before the inherited suite. They verified blocked egress, fresh
trust, retention clocks, normal cleanup and independent watchdog removal.

### Baseline and regression evidence

The inherited run passed 54 private cases, 39 locked Rust cases and 44
delivery cases plus both launcher checks. The first combined exchange
run reported three administration failures and a Docker status timeout.
An isolated retry reported four protocol failures before the 300-second
watchdog expired. Host I/O pressure was elevated. The cause of those
failures is unconfirmed. Verified that no worker remained. With the same
code, limits and private inputs after I/O pressure subsided, 19 protocol,
11 native and 34 administration tests passed in one run. The inherited
total was 201 before the new tests.

The [previous code revision](https://github.com/opensoft/openHealthHub-code/commit/838e4f70acad350a38b1cfded995aa96f01d5568)
had three failure-level annotations and six warnings. In 795b02f nine
of ten checks added to `code/assessment/test_launcher.py` were red. Three cases reached hashing through an
alternate path, parent traversal or redirected parent directory. The leaf
symlink check already passed. Other failures exposed deferred callbacks
sharing the last loop values, the missing keyword logging form, the
missing separate initial-failure validator and three dependency recipe
checks. The original callbacks ran synchronously. The deferred test is
a regression control. After adjusting the callback mocks in 08e4bae
to cover capture as well as invocation, the old code still failed.

Revision b2735f7 restricted archive selection to the [verified release
location](quickstart.md#disposable-source-procedure), bound each probe
and its cleanup at creation, documented silent logging and separated
early failure validation from general receipt handling. The recipe now
uses only the base digest, sorts the same 18 explicit packages and removes
apt lists in the installation layer. A separate candidate build with
empty context produced image
`sha256:1d5aa084b667734117b4befdc6d78e3326665641b83cd70f5451c85013014f69`.
The 229-package digest matched. The configured user was `nobody` and
apt lists were empty. The candidate did not replace the reviewed image.
All 130 release-enabled cases passed before follow-up corrections.

### Follow-up local review

Local reviewers identified a leaked descriptor when the archive name
was a directory and acceptance of surplus command-line arguments,
including a trailing preflight flag. The new tests in c41ca69 observed
three retained descriptors after three refusals and archive access for
both surplus argument cases. Revision 68cca60 assigns descriptor
ownership at open and accepts exactly one argument. Both regressions
passed. The revised launcher also passed independent expiry, normal
exit and removal on the pinned image. No authority, scope, release,
clinical disposition, exchange protocol or running site changed.

### Option C qualification

On [68cca60](https://github.com/opensoft/openHealthHub-code/commit/68cca6064e9b44efd79aab58589c07e4c5d54ec9)
the [release procedure](quickstart.md#disposable-source-procedure) passed
132 assessment cases with no skips. The 126 offline cases include 12 new
launcher and recipe tests. Six installation tests require the pinned
source. The separate CLI also exited 0 without diagnostic output. Both
installations rejected all 36 invalid local bindings, refused 12 patient
Provenance reads and yielded zero readable targets. Valid reads took
43–60 ms. Denials after permission loss took 28–33 ms. Local link
decisions took less than one millisecond. Cleanup left no worker.
The assessment was complete and the direct clinical evidence remained
incomplete. OpenEMR 8.6.0 remains ineligible on this interface.

The final sequential rerun of [the 005 procedure](../005-exchange-administration/quickstart.md)
passed 54 private comparisons, 39 Rust tests, 44 delivery tests, 19 protocol
tests, 11 native comparisons and 34 administration tests. Together with
the assessment cases this is 333 local runtime cases, plus both launcher
checks. The local recheck of the changed implementation found no outstanding
functional issue. Review of these changes was local. Earlier hosted Codex
receipts apply only to the revisions they identify.

The reporting refactor returned identical results or identical exception
types and messages for 2,001 comparisons with 838e4f7. The inputs covered
complete, partial and interrupted receipts and variations with missing
or incorrectly typed values. This was an additional local comparison.

The [code workflow](https://github.com/opensoft/openHealthHub-code/actions/runs/49599273841)
passed. Hosted offline discovery ran 126 cases and skipped the opt-in
installation class. The [previous SonarCloud check](https://github.com/opensoft/openHealthHub-code/runs/152710199617)
had nine annotations. The [new code check](https://github.com/opensoft/openHealthHub-code/runs/152738103416)
reported zero. Both were cancelled. The service provided no passing
analysis or cause through GitHub. Sourcery skipped the private repository.
The specification and assembly workflows subsequently passed on the
[reviewed revisions](../../openspec/changes/assess-openemr-read-only/006-admission.md#reviewed-revisions).
The assembly fetched both private components and verified both pins.

## T017 admission and baseline closure

On 2026-12-15 Brett Heap [admitted 006 and closed baseline 4.3](../../openspec/changes/assess-openemr-read-only/006-admission.md).
He accepted the SonarCloud cancellations and Sourcery skips for this
feature only. Earlier pending entries record the state at each review.
The tested interface remains ineligible. No QA change, live use, archive
or merge is authorized.

The admission rerun on 2026-12-15 kept the reviewed code at `68cca606`.
Before testing, the [entry procedure](quickstart.md) rechecked both pins,
the peer commits and contracts, the release and runtime inventories,
Spec Kit selection and traceability, strict OpenSpec validation and both
isolation preflights. Independent expiry and normal teardown passed.

All 201 inherited cases and both launcher checks passed. The release run
passed 126 offline and six installation cases with zero skips, for 333
local runtime cases in total. A separate CLI run exited 0 with no
diagnostics. Each installation rejected 36 invalid bindings and returned
12 precise Provenance refusals and zero targets. Valid reads took 39–40 ms,
source denials 24–25 ms and local link denials less than one millisecond.
Both installations reproduced the ineligible outcome with incomplete
clinical evidence and verified cleanup. No assessment worker remained.

A [fresh hosted code run](https://github.com/opensoft/openHealthHub-code/actions/runs/49603835237)
passed preflight, Rust, delivery and exchange. Hosted discovery ran the
126 offline assessment tests and skipped the installation class. Private
peer and release-backed evidence came from the local run.
