## 1. Owner decision and entry gates

- [x] 1.1 Record [decision A](owner-ratification.md) and the [accepted baseline items](../define-exchange-baseline/tasks.md). Keep 4.3 open for evidence and disposition.
- [x] 1.2 Under the [one-time checkout exception](owner-ratification.md#one-time-checkout-exception-for-006), from verified main, select only `006-openemr-read-assessment` and `spec/specs/006-openemr-read-assessment` with matching component branches. Record all three base commits, clean starting state and explicit selection.
- [x] 1.3 Run Spec Kit specify, clarify, plan and tasks in order. Check the constitution before and after design, review the complete package with read-only analysis and record mapping, resolved conflicts and prerequisites separately.
- [x] 1.4 Before the first test run, verify assembly gitlinks, tree digests, shape files, six peer heads, four peer gitlinks, both schema copies, lock and mapping pins, and immutable OpenEMR inputs. Stop on drift. Record the inputs and ordered checks.
- [x] 1.5 Before acceptance, verify independent isolation, disposable trust, expiry clocks, teardown and abandoned-run cleanup. Require loopback and blocked egress. Record preflight evidence before running any suite.
- [x] 1.6 Run the inherited 201 cases and separate launcher checks under the [005 procedure](../../../specs/005-exchange-administration/quickstart.md) with the 006 selection. Record counts and stop on discrepancies.

## 2. Exercise the read boundary

- [x] 2.1 Record failing OA1 cases for mismatched release, issuer, subject, link and grant scope before implementing the observer. Show each intended failure in isolation.
- [ ] 2.2 Implement fixture provisioning and restricted reads. Verify the pinned running source with two separate subjects and demonstrate that OA1 passes without a clinical write by the reader.
  [T006 evidence](../../../specs/006-openemr-read-assessment/evidence.md#2026-12-15--patient-authentication-and-consent) covers two authorized Patient and Encounter histories. Keep 2.2 open until assertion and provenance targets are also correlated on this surface.
- [x] 2.3 Record failing OA2 and OA3 cases for constant status and version, default confirmation, incomplete attribution, stale data, missing predecessors, repeat reads and ambiguous absence before implementing classification.
- [ ] 2.4 Implement the comparisons. Show the passing cases and record the observed signing, confirmation, provenance, correction and withdrawal results against independent controls.
- [x] 2.5 Record failing OA4 cases for lost permission, ended link, incomplete evidence, unsafe output and interrupted cleanup before implementing decision and reporting logic.
- [ ] 2.6 Implement the report and cleanup. Verify denial at the next decision, measured permission timing, no disclosure or publication, bounded retention and successful teardown on interruption.

## 3. Qualification and disposition

- [ ] 3.1 Exercise [all scenarios](specs/openemr-read-assessment/spec.md) against the disposable instance. Report each outcome with its controls, limits and redacted reason. Separate any unexecuted transitions and unit-only evidence.
- [ ] 3.2 Rerun inherited and new cases. Require complete traceability and strict OpenSpec validation for this change and all changes. Record results and resolve local review findings with failing tests first.
- [ ] 3.3 Update both component pins together after the component revisions are available. Verify assembly checks, both private fetches and hosted results when published. Separate hosted coverage from local source and peer evidence.
- [ ] 3.4 Obtain independent admission and explicit baseline 4.3 disposition on the reviewed revisions. Record outstanding limitations. Leave merge, site access, QA changes and archive outside this decision.
