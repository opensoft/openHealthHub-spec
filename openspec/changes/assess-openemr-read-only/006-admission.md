# Feature 006 admission and baseline 4.3 disposition

On 2026-12-15 Brett Heap, project owner, admitted feature 006 under T017
and closed baseline 4.3. This records his decision in the project conversation,
effective that day.

> B. I approve T017 and closure of baseline 4.3 on the reviewed 006 heads and accept the SonarCloud and Sourcery limitations for 006 only. Record admission, update the assembly pins and rerun validation. Keep QA unchanged. Do not merge.

## Reviewed revisions

| Pull request | Approved commit | Passing project workflow | SonarCloud | Sourcery |
| --- | --- | --- | --- | --- |
| [Specification #7](https://github.com/opensoft/openHealthHub-spec/pull/7) | [`78f20506a02b3c40bddfcf9505170c4ae181ac78`](https://github.com/opensoft/openHealthHub-spec/commit/78f20506a02b3c40bddfcf9505170c4ae181ac78) | [Strict OpenSpec and traceability](https://github.com/opensoft/openHealthHub-spec/actions/runs/49600607974) | [Cancelled](https://github.com/opensoft/openHealthHub-spec/runs/152742917475) | [Skipped](https://github.com/opensoft/openHealthHub-spec/runs/152742530659) |
| [Code #5](https://github.com/opensoft/openHealthHub-code/pull/5) | [`68cca6064e9b44efd79aab58589c07e4c5d54ec9`](https://github.com/opensoft/openHealthHub-code/commit/68cca6064e9b44efd79aab58589c07e4c5d54ec9) | [Rust, delivery and exchange](https://github.com/opensoft/openHealthHub-code/actions/runs/49599273841) | [Cancelled](https://github.com/opensoft/openHealthHub-code/runs/152738103416) | [Skipped](https://github.com/opensoft/openHealthHub-code/runs/152738161904) |
| [Assembly #7](https://github.com/opensoft/openHealthHub/pull/7) | [`34e50865162afe7c8ccd975c08d8efb3874382af`](https://github.com/opensoft/openHealthHub/commit/34e50865162afe7c8ccd975c08d8efb3874382af) | [Private component pins](https://github.com/opensoft/openHealthHub/actions/runs/49600641191) | [Cancelled](https://github.com/opensoft/openHealthHub/runs/152743832685) | [Skipped](https://github.com/opensoft/openHealthHub/runs/152742645561) |

The approved assembly pins both approved component commits. The assembly
workflow fetched both private components with the dedicated read-only
GitHub App and verified their gitlinks and tree digests. The follow-up
assembly update advances the specification to this decision and retains
the reviewed code commit and digest.

## Assessment outcome

This completes [T017](../../../specs/006-openemr-read-assessment/tasks.md#verification),
[OpenSpec 3.4](tasks.md#3-qualification-and-disposition) and
[baseline 4.3](../define-exchange-baseline/tasks.md#4-deferred-to-a-separate-implementation-change)
under the [approved amendment](owner-ratification.md#006-amendment--negative-assessment-of-openemr-860).
**OpenEMR 8.6.0 remains ineligible for trusted clinical use on the tested
patient-authorized direct-read interface.** The decision covers this
release and interface only.

Two synthetic histories were readable. Each of six checkpoints per patient
returned the precise patient-scope refusal for Provenance. The 12 refusals
provided zero readable targets. All 36 mismatched local bindings were
rejected. Separate permission and link loss checks denied use at the next
decision. The unaffected patient remained readable. Exact attribution
remains unproven. The observed fields cannot establish signing, clinician
confirmation, correction or withdrawal lineage. The negative assessment
is complete while the [clinical evidence requirements](specs/openemr-read-assessment/spec.md)
remain in force.

## Evidence and accepted limitations

The [local qualification](../../../specs/006-openemr-read-assessment/evidence.md#option-c-qualification)
passed 333 runtime cases and both launcher checks. The review on these
revisions was local. Earlier hosted Codex receipts apply only to earlier
commits. Hosted validation covered 126 offline assessment cases. The six
installation tests and the private peer comparisons ran locally.

SonarCloud cancelled all three analyses with zero annotations on these
revisions. The service supplied no passing result. Sourcery skipped all
three private repositories because the plan covers public repositories
only. Brett accepted these limitations for feature 006 only. Neither
check counts as a pass or establishes a precedent for another feature.

Admission grants no clinical authority, patient import, connector, site
access, routing, deployment or QA change. All three PRs stay open.
Merge and OpenSpec archive require separate decisions.
