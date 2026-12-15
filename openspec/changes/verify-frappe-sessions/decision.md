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
are recorded separately from local qualification. T017 remains on hold.
No exception for 007, merge, archive, live access or QA change was approved.
