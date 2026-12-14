# Feature 003 Durable Delivery admission (T017)

Brett Heap, project owner, admitted feature 003 on 2026-12-14, effective that day.
This records his decision in the project conversation.

> I approve T017 for feature 003 on the reviewed heads and accept the SonarCloud and Sourcery limitations. Record admission, update the assembly pins and rerun validation. Keep QA unchanged. Do not merge or start 004 yet.

## Reviewed revisions

| Pull request | Approved head | Hosted review | Passing project checks |
| --- | --- | --- | --- |
| [Spec #4](https://github.com/opensoft/openHealthHub-spec/pull/4) | [`8da5080225917268786deadee0274abcae671fe5`](https://github.com/opensoft/openHealthHub-spec/commit/8da5080225917268786deadee0274abcae671fe5) | [Codex](https://github.com/opensoft/openHealthHub-spec/pull/4#issuecomment-7703267642) | [Strict OpenSpec and traceability](https://github.com/opensoft/openHealthHub-spec/actions/runs/49315433245/job/151744041996) |
| [Code #2](https://github.com/opensoft/openHealthHub-code/pull/2) | [`b366a12f7af4bfda82b3be2dbf12525f590f81d6`](https://github.com/opensoft/openHealthHub-code/commit/b366a12f7af4bfda82b3be2dbf12525f590f81d6) | [Codex](https://github.com/opensoft/openHealthHub-code/pull/2#issuecomment-7703284118) | [Preflight](https://github.com/opensoft/openHealthHub-code/actions/runs/49315355258/job/151743762165), [Rust](https://github.com/opensoft/openHealthHub-code/actions/runs/49315355258/job/151744176077), [Delivery](https://github.com/opensoft/openHealthHub-code/actions/runs/49315355258/job/151744176051) |
| [Assembly #4](https://github.com/opensoft/openHealthHub/pull/4) | [`36a7e31bbc02c59d3e22d29d17254daca87c0b19`](https://github.com/opensoft/openHealthHub/commit/36a7e31bbc02c59d3e22d29d17254daca87c0b19) | [Codex](https://github.com/opensoft/openHealthHub/pull/4#issuecomment-7703386692) | [Private component pins](https://github.com/opensoft/openHealthHub/actions/runs/49316200084/job/151746763583) |

The reviewed assembly pins both approved components. Its check used the
read-only GitHub App to verify both private gitlinks and tree digests.
The follow-up spec commit records this decision and the assembly advances
the spec pin to that record. The approved code remains fixed.

## Evidence and accepted limitations

The [test record](../../../specs/003-durable-delivery/evidence.md) covers
135 local acceptance cases, including 93 inherited and 42 delivery cases.
The inherited set includes 53 private peer checks and one watchdog case.
Hosted code validation covered the watchdog, 39 Rust cases, 42 delivery
cases and the launcher cleanup regression. All four review findings were
resolved. Codex reported no further findings on the three heads above.

| External check | Spec | Code | Assembly |
| --- | --- | --- | --- |
| SonarCloud | [Cancelled](https://github.com/opensoft/openHealthHub-spec/runs/151744648859) | [Cancelled](https://github.com/opensoft/openHealthHub-code/runs/151744297357) | [Cancelled](https://github.com/opensoft/openHealthHub/runs/151747220566) |
| Sourcery | [Skipped](https://github.com/opensoft/openHealthHub-spec/runs/151744073503) | [Skipped](https://github.com/opensoft/openHealthHub-code/runs/151743770148) | [Skipped](https://github.com/opensoft/openHealthHub/runs/151746737758) |

SonarCloud produced no successful analysis. Sourcery reported that the
private repositories lack access. The owner accepted these gaps for 003
only. Neither service counts as a pass. The feature met its own entry gates
without the [002 timing exception](002-gate-1.2-exception.md).

## Scope of admission

This closes [T017](../../../specs/003-durable-delivery/tasks.md#verification)
for [DD1 through DD4](specs/durable-delivery/spec.md) under the
[ratified scope](owner-ratification.md). It covers the disposable synthetic
loopback pilot only. Recovery assumes the controller, witness, peers and
keys survive restoration of the hub snapshot.

Keep QA, live access, clinical routes, direct delivery and deployments
unchanged. Leave the three PRs unmerged and the Phase 2 change active.
Starting feature 004 and merging require separate direction.
