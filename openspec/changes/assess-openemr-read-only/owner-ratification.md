# Decision A for baseline 4.1–4.2 and feature 006

Brett Heap, project owner, chose **A** on 2026-12-14 in the project conversation.
The choice was “Accept the synthetic evidence for 4.1–4.2 and approve the
proposed read-only OpenEMR assessment for 006.” He then directed the team to
record the decision, follow OpenSpec and Spec Kit, verify entry gates before
the first test run, write failing tests first, keep QA unchanged and leave
the work unmerged. This is a transcription of that decision.

## Evidence accepted

The accepted baseline is [assembly 2e27a5b](https://github.com/opensoft/openHealthHub/commit/2e27a5b2e83a351928686fe6724bd519dd94a46c)
with [spec 5ce4e9a](https://github.com/opensoft/openHealthHub-spec/commit/5ce4e9a0c32f23064b649ed59addcf4e81ea265e)
and [code 9a69fe0](https://github.com/opensoft/openHealthHub-code/commit/9a69fe01f8a23e75eae751766d039cae1fae779f).

| [Baseline item](../define-exchange-baseline/tasks.md) | Accepted synthetic evidence |
| --- | --- |
| 4.1 | [Route authority](../../../specs/002-route-authorization/evidence.md), [PostgreSQL recovery](../../../specs/003-durable-delivery/evidence.md) and [authenticated administration](../../../specs/005-exchange-administration/evidence.md) |
| 4.2 | [Running exchange and separate receiver](../../../specs/004-exchange-api/evidence.md) compared final, corrected and withdrawn evidence with direct peers. The [005 admission](../add-exchange-runtime/005-admission.md) records the rerun with administration. |

The [code](https://github.com/opensoft/openHealthHub-code/actions/runs/49437900440)
and [private pin](https://github.com/opensoft/openHealthHub/actions/runs/49437900482)
workflows ran on the merged commits. Private peer comparison was local.
The existing 005 limitations apply only to that admission.

## Scope approved

For 4.3, assess one pinned OpenEMR version with a disposable instance,
synthetic records and read-only access. Evaluate source and patient identity,
signed finality, exact correction and withdrawal lineage, provenance and
timely revocation. Distinguish supported, unsupported and unproven evidence.
An unproven state must never become a trusted exchange event.

The decision applies to the scope proposed in the conversation. The
[proposal](proposal.md), [design](design.md) and [capability](specs/openemr-read-assessment/spec.md)
document it. Technical choices and later results are subject to review.
Scope changes require another owner decision. Baseline 4.3 remains open.
There is no feature admission, permission for QA or live access, routing
change, deployment, merge or archive in this decision.

## One-time checkout exception for 006

On 2026-12-14 Brett Heap chose A in the same conversation.

> I approve the one-time exception to reuse the existing Linux checkout for 006. Verify all remaining entry gates before testing, write failing tests first and restore 002 exactly afterward. Keep QA unchanged. Do not merge.

Only the separate worktree requirement in entry task 1.2 changes. The three
verified main commits above were clean together before selection. The spec
branch continues the approved proposal from 4f042c1. All three branches use
`006-openemr-read-assessment` with `SPECIFY_FEATURE` set to that name and
`SPECIFY_FEATURE_DIRECTORY=spec/specs/006-openemr-read-assessment`.
The 002 commits, index state, pending edits, untracked files, modes and
ignored selection were inventoried separately for exact restoration.

## Second one-time checkout exception for 006

On 2026-12-15 Brett Heap directed the following in the project conversation.

> Continue 006. I approve reusing the Linux checkout once more. Verify entry gates, implement synthetic patient authentication and consent with failing tests first, rerun validation and restore 002 exactly. Keep QA unchanged. Do not merge.

This is limited to a second use of the existing Linux checkout, for the
disposable patient workflow under decision A. It leaves admission, live access,
QA, publication and merge outside this run.

## Remaining 006 checkout authority

On 2026-12-15 Brett Heap chose A in the project conversation.

> Approve reuse for the remaining 006 work, with exact 002 restoration after each run

This replaces the one-time placement limitation for remaining feature 006 work
only. Verify the original state and restore it exactly after every run. No
approval for QA, publication, admission or merge is included.

## 006 amendment · Negative assessment of OpenEMR 8.6.0

On 2026-12-15, the project owner Brett Heap approved option A in the
project conversation. His decision was recorded as follows.

> A. I approve the OpenSpec amendment for 006. Record OpenEMR 8.6.0 as ineligible, preserve all clinical safety requirements and rerun validation. Keep QA unchanged. Do not merge.

**Disposition** — OpenEMR 8.6.0 is ineligible as a trusted clinical source
for openHealthHub on the evaluated patient-authorized direct-read interface.
The [paired observations](../../../specs/006-openemr-read-assessment/evidence.md#paired-identity-checks-and-explicit-refusal)
on assembly 9a6f06d, spec 1c5291a and code a1d02a0 establish the basis.
Both synthetic histories were readable, but no request yielded a provenance
target. The comparison cannot establish exact clinician attribution, signing
from status, confirmation from a default, or revision lineage from a constant
label. This finding does not characterize other releases or other interfaces.

The amendment permits a completed negative assessment under [OA1 and
OA4](specs/openemr-read-assessment/spec.md). Missing clinical evidence
remains missing. The [original clinical contract](../../../contracts/v1/README.md),
constitution 1.0.0 and every existing safety check remain in force. No
new grant, connector, live access, route, deployment, QA change, publication,
merge or archive is authorized. T017 and the independent baseline 4.3
admission decision remain open. This records the conversation and does
not sign an admission on the owner's behalf.

## Decision B · 006 admission and baseline closure

On 2026-12-15 Brett Heap independently approved T017 and closed baseline
4.3 as a negative assessment. The [admission record](006-admission.md)
identifies the approved commits, the exact decision and the third-party
limitations accepted for 006 only. The earlier scope and amendment
decisions above preceded admission. The exclusion of OpenEMR 8.6.0 on
the assessed interface remains in force. Keep QA unchanged and the PRs open.
