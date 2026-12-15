# Decision record · Feature 008

## Scope selected for proposal · 2026-12-15

Brett Heap selected the following direction in the project conversation.

> A. Frappe administration screen for the seven existing operations, verified with synthetic browser sessions

This selects the subject of the [proposal](proposal.md). Brett Heap ratified the
[exact proposed revision](https://github.com/opensoft/openHealthHub-spec/tree/373cc42275b28cf3efd3a2b675b0a1c0d43ffb10/openspec/changes/add-frappe-administration-screen)
in the project conversation on 2026-12-15 at local specification commit
`373cc42275b28cf3efd3a2b675b0a1c0d43ffb10`.

> A. Ratify 008 as written and continue under the approved checkout exception

This covers the proposal, design, six requirements with fourteen scenarios
and the handoff gates. Spec Kit follows this decision. Qualification
requires all entry gates before tests and failing tests before each change.

## Temporary checkout exception

Brett answered the placement question in the same conversation.

> Yes, reuse the checkout for 008 only and restore 002 exactly after every run

Use the existing Linux assembly and both mounted repositories through the
Windows PowerShell launcher. Work on matching `008-frappe-administration-screen`
branches only. Preserve and verify the three 002 heads, staged entries,
file contents, modes, untracked files, ignored feature selection, Git
indexes and original stash inventory after each run. Stop on drift.
No other gate changes.

## Verified starting points

| Repository | Main commit |
| --- | --- |
| Specification | [c94bb10](https://github.com/opensoft/openHealthHub-spec/commit/c94bb1064a77d8991459d7797c23761a55513ea1) |
| Code | [6a811d0](https://github.com/opensoft/openHealthHub-code/commit/6a811d0f4d1abb8d5d9a4b36a56d839a2edf69bd) |
| Assembly | [b2a9620](https://github.com/opensoft/openHealthHub/commit/b2a962061872abed582068a57e9f499a0bc9972a) |

The [Phase 2 decisions](../add-exchange-runtime/owner-ratification.md)
and [007 admission](../verify-frappe-sessions/decision.md#t017-admission)
remain in force. External check exceptions for earlier features do not
apply to 008. The owner required failing tests first, exact 002 restoration,
unchanged QA and no merge. The original decisions reserved publication, admission,
archival and live activity for separate authorization.

## T016 publication

Brett Heap approved publication in the project conversation on 2026-12-15.

> A. I approve publishing all three 008 PRs for T016. Update the assembly pins, run hosted checks, verify private component access and report remaining blockers. Restore 002 exactly. Hold T017, keep QA unchanged and do not merge or start 009.

This authorizes the three PRs and the [hosted verification record](../../../specs/008-frappe-administration-screen/evidence.md#t016-publication-and-hosted-checks).
Admission and acceptance of any external limitations remain undecided.
No QA changes, merge, archive, live access or start of 009.
