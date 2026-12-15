# Read and reporting contract

The controller prepares two synthetic patients in one disposable release. It records
which source actions succeeded. Only the observer consumes patient-level Patient,
Encounter, Condition and Provenance reads. Accept the exact issuer and audience,
current link and scope, and scoped references only. Require loopback TLS with
run-specific trust. Deny changes of authority on both sides of the read.
No shared database access for the observer, write scope, export or exchange sink.

| Capability | Minimum distinguishing evidence | Counterexample or missing control |
| --- | --- | --- |
| Identity | Distinct authorized subjects and scoped references | Any ambiguity stops use |
| Finality | Verified signature specific to the signed visit and revision | Constant status cannot distinguish the states |
| Confirmation | Explicit clinician action on that assertion revision | Default confirmation confers no credit |
| Provenance | Exact clinician and target revision | Generic authorship is insufficient |
| Correction | Known predecessor and different successor, repeat unchanged | A timestamp supplies no predecessor |
| Withdrawal | Explicit retraction of the exact expected set | Search absence supplies no targets |
| Source permission | First post-loss denial after success with unaffected control | Transport loss supplies no denial |
| Local link | Fresh denial between read and use | A cached grant cannot extend authority |

Report only fixed aggregate controls and counts, enumerated capabilities,
verdicts, reason codes and bounded relative times in milliseconds. A completed
assessment requires all source exercises and verified cleanup. Never echo raw
errors. Discard all raw materials at teardown, always within 24 hours. Do not
persist per-run reports. Redacted audit output expires within 30 days. Commit reproducible procedures and aggregate conclusions only.

## T006 · Patient consent in the disposable release

The controller uses the source's portal enrollment service for two generated
patients. A fresh browser context presents each patient's own login and the
source's consent form. Decline once and require a state-matched denial with
no code. In separate contexts, approve exactly the four patient reads with
PKCE. Each approval must return to the fixed loopback callback with the
matching state. Each code is exchanged once. A successful registration,
redirect or login cannot establish consent by itself.

Only the generated patient's own access token may accompany a read. The
reader checks the returned patient context against its independent fixture
binding and checks scope and expiry. Its resource client carries no browser
cookies. Restrict each patient to the known Patient, Encounter, Condition and
Condition-specific Provenance resource paths. Validate the resource type,
identifier, subject, encounter and any target. Reject duplicate JSON members
and contradictory reference types. Compare
the current binding again after the read and before use. An ended link refuses
the held observation even when source permission may still exist. Keep patient
denial, local link termination and source revocation distinct.

