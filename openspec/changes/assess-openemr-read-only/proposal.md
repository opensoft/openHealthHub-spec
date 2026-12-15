# Assess OpenEMR as a read-only source

## Why

The first pair has demonstrated synthetic parity through the running exchange.
[Baseline task 4.3](../define-exchange-baseline/tasks.md) asks what a second
source can actually prove before anyone considers a new route. A readable
encounter alone provides too little evidence for a billing decision.

## What Changes

- Exercise the read interface of a pinned, disposable OpenEMR release with
  synthetic records and an independent source identity.
- Compare observations before and after signing, correction, withdrawal
  and loss of permission. Check the patient binding and provenance for each.
- Report supported, unsupported and unproven capabilities separately.
  Keep an unproven state out of trusted exchange events.
- Carry the existing direct pair and mediated comparison through regression
  qualification. See [decision A](owner-ratification.md) for limits.

## Approved 006 amendment

The [owner's decision](owner-ratification.md#006-amendment--negative-assessment-of-openemr-860)
records OpenEMR 8.6.0 as **ineligible** for trusted clinical use on the
tested interface. Allow a conclusive negative assessment when the complete
controlled experiment reproduces the patient-scope refusal. Preserve the
separate evidence check, all eight capability results, and the prohibition
on clinical use. An incomplete experiment cannot establish this outcome.

## Capabilities

### New Capabilities

- `openemr-read-assessment` — determine which source assertions the tested
  OpenEMR read interface can substantiate and report gaps without releasing facts.

### Modified Capabilities

None. The [exchange profile](../../../contracts/v1/README.md) and the
[existing runtime](../add-exchange-runtime/proposal.md) retain their own
contracts, independent pins and admission rules.

## Impact

Feature 006 adds an isolated assessment harness and evidence in the code and
spec components. A disposable installation, database and generated test
identities are required. It introduces no live connection, route, publisher,
site identity, patient import, claim, write interface or QA deployment.
