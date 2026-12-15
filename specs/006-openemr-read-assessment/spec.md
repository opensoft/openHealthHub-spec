# Feature 006 · Assess OpenEMR read-only

**Branch** `006-openemr-read-assessment` · Created 2026-12-14 · Negative assessment complete · [Admitted 2026-12-15](../../openspec/changes/assess-openemr-read-only/006-admission.md)

[Decision A](../../openspec/changes/assess-openemr-read-only/owner-ratification.md)
authorizes the [OA1–OA4 assessment](../../openspec/changes/assess-openemr-read-only/specs/openemr-read-assessment/spec.md).
A reviewer needs to distinguish what a patient-authorized read actually establishes
before considering a second source. The outcome grants no clinical authority.

The [2026-12-15 amendment](../../openspec/changes/assess-openemr-read-only/owner-ratification.md#006-amendment--negative-assessment-of-openemr-860)
records OpenEMR 8.6.0 as ineligible for trusted clinical use on the tested
interface. A completed negative assessment leaves the clinical evidence
incomplete. The result cannot authorize use of any source.

## User scenarios and testing

### User Story 1 — Identify the source and subject (P1)

A reviewer must know whose evidence is being observed. A mistaken binding invalidates
every later comparison. Independently read two generated histories with separate grants.

1. Given two current bindings, when each granted subject is read, then every reference belongs to its intended source and subject.
2. Given a changed release, audience, patient, link or privilege, when a read is attempted, then the reviewer receives no qualifying result.

### User Story 2 — Evaluate finality and confirmation (P2)

An assessor needs to distinguish visible records from clinical decisions. Compare the same
visit across signing and compare two diagnoses with different verification controls.

1. Given identical completion labels across signing, when compared, then the label cannot prove signing.
2. Given a default confirmation or generic attribution, when evaluated, then neither proves a clinician confirmed that revision.
3. Given distinguishable attestation, when all controls agree, then credit only the exact claim demonstrated.

### User Story 3 — Reconstruct changes (P2)

An assessor needs to tell a correction from a second assertion and a withdrawal from
temporary absence. Independently compare a controlled history with an unaffected visit.

1. Given a correction, repeat read and explicit withdrawal, when the sequence is compared, then require the exact earlier and replacement revisions and withdrawn set. Repetition adds no change.
2. Given a later snapshot, inactive status, missing item or inaccessible history, when no independent transition is visible, then infer neither replacement nor withdrawal.

### User Story 4 — End authority and report gaps (P1)

A reviewer must be able to stop use immediately and understand incomplete results.
Independently end permission and the local binding in separate exercises.

1. Given a successful observation, when permission or the binding ends, then the next decision refuses use. Measure the two outcomes separately against an unaffected subject.
2. Given a transport failure or missing control, when reporting, then the affected claim remains unproven and the exercise stays incomplete.
3. Given interruption or completion, when the environment expires, then only bounded, redacted results may survive.

4. Given all six checks on both histories and twelve verified patient-scope refusals, when the other approved controls and cleanup pass, then conclude ineligible and leave provenance unproven.
5. Given a partial or inconsistent result, when the assessment ends, then it cannot reproduce the disposition. Never qualify the source.

### Edge cases

Mixed subjects, ambiguous targets, a replaced link with the same subject, stale observations,
a failed control, or an interrupted cleanup all prevent qualification. A controlled
counterexample can disprove one inference without ruling out another source interface.

## Requirements

- **FR-001** Verify the exact released source and its independent issuer before observation.
- **FR-002** Require two distinct synthetic bindings with current subject, audience, link and only the necessary patient read permissions on each observation.
- **FR-003** Reject foreign, ambiguous or stale references. Never match by demographics or write clinical state as a reader.
- **FR-004** Compare unsigned and signed states against an unchanged control, separating status and version from signing.
- **FR-005** Require independent confirmation and clinician attribution to the exact assertion revision, distinguishing default values.
- **FR-006** Verify a distinct successor and precise predecessor on the same assertion. Repeats add no revision.
- **FR-007** Require explicit withdrawal of precisely the controlled set. Disappearance and inaccessibility prove no retraction.
- **FR-008** Recheck authority before use, recording permission loss separately from local link termination and transport uncertainty.
- **FR-009** Record each capability, controls and limitations separately as supported, unsupported or unproven. Mark missed exercises incomplete. Reproduce the approved ineligible outcome only under the [negative assessment contract](contracts/assessment.md#negative-assessment-of-860).
- **FR-010** Isolate the instance, enforce expiry and redact output. Publish no events, claims, routes, identifiers, raw facts or credentials.

## Key entities

A source issues patient-scoped permissions. A binding connects one synthetic subject to
a single history. A controller records the intended transition. A reviewer compares
an independent observation to that control and sees only a bounded assessment result.

## Success criteria

- **SC-001** Two separately bound histories are distinguishable and zero invalid bindings qualify.
- **SC-002** Zero false credits for shared completion labels, default verification or non-specific attribution.
- **SC-003** One correction, repeat and withdrawal are accounted for individually with zero inferred transitions on ambiguous inputs.
- **SC-004** Every next decision after confirmed loss refuses use. Record the valid read and both loss intervals, or identify the missing exercise.
- **SC-005** Every capability has a redacted disposition, with zero publication. For the 8.6.0 negative outcome require six exact refusals per history, 36 rejected local bindings, zero targets and zero clinical eligibility. Destroy raw state at teardown or within 24 hours, whichever comes first. Retain redacted run evidence for at most 30 days.

## Assumptions

Only synthetic fixtures in a disposable installation are authorized. Missing real controls
leave gaps. Independent admission, baseline 4.3 disposition and any site work are separate.
