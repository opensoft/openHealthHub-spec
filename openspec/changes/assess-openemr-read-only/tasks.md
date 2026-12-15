## 1. Owner decision and entry gates

- [x] 1.1 Record [decision A](owner-ratification.md) and the [accepted baseline items](../define-exchange-baseline/tasks.md). Keep 4.3 open for independent admission and explicit closure.
- [x] 1.2 Under the [006 checkout authority](owner-ratification.md#remaining-006-checkout-authority), from verified main, select only `006-openemr-read-assessment` and `spec/specs/006-openemr-read-assessment` with matching component branches. Record all three base commits, clean starting state and explicit selection.
- [x] 1.3 Run Spec Kit specify, clarify, plan and tasks in order. Check the constitution before and after design, review the complete package with read-only analysis and record mapping, resolved conflicts and prerequisites separately.
- [x] 1.4 Before the first test run, verify assembly gitlinks, tree digests, shape files, six peer heads, four peer gitlinks, both schema copies, lock and mapping pins, and immutable OpenEMR inputs. Stop on drift. Record the inputs and ordered checks.
- [x] 1.5 Before acceptance, verify independent isolation, disposable trust, expiry clocks, teardown and abandoned-run cleanup. Require loopback and blocked egress. Record preflight evidence before running any suite.
- [x] 1.6 Run the inherited 201 cases and separate launcher checks under the [005 procedure](../../../specs/005-exchange-administration/quickstart.md) with the 006 selection. Record counts and stop on discrepancies.

## 2. Exercise the read boundary

- [x] 2.1 Record failing OA1 cases for mismatched release, issuer, subject, link and grant scope before implementing the observer. Show each intended failure in isolation.
- [x] 2.2 Implement fixture provisioning and restricted reads. Verify the pinned running source with two separate subjects and apply the amended OA1 target or exact refusal check without a clinical write by the reader.
  [Amended assessment](../../../specs/006-openemr-read-assessment/evidence.md#verified-negative-assessment-of-860) covers Patient, Encounter and Condition for both histories. Patient-scoped Provenance was refused on every attempt. No target could be correlated.
- [x] 2.3 Record failing OA2 and OA3 cases for constant status and version, default confirmation, incomplete attribution, stale data, missing predecessors, repeat reads and ambiguous absence before implementing classification.
- [x] 2.4 Implement the comparisons. Show the passing cases and record the observed signing, confirmation, provenance, correction and withdrawal results against independent controls.
- [x] 2.5 Record failing OA4 cases for lost permission, ended link, incomplete evidence, unsafe output and interrupted cleanup before implementing decision and reporting logic.
- [x] 2.6 Implement the report and cleanup. Verify denial at the next decision, measured permission timing, no disclosure or publication, bounded retention and successful teardown on interruption.

The [observations](../../../specs/006-openemr-read-assessment/evidence.md#controlled-observations--2026-12-15)
record the completed comparisons. Provenance remains unproven and prevents
clinical qualification. The [amendment](owner-ratification.md#006-amendment--negative-assessment-of-openemr-860) permits only a controlled negative assessment. Neither the controller nor the offline positive
controls can substitute for a patient-authorized target.

## 3. Qualification and disposition

- [x] 3.1 Evaluate [all scenarios](specs/openemr-read-assessment/spec.md) under the amended scope. Require the complete negative case against the disposable instance. Report each outcome with its controls, limits and redacted reason. Separate any unexecuted transitions and unit-only evidence.
  The [verified negative assessment](../../../specs/006-openemr-read-assessment/evidence.md#verified-negative-assessment-of-860) applies only to the evaluated 8.6.0 interface. No patient-authorized provenance target was available.
- [x] 3.2 Rerun inherited and new cases. Require complete traceability and strict OpenSpec validation for this change and all changes. Record results and resolve local review findings with failing tests first.
- [x] 3.3 Update both component pins together after the component revisions are available. Verify assembly checks, both private fetches and hosted results when published. Separate hosted coverage from local source and peer evidence.
  See [hosted verification and external limitations](../../../specs/006-openemr-read-assessment/evidence.md#t016--hosted-validation-of-the-published-revisions).
- [x] 3.4 Obtain independent admission and explicit baseline 4.3 disposition on the reviewed revisions. Record outstanding limitations. Leave merge, site access, QA changes and archive outside this decision.

Brett Heap [admitted 006 and closed baseline 4.3](006-admission.md)
on 2026-12-15. The completed assessment records OpenEMR 8.6.0 as
ineligible on the tested interface. His acceptance of the SonarCloud
and Sourcery limitations applies only to 006. QA, clinical use, merge
and archive remain outside the decision.
