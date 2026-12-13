# Phase 2 owner ratification

Brett Heap approved P2-1 through P2-4 on 2026-12-13, effective that day.
This is a transcription of the project owner's decision in the project conversation.

> i approve P2-1 through P2-4. go ahead and record my ratification, merge #2, update the assembly pins, and start Phase 2 with feature 002 using Spec Kit. keep QA unchanged.

## Scope of approval

The decision applies to the [exact proposal, design, capability requirements and tasks](https://github.com/opensoft/openHealthHub-spec/tree/7f370b81ecaf133b2f05d955436c6be456d7cfc7/openspec/changes/add-exchange-runtime)
at `7f370b81ecaf133b2f05d955436c6be456d7cfc7` in [PR #2](https://github.com/opensoft/openHealthHub-spec/pull/2).
The starting [assembly](https://github.com/opensoft/openHealthHub/commit/8adb840dea16baa56a76cb0662e7ecbc79c92cff)
pins the Phase 1 baseline and constitution 1.0.0.

| Decision | Approved scope |
| --- | --- |
| P2-1 | Ordered features 002–005 using only disposable synthetic peers on loopback. Start 002, route authorization, under Spec Kit. |
| P2-2 | Distinct approval for publication or resume. Scoped pause and retry. Require current authority with no offline grace. |
| P2-3 | At-least-once transport with idempotent effects. Hold conflicts and ambiguous outcomes. Restore paused and reconcile both peers before resuming. |
| P2-4 | Store no facts. Destroy synthetic ledgers, keys and backups at teardown or within 24 hours of creation, whichever comes first. Retain redacted audit and test evidence for at most 30 days. |

## Limits

Keep QA, site identities, direct delivery, clinical admission and native contracts
unchanged. No real data, site integration, OpenEMR access or deployment is
authorized. Feature-level checks, test-first evidence, review and admission
remain required before advancing. The Phase 1 retrospective exception does
not carry forward. Any scope change needs a decision on its new revision.
