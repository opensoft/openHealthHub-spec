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
At publication, admission and acceptance of external limitations were pending.
No QA changes, merge, archive, live access or start of 009.

## T017 admission

On 2026-12-15 Brett Heap, the project owner, approved T017 in the project
conversation on the three reviewed revisions below.

> I approve T017 on the reviewed 008 heads and accept the SonarCloud and Sourcery limitations for 008 only. Record admission, update assembly pins and rerun validation. Restore 002 exactly. Keep QA unchanged. Do not merge or start 009.

### Reviewed revisions

| Pull request | Admitted commit | Passing project check | SonarCloud | Sourcery |
| --- | --- | --- | --- | --- |
| [Specification #9](https://github.com/opensoft/openHealthHub-spec/pull/9) | [`6c184bdcec1aafd716c7fceee16c42f250413f3d`](https://github.com/opensoft/openHealthHub-spec/commit/6c184bdcec1aafd716c7fceee16c42f250413f3d) | [OpenSpec and traceability](https://github.com/opensoft/openHealthHub-spec/actions/runs/49667506299/attempts/1) | [Passed](https://github.com/opensoft/openHealthHub-spec/runs/152982616996) | [Skipped](https://github.com/opensoft/openHealthHub-spec/runs/152982397959) |
| [Code #7](https://github.com/opensoft/openHealthHub-code/pull/7) | [`d2db10362d46ca4e924e50c9857adfd3c8f51a34`](https://github.com/opensoft/openHealthHub-code/commit/d2db10362d46ca4e924e50c9857adfd3c8f51a34) | [Rust, delivery and exchange](https://github.com/opensoft/openHealthHub-code/actions/runs/49666377815/attempts/1) | [Cancelled](https://github.com/opensoft/openHealthHub-code/runs/152978781532) | [Skipped](https://github.com/opensoft/openHealthHub-code/runs/152978405223) |
| [Assembly #9](https://github.com/opensoft/openHealthHub/pull/9) | [`f879b1d36132add3ab145f13f63915244a47dac1`](https://github.com/opensoft/openHealthHub/commit/f879b1d36132add3ab145f13f63915244a47dac1) | [Private component pins](https://github.com/opensoft/openHealthHub/actions/runs/49667618262/attempts/1) | [Passed](https://github.com/opensoft/openHealthHub/runs/152983188383) | [Skipped](https://github.com/opensoft/openHealthHub/runs/152982785065) |

The [assembly check](https://github.com/opensoft/openHealthHub/actions/runs/49667618262/job/152982821404)
used the read-only GitHub App to fetch both private component commits.
It checked both gitlinks, recomputed both tree digests and verified all
11 protected files. The admission record advances the specification pin
only. The approved code revision and its tree digest stay fixed.

### Scope and limits

This completes [OpenSpec 3.5](tasks.md#3-qualification-and-disposition)
and [Spec Kit T017](../../../specs/008-frappe-administration-screen/tasks.md#verification).
The [evidence](../../../specs/008-frappe-administration-screen/evidence.md#t017-admission)
covers the installed Frappe administration screen, seven existing operations
and two synthetic tenants under the verified browser and isolation conditions.
The installed checks and local reviews remain distinct from hosted checks.

Brett accepted two limitations for 008 only. The code SonarCloud analysis
ended cancelled with zero annotations and no verified passing quality gate.
The specification and assembly quality gates passed. Sourcery skipped all
three private repositories under its public-only plan. This decision grants
no exception for another feature or for a change in runtime behavior.

The [006 disposition](../assess-openemr-read-only/006-admission.md) remains
in force. OpenEMR 8.6.0 remains ineligible on the assessed interface.
This decision grants no clinical access, routing, deployment, QA change,
merge, archive or authority to start feature 009.
