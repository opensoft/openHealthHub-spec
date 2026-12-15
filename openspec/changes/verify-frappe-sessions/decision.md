# Decision record · 2026-12-15

## Scope selected for proposal

Brett Heap selected the following direction in the project conversation.

> B. Frappe integration — verify the administration app with real framework sessions in a disposable synthetic installation

The [proposal](proposal.md), [design](design.md), [requirements](specs/frappe-session-integration/spec.md)
and [handoff gates](tasks.md) were ratified by Brett Heap on 2026-12-15 in the project conversation
at local specification commit `3b00cf835d7c2929974178c3ad8c7f195fba3544`.
The decision applies to those exact files as proposed.

> A. Ratify 007 as written and continue under the approved checkout exception

This permits Spec Kit and test-first work subject to every entry gate.
At ratification, QA changes, publication, admission, merge and archive were on hold.

## Checkout exception

Brett answered the checkout question in the same conversation.

> Yes, reuse it for 007 only and restore 002 exactly after each run

For 007 only, use the existing Linux assembly and its two mounted components
through the Windows PowerShell launcher in place of an additional worktree.
Keep 007 work on separate local branches. Preserve and verify the original
002 branch tips, staged state, file contents and modes, untracked files,
ignored feature selection, Git indexes and stash inventory after each run.
Stop on unexpected drift. This changes no other entry gate.

## Starting revisions

| Repository | Verified main commit |
| --- | --- |
| Assembly | [6ca51c8](https://github.com/opensoft/openHealthHub/commit/6ca51c8341bba0af3041aa714ff564679b32fd85) |
| Specification | [6a1aa57](https://github.com/opensoft/openHealthHub-spec/commit/6a1aa57462c07606462bd16ed950b6a769efe957) |
| Code | [c946225](https://github.com/opensoft/openHealthHub-code/commit/c946225f54eba4bddab98bf0900fdd76f8569c57) |

The [Phase 2 decisions](../add-exchange-runtime/owner-ratification.md)
and [006 admission](../assess-openemr-read-only/006-admission.md) supply
constraints and historical evidence. Previous check exceptions do not carry
forward. Keep QA, live routes and site access unchanged.

## T016 publication

On 2026-12-15 Brett Heap authorized publication in the project conversation.

> I approve publishing all three 007 PRs for T016. Update the assembly pins, run hosted checks and report remaining blockers. Restore 002 exactly. Hold T017, keep QA unchanged and do not merge or start 008.

The [hosted results and outstanding issues](../../../specs/007-frappe-integration/evidence.md#t016-hosted-validation)
are recorded separately from local qualification. At publication, Brett held
T017 and authorized no exception for the external checks.

## T017 admission

On 2026-12-15 Brett Heap, project owner, admitted the reviewed 007 revisions
in the project conversation. This records his decision.

> I approve T017 on the reviewed 007 heads and accept the SonarCloud and Sourcery limitations for 007 only. Record admission, update assembly pins and rerun validation. Restore 002 exactly. Keep QA unchanged. Do not merge or start 008.

### Reviewed revisions

| Pull request | Admitted commit | Passing project check | SonarCloud | Sourcery |
| --- | --- | --- | --- | --- |
| [Specification #8](https://github.com/opensoft/openHealthHub-spec/pull/8) | [`3b841c6364c27a3954470399c046d14f6d3933c7`](https://github.com/opensoft/openHealthHub-spec/commit/3b841c6364c27a3954470399c046d14f6d3933c7) | [Strict OpenSpec and traceability](https://github.com/opensoft/openHealthHub-spec/actions/runs/49641879750/attempts/1) | [Cancelled](https://github.com/opensoft/openHealthHub-spec/runs/152890897980) | [Skipped](https://github.com/opensoft/openHealthHub-spec/runs/152890683108) |
| [Code #6](https://github.com/opensoft/openHealthHub-code/pull/6) | [`c29fecf1abccd2d6427d3ad14e2eec2c859e982d`](https://github.com/opensoft/openHealthHub-code/commit/c29fecf1abccd2d6427d3ad14e2eec2c859e982d) | [Rust, delivery and exchange](https://github.com/opensoft/openHealthHub-code/actions/runs/49640723639/attempts/1) | [Cancelled](https://github.com/opensoft/openHealthHub-code/runs/152886873482) | [Skipped](https://github.com/opensoft/openHealthHub-code/runs/152886556758) |
| [Assembly #8](https://github.com/opensoft/openHealthHub/pull/8) | [`d871d75b9d14b3dbbc50ca2cde658af45851dd5b`](https://github.com/opensoft/openHealthHub/commit/d871d75b9d14b3dbbc50ca2cde658af45851dd5b) | [Private component pins](https://github.com/opensoft/openHealthHub/actions/runs/49641962785/attempts/1) | [Cancelled](https://github.com/opensoft/openHealthHub/runs/152891312169) | [Skipped](https://github.com/opensoft/openHealthHub/runs/152890980094) |

The reviewed assembly pinned the two admitted component commits. Its
read-only GitHub App fetched both private commits and verified the gitlinks,
tree digests and protected files. The follow-up assembly commit advances
the specification pin to include this record. It preserves the reviewed
code commit and digest.

### Scope and limits

This completes [OpenSpec 3.5](tasks.md#3-qualification-and-disposition)
and [Spec Kit T017](../../../specs/007-frappe-integration/tasks.md#verification).
The [qualification evidence](../../../specs/007-frappe-integration/evidence.md#t017-admission)
covers real Frappe sessions on a disposable installation, two synthetic
tenants and all seven management operations against isolated Rust services.
The review was local. Installed scenarios and private comparisons remain
separate from the hosted checks.

Brett accepted the cancelled SonarCloud analyses and skipped Sourcery reviews
for feature 007 only. SonarCloud reported zero annotations on the reviewed
heads. Its analyses did not pass. Sourcery's public-only plan excluded these
private repositories. No exceptions transfer to another feature.

The [006 disposition](../assess-openemr-read-only/006-admission.md) stands.
OpenEMR 8.6.0 remains ineligible for trusted clinical use on the assessed
interface. Admission grants no live access, routing, QA change, deployment,
merge, archive or authority to start feature 008.
