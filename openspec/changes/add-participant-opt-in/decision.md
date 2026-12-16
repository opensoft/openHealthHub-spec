# Decision record · Feature 009

## Scope selected for proposal · 2026-12-15

Brett Heap selected option A in the project conversation. The option
covers participant opt-in and revocation through a separate client for
each side, keeping participant authority out of Frappe administration.

> A, Yes. Prepare the 009 participant opt-in and revocation OpenSpec proposal for my ratification. I approve reusing the Linux checkout for 009 only. Restore 002 exactly after every run. Keep QA unchanged. Do not merge.

## Owner ratification · 2026-12-15

Brett Heap ratified the exact local specification commit
`0541cc0549bfbcc6c694eea64fd5dd61be0b8fa7` in the project conversation.

> A. Ratify 009 as written and continue under the approved checkout exception. Follow Spec Kit, verify all entry gates before testing and write failing tests first. Restore 002 exactly. Keep QA unchanged. Do not merge.

The decision covers the [proposal](proposal.md), [design](design.md),
[six requirements and sixteen scenarios](specs/participant-opt-in/spec.md)
and [handoff gates](tasks.md) at that revision. It authorizes Spec Kit
and gated test-first implementation. Publication, admission, merge,
archive, live activity and deployment remain separate decisions.

## Temporary checkout exception

Use the existing Linux assembly and both mounted repositories through
the Windows PowerShell launcher for 009 only. Select matching
`009-participant-opt-in` branches. Verify the original 002 heads,
staged entries, file contents, modes, untracked files, ignored feature
selection, Git indexes and stash inventory after every run. Stop on
drift. No other gate changes.

## Verified starting points

| Repository | Main commit after 008 |
| --- | --- |
| Specification | [af4590e0745bf01e368dd5743e36fe28fec2db51](https://github.com/opensoft/openHealthHub-spec/commit/af4590e0745bf01e368dd5743e36fe28fec2db51) |
| Code | [d9926600eda64a017760bbb91fa4f4e002a11c0e](https://github.com/opensoft/openHealthHub-code/commit/d9926600eda64a017760bbb91fa4f4e002a11c0e) |
| Assembly | [1b904ca5e5ae313129f87d407eef46d509a9745d](https://github.com/opensoft/openHealthHub/commit/1b904ca5e5ae313129f87d407eef46d509a9745d) |

The [Phase 2 decisions](../add-exchange-runtime/owner-ratification.md),
[006 assessment](../assess-openemr-read-only/006-admission.md),
[007 admission](../verify-frappe-sessions/decision.md#t017-admission)
and [008 admission](../add-frappe-administration-screen/decision.md#t017-admission)
remain in force. OpenEMR 8.6.0 remains ineligible for trusted clinical
use on the assessed patient-authorized direct-read interface. No prior
acceptance of SonarCloud or Sourcery limitations applies to 009.

## T016 publication

Brett Heap approved publication in the project conversation on 2026-12-15.

> A. I approve publishing all three 009 PRs for T016. Update assembly pins, run hosted checks, verify private component access and report remaining blockers. Restore 002 exactly. Hold T017, keep QA unchanged and do not merge or start 010.

The approval covers the three PRs, their pins and the
[hosted verification record](../../../specs/009-participant-opt-in/evidence.md#t016-publication-and-hosted-checks).
T017 is on hold. There is no acceptance of external check limitations
for 009 and no authorization to merge, change QA, start 010, archive,
deploy or access a live site.
