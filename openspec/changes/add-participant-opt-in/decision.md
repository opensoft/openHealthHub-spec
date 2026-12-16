# Decision record · Feature 009

## Scope selected for proposal · 2026-12-15

Brett Heap selected option A in the project conversation. The option
covers participant opt-in and revocation through a separate client for
each side, keeping participant authority out of Frappe administration.

> A, Yes. Prepare the 009 participant opt-in and revocation OpenSpec proposal for my ratification. I approve reusing the Linux checkout for 009 only. Restore 002 exactly after every run. Keep QA unchanged. Do not merge.

## Ratification pending

The decision requested is approval of the [proposal](proposal.md),
[design](design.md), [six requirements and sixteen scenarios](specs/participant-opt-in/spec.md)
and [handoff gates](tasks.md) at the exact local specification commit
presented for review. The terminal interaction and restricted adapter
are proposed design choices. Scope selection and checkout permission
do not ratify them.

Record the owner's response and the reviewed commit before starting
Spec Kit. Require every entry gate before the first suite and failing
tests before each implementation change. Publication, admission, merge,
archive, live activity and deployment remain separate decisions.
Keep QA unchanged.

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