The [8.6.0 response formatter](https://github.com/openemr/openemr/blob/0900a6230f1186322dd5c68cb807a58e9eca5aea/src/Common/Auth/OpenIDConnect/OEIdTokenResponse.php)
omits API labels in the response scope field and the
[scope repository](https://github.com/openemr/openemr/blob/0900a6230f1186322dd5c68cb807a58e9eca5aea/src/Common/Auth/OpenIDConnect/Repositories/ScopeRepository.php)
can include the nonce marker. Neither variation changes the required patient
read scopes. Reject wider, missing or unrecognized privileges. Discard credentials,
form data and responses in the disposable run. Only closed aggregate fields
may leave it.

## T008–T013 · Clinical controls and loss measurements

The isolated controller authenticates the generated installation user, checks
the source issue, signing and administration permissions and uses the release
services. It selects the sole synthetic facility as the primary organization.
Create an unsigned encounter and linked diagnosis without verification for
each patient. Keep the second history unchanged. For the first, sign the
encounter, explicitly confirm the diagnosis, correct it, repeat the read
without a source action and finally set the correction to entered-in-error.
Read back each action and verify signature ownership, signature integrity and
the unchanged source control. The signing act and explicit diagnosis decision
are separate synthetic actions. Neither establishes a real clinician identity.

At each of six checkpoints, compare both patients' authorized Encounter,
Condition and Provenance results. Keep fixture title markers distinct from
coded clinical facts. Verify the confirmation terminology system. An
unversioned target can contribute only to a negative comparison. Require
stable organization references for that comparison. Do not treat source
refusal as generic authorship or as evidence that an assertion was withdrawn.
A missing target prevents complete direct evidence. Keep the separate version-specific
observer strict.

Measure the following intervals with the monotonic clock, in whole milliseconds.

* **baseline** covers a successful scoped read immediately before source revocation.
* **permission** covers the first decision request after the controller verifies
  that the source removed the selected grant and retained the other grant.
  Discard any returned content and end that reader. The other patient must
  remain readable.
* **link** covers ending an independent local binding and checking it again
  before using the held observation. The other binding remains valid.

These are local request or decision durations. They do not bound revocation
propagation in any deployment. An incomplete observation carries no inferred
duration or credit for that decision. A controller or transport failure may
retain earlier verified aggregate controls. A failed cleanup suppresses the
report entirely. A controller process returning failure leaves the
exercise incomplete. An operator exit propagates and triggers teardown.

## Observer check

Each worker uses a new owner-only directory in volatile storage for the
archive, transient controller files, private database, sessions and trust.
Inside the worker, a Python audit hook operates from the start of the
observation through its last decision. It counts connections to the fixed
TLS front and its loopback backend. It requires the five controller actions
in order (sign, confirm, correct, withdraw and revoke) on a completed run.
An unexpected connection, process launch or direct Python open under the
source, database or controller paths invalidates the observation. A stopped run earns
no credit for any unexecuted step. No raw event, address, file or argument
is included in the report.

The hook measures Python events during this interval. It cannot establish
OS isolation between roles, inspect native code or substitute for the
independent image preflight. The observer and controller run under the
same unprivileged OS account. Follow the [reproduction procedure](../quickstart.md#assessment-image-preflight).

## Complete reads and initial failures

Both the loopback server and client must receive the complete declared
response before accepting any result. A short body is a transport failure,
even when its contents parse. A grant naming another patient or any
other initial identity contradiction reports
`ambiguous`. An initial transport failure reports `transport`. Neither
earns evidence, a history count or a duration. For the offline versioned
observer, require the expected encounter independently of the Condition
target and verify the subject, encounter and revision before reading
Provenance.

## Paired identity and refusal checks

At each checkpoint, use the authorized Encounter and Condition already
returned to the observer. Check the Encounter against the other subject,
the Condition against the other subject, and the Condition against the
other encounter while keeping its own subject. These are local reference
comparisons only. Both bindings must be current. Always use the original
subject and path on the wire. Require all 36 rejections across six pairs.
If a subject or encounter reference contradicts the binding, discard the
earlier results and clocks and report ambiguous identity.

Keep the report vocabulary closed. The code `patient-scope-denied` is
exclusive to unproven provenance. Require the precise access refusal on
all twelve authorized attempts before using this code. A missing response,
a different error or a mixture of readable and refused targets cannot
satisfy that comparison. Never infer that the clinician failed to attest.
No refusal supplies a target, and the direct evidence check still requires
the actual patient-authorized evidence.

## Negative assessment of 8.6.0

Only the independently pinned release digest in the [approved design](../../../openspec/changes/assess-openemr-read-only/design.md)
is covered. A run reproduces the decision after verified cleanup when
both authenticated histories have exactly six verified patient-scope
refusals each, no readable target, 36 rejected pairings, all four
controlled clinical counterexamples, both denials, an unaffected grant
and the three bounded measured intervals. Retain counts only. A count
cannot substitute for the six-step comparison or the exact refusal reason.

| Field | Verified negative assessment | Other or incomplete run |
| --- | --- | --- |
| `assessment_complete` | true | false |
| `disposition` | ineligible | inconclusive |
| `clinical_eligible` | false | false |
| `report.complete` | false, because no target was read | Original direct evidence check |
| `provenance_refusals` | 12 after verifying six per patient | Omit unless both counts and the full paired comparison are verified |
| Provenance | unproven, patient-scope-denied | Only the actual observation may be credited |

Exit 0 only for a verified negative assessment. Exit 2 for a reportable
inconclusive result. Invalid inputs, malformed receipts and failed cleanup
fail without a qualifying report. Never accept a verdict supplied by the
worker. A different release, mixed evidence or a positive read cannot
reverse the owner's decision. No result admits an exchange source.
