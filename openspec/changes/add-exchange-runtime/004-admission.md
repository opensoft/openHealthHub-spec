# Feature 004 Exchange API admission (T017)

Brett Heap, project owner, admitted feature 004 on 2026-12-14, effective that day.
This records his decision in the project conversation.

> I approve T017 for feature 004 on the reviewed heads and accept the SonarCloud and Sourcery limitations. Record admission, update the assembly pins and rerun validation. Keep QA unchanged. Do not merge or start 005 yet.

## Reviewed revisions

| Pull request | Approved head | Hosted Codex review | Passing project checks |
| --- | --- | --- | --- |
| [Specification #5](https://github.com/opensoft/openHealthHub-spec/pull/5) | [`49c7f1b80c022f6fbf40cec23a807e6c5b36df66`](https://github.com/opensoft/openHealthHub-spec/commit/49c7f1b80c022f6fbf40cec23a807e6c5b36df66) | [No findings](https://github.com/opensoft/openHealthHub-spec/pull/5#issuecomment-7708728555) | [Strict OpenSpec and traceability](https://github.com/opensoft/openHealthHub-spec/actions/runs/49354144509/job/151883232396) |
| [Code #3](https://github.com/opensoft/openHealthHub-code/pull/3) | [`59e6647e2c69bc2627fd93efbf32f25258cdae4c`](https://github.com/opensoft/openHealthHub-code/commit/59e6647e2c69bc2627fd93efbf32f25258cdae4c) | [No findings](https://github.com/opensoft/openHealthHub-code/pull/3#issuecomment-7708526398) | [Preflight](https://github.com/opensoft/openHealthHub-code/actions/runs/49339494966/job/151880385148), [Rust](https://github.com/opensoft/openHealthHub-code/actions/runs/49339494966/job/151880859677), [HTTPS](https://github.com/opensoft/openHealthHub-code/actions/runs/49339494966/job/151880859700), [Delivery](https://github.com/opensoft/openHealthHub-code/actions/runs/49339494966/job/151880859736) |
| [Assembly #5](https://github.com/opensoft/openHealthHub/pull/5) | [`7d650cb44202da14fe9246bcb7afbfd0e439d819`](https://github.com/opensoft/openHealthHub/commit/7d650cb44202da14fe9246bcb7afbfd0e439d819) | [No findings](https://github.com/opensoft/openHealthHub/pull/5#issuecomment-7708858663) | [Private component pins](https://github.com/opensoft/openHealthHub/actions/runs/49355045234/job/151886443010) |

The approved assembly pins the specification and code above. Its hosted
check fetched both private components through the existing read-only GitHub
App and verified the gitlinks and tree digests. The follow-up specification
commit records this decision. The assembly advances its specification pin
to that record and retains the approved code commit.

## Evidence and accepted limitations

The [004 evidence](../../../specs/004-exchange-api/evidence.md) covers 165
local runtime cases. The 135 inherited cases passed alongside 19 HTTPS
protocol cases and 11 private native comparison cases. The direct and hub
paths each finished with three accepted receipts, zero pending deliveries
and matching review decisions through correction and withdrawal. Hosted
validation exercised the service with protocol fixtures. The pinned private
peer comparison ran locally.

| External check | Specification | Code | Assembly |
| --- | --- | --- | --- |
| SonarCloud | [Cancelled](https://github.com/opensoft/openHealthHub-spec/runs/151883522543) | [Cancelled](https://github.com/opensoft/openHealthHub-code/runs/151830753438) | [Cancelled](https://github.com/opensoft/openHealthHub/runs/151886903465) |
| Sourcery | [Skipped](https://github.com/opensoft/openHealthHub-spec/runs/151883201003) | [Skipped](https://github.com/opensoft/openHealthHub-code/runs/151830466235) | [Skipped](https://github.com/opensoft/openHealthHub/runs/151886429933) |

SonarCloud produced no successful analysis. Sourcery's plan excluded these
private repositories. The owner accepted both limitations for the reviewed
004 revisions only. Neither check counts as a pass.

## Scope of admission

This closes [T017](../../../specs/004-exchange-api/tasks.md#verification)
for [API1 through API3](specs/exchange-api/spec.md) under the
[ratified Phase 2 scope](owner-ratification.md). Admission covers the
disposable synthetic loopback pilot only. It grants no live access,
deployment or site acceptance.

Keep QA, direct delivery and clinical routes unchanged. Leave all three
PRs unmerged and the OpenSpec change active. Merging and starting
feature 005 require separate direction.
