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
