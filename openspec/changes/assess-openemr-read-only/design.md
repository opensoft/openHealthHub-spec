# Read-only OpenEMR assessment design

## Context

[Decision A](owner-ratification.md) opens [baseline 4.3](../define-exchange-baseline/tasks.md).
The [exchange profile](../../../contracts/v1/README.md) requires fresh,
authorized, version-specific evidence. A resource listing cannot establish
those properties. See the [proposal](proposal.md) and [OA1–OA4](specs/openemr-read-assessment/spec.md).

## Goals / Non-Goals

Use the released application and an independent, read-only observer to
determine where the public read surface preserves or loses information.
The assessor has no exchange credentials, outbound event sink, live site,
native mapping, patient matching function or clinical decision role.
A later connector or site pilot requires its own proposal and owner decision.

## Decisions

### Reproducible source

Use the [8.6.0 release](https://github.com/openemr/openemr/releases/tag/v8_6_0)
at [0900a6230f1186322dd5c68cb807a58e9eca5aea](https://github.com/openemr/openemr/tree/0900a6230f1186322dd5c68cb807a58e9eca5aea).
GitHub lists SHA-256
`ffc403fa9e3df16fd2fc5e24d6064d89ddc2fa7970113d06974556c9f6f17eb8`
for the release asset `openemr-8.6.0.tar.gz`. Check its bytes before use,
pin runtime dependencies and verify the installed version. A moving tag or
hosted demo would make an unexplained change indistinguishable from a
capability difference. Record the exact configuration with the result.
See the [input review](input-review.md) for source observations and the
controls needed to distinguish defaults from clinical decisions.

Prepare dependencies separately. At execution use loopback only, no
published ports, shared database, host data mounts or external egress.
Use generated trust for the local service, a private database socket and
volatile working storage. Require independent expiry and cleanup even if
the launcher stops. Bound raw material and evidence as in OA4. Keep only
aggregate, redacted observations including relative timing and reason codes.

### Separate test control from what a reader can see

Use the disposable source's own workflow for the synthetic fixture history.
A separate controller knows which patient, encounter and assertion changed
and whether signing, correction, withdrawal or permission loss succeeded.
No production data, imported site database or real identity participates.
If a transition cannot be staged, record the gap. Never fabricate a source
response or promote a unit fixture to an instance result.

The observer receives only its test binding and patient-scoped read access.
Check the issuer, current link, resource references and audience on every
observation. Use the minimum documented [read scopes](https://github.com/openemr/openemr/blob/0900a6230f1186322dd5c68cb807a58e9eca5aea/Documentation/api/AUTHORIZATION.md)
for Patient, Encounter, Condition and Provenance. Restrict reads to the
pinned issuer. No clinical writes, broad searches or exports. Direct database
inspection by the observer would bypass the interface being assessed.

### Compare evidence against independent controls

The [encounter projection](https://github.com/openemr/openemr/blob/0900a6230f1186322dd5c68cb807a58e9eca5aea/src/Services/FHIR/FhirEncounterService.php#L125-L145)
assigns version 1 and a finished status. Compare an unsigned visit and its
signed successor with the same identifiers. Evaluate explicit confirmation
and provenance independently. An attribution needs to target the exact
source assertion version. A search timestamp cannot establish ancestry.

Use two subjects, a control encounter unaffected by the change, a correction,
a repeat read and an explicit withdrawal. Compare only the scoped identifiers
and evidence needed for each determination in memory. Changed snapshots alone
cannot distinguish replacement from a second assertion. Check the precise
withdrawal set and distinguish it from temporary read failure.

Measure source access on a valid read and the first read following confirmed
permission loss. Separately end a local binding between read and evaluation.
Record the relative time and decisions for each. A delayed or unavailable
source decision cannot extend exchange authority.

### Interpret results

| Result | Evidence required |
| --- | --- |
| Supported | A real, authorized observation distinguishes the intended state and agrees with its independent positive and negative controls. |
| Unsupported | A controlled comparison rules out a specific inference for the observed release and interface. State that limit explicitly. |
| Unproven | Evidence is incomplete, ambiguous, unavailable or indirect. Name what is missing. |

Report source and subject binding, finality, confirmation, provenance,
correction, withdrawal and revocation separately. No classification issues
a grant or authorizes publication. Distinguish incomplete execution from
completed experiments with negative findings.

### Owner-approved negative determination

The [amendment](owner-ratification.md#006-amendment--negative-assessment-of-openemr-860)
applies only to the pinned 8.6.0 archive and the existing direct reads.
The observer counts exact refused responses separately on each history.
The host validates six per patient together with the other OA1–OA4 controls
and verifies teardown before reporting the determination. The completed
experiment establishes that this interface cannot supply the evidence
required for admission. It does not establish whether anyone signed a
clinical record. A changed response or release requires fresh review.

Keep the direct evidence predicate independent. An unproven capability
cannot satisfy it. Never turn a negative assessment into a source grant,
an authorization decision for an exchange or a trusted event.

### Impact and template review

This changes the result of the isolated 006 assessment and its CLI exit
contract. The source remains disconnected. The Rust exchange, Frappe app,
schemas, peer pins, routing, QA and production configuration are unaffected.
There is no constitution amendment. Principles I–V continue to apply.
The ten shared Spec Kit files and the project overrides remain suitable
without modification. Independent review, hosted verification and admission
remain separate gates.

## Risks / Trade-offs

- A false positive could arise from a default status or shared identifier.
  Include a control with identical labels and different clinical state.
- A source version may omit history. Preserve that limitation. Never derive
  a revision sequence from polling order.
- A failed fixture or network outage can resemble revocation. Require a
  confirmed transition, prior success and an unaffected authorized control.

## Migration Plan

No migration. Start with fresh isolated state and leave the direct pair
and existing hub routes unchanged. Destroy the disposable environment on
success or failure. Stop qualification if isolation or cleanup fails.
