# Reproduce the assessment

1. Use the recursive assembly and matching 006 branches. Export `SPECIFY_FEATURE=006-openemr-read-assessment` and `SPECIFY_FEATURE_DIRECTORY=spec/specs/006-openemr-read-assessment`. Verify [authority](../../openspec/changes/assess-openemr-read-only/owner-ratification.md), constitution, all ten core hashes, then run `bash .specify/scripts/bash/check-prerequisites.sh --json --require-tasks --include-tasks`. Check the read-only analysis.
2. Run `python3 -B scripts/validate-pins.py` on the base and again on the final assembly. Recompute the [reviewed inputs](../../openspec/changes/assess-openemr-read-only/input-review.md) including six private heads, four gitlinks, both copies of both schemas, lock and mapping. Check the release digest before unpacking and verify the [runtime](research.md) before testing.
3. Run `python3 -IB code/ci/delivery.py --preflight` and `python3 -IB code/assessment/source.py --preflight`. Require both [isolation probes](#assessment-image-preflight) before running any suite. Stop on any drift or missing probe. Follow steps 3–4 of [005](../005-exchange-administration/quickstart.md) including the private check with the selection above. Require 201 runtime cases plus separate launcher checks.
4. Run the independent assessment cases with `python3 -IB -m unittest discover -s code/assessment` and follow the source qualification procedure in the evidence record. Never supply a site address, identity or secret.
5. Repeat the regression suite and [005 validation](../005-exchange-administration/quickstart.md) with strict OpenSpec checks for all changes and `assess-openemr-read-only`. Review the component commits, update both pins together and verify hosted checks separately on publication. Admission and baseline 4.3 remain independent.

## Assessment image preflight

The assessment preflight uses the pinned runtime image and the same
network, filesystem, memory and privilege settings as the source exercise.
It sends only the retention and preflight scripts. It needs no archive,
patient data or site connection. The first container must announce its
armed watchdog and exit 137 after at least five seconds and before forty.
The second must exit 0. Each must disappear without launcher assistance
before the independent final cleanup check. The command exits nonzero
on a failed probe. Verify the release and package inventory separately
as required in step 2.

## Disposable source procedure

Use the [recorded Linux image and release](evidence.md) on the approved local builder.
The dependency recipe in `code/assessment/Dockerfile` pins the Debian base
by digest. Package repositories can move. A rebuild is a candidate only.
Verify the exact image ID and package inventory before reuse. A different
ID needs a fresh input review. No credentials, live addresses or host
mounts are accepted.

Keep the verified release at the fixed location below, outside Git in the
operator's private Linux cache. Use real directories and a regular file.
The argument confirms that location. Other paths and symbolic links are
refused. Both the CLI and the opt-in tests use the same archive. The
launcher checks its size and digest before starting the instance.

```sh
export OPENEMR_ARCHIVE="$HOME/.cache/openhealthhub-006/openemr-8.6.0.tar.gz"
python3 -IB code/assessment/source.py "$OPENEMR_ARCHIVE"
python3 -IB -m unittest discover -s code/assessment
```

The first command reports only aggregate controls and exits 2 on incomplete
assessment. With the archive selected, the second exercises both the consent
boundary and the full clinical assessment. Require all six Installation cases
and zero skips. For a separate T006 run use the same exported value below.

```sh
python3 -IB -m unittest discover -s code/assessment -k test_patient_authentication_and_consent -v
```

A fresh run must see both unauthenticated reads denied, a patient denial
with no issued code, two independently approved patient grants and two
matched Patient, Encounter and Condition histories. Check both histories at
the [six checkpoints](contracts/assessment.md). End one independent local
link between read and use. Separately withdraw the source grant for the first
patient and require the other patient to remain readable. Inspect all three
relative times. Require the [approved negative outcome](contracts/assessment.md#negative-assessment-of-860)
with six exact refusals per patient, 36 rejected local bindings and zero
targets. Require unproven provenance with reason `patient-scope-denied`,
`assessment_complete=true`, `disposition=ineligible`, `clinical_eligible=false`
and `report.complete=false`. Verify all other outcomes and teardown. Exit 0
means the negative assessment was reproduced. Keep every clinical safeguard
in force. Never expand the patient scopes or substitute controller evidence.
During each full run the [observer check](contracts/assessment.md#observer-check)
is active during observation. To exercise the probe controls alone after
entry, run `python3 -IB -m unittest discover -s code/assessment -k ObserverBoundary`.
These tests supply simulated events. Only the full release run checks
the observed paths on the disposable installation.

For independent offline controls run
`env -u OPENEMR_ARCHIVE python3 -IB -m unittest discover -s code/assessment`.
A skipped instance never counts as a completed assessment. Destroy each namespace
after its run. Never attempt to reuse a previous identity or transfer run data.
