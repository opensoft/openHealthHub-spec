# Feature 005 Exchange Administration admission (T017)

Brett Heap, project owner, admitted feature 005 on 2026-12-14, effective that day. This records his answer in the project conversation to the multiple-choice T017 question. He selected:

> Approve admission and accept the SonarCloud cancellations and Sourcery skips for these heads

## Approved reviewed revisions

| Pull request | Approved head | Hosted Codex review | Passing project workflow |
| --- | --- | --- | --- |
| [Specification #6](https://github.com/opensoft/openHealthHub-spec/pull/6) | [`b12aaf6daf4abf113a97e906e63f7d634dca02f5`](https://github.com/opensoft/openHealthHub-spec/commit/b12aaf6daf4abf113a97e906e63f7d634dca02f5) | [No findings](https://github.com/opensoft/openHealthHub-spec/pull/6#issuecomment-7718305372) | [Strict OpenSpec and traceability](https://github.com/opensoft/openHealthHub-spec/actions/runs/49426103008) |
| [Code #4](https://github.com/opensoft/openHealthHub-code/pull/4) | [`8064e7e89ae3a9855a93f1aa4f00e0e0f52c8029`](https://github.com/opensoft/openHealthHub-code/commit/8064e7e89ae3a9855a93f1aa4f00e0e0f52c8029) | [No findings](https://github.com/opensoft/openHealthHub-code/pull/4#issuecomment-7718302029) | [Rust, delivery and HTTPS](https://github.com/opensoft/openHealthHub-code/actions/runs/49426007540) |
| [Assembly #6](https://github.com/opensoft/openHealthHub/pull/6) | [`967353ae2575c5f7e32588bf25aba0a302e325eb`](https://github.com/opensoft/openHealthHub/commit/967353ae2575c5f7e32588bf25aba0a302e325eb) | [No findings](https://github.com/opensoft/openHealthHub/pull/6#issuecomment-7718317217) | [Private component pins](https://github.com/opensoft/openHealthHub/actions/runs/49426217613) |

The approved assembly pins the approved specification and code commits. The hosted assembly workflow fetched both private components using the dedicated read-only GitHub App and verified their gitlinks and tree digests. The follow-up specification commit records this admission. The assembly advances its specification pin to that record while keeping the approved code commit fixed.

## Evidence and accepted limitations

The [005 qualification record](../../../specs/005-exchange-administration/evidence.md) retains the entry gates, failing tests before both hosted review fixes and the final local run of 201 of 201 cases. Those comprise 165 inherited and 36 new runtime cases. The code workflow passed its independent preflight, 39 locked Rust cases, 44 PostgreSQL delivery cases, 19 HTTPS protocol cases and 34 administration cases. The 54 private profile and 11 native comparison cases passed locally.

SonarCloud analysis was cancelled on all three approved heads and produced no successful result. Sourcery skipped review because its current plan excludes these private repositories. Brett accepted both limitations for these feature 005 revisions only. Neither check counts as a pass, and this acceptance does not apply to later features or live acceptance.

## Scope and remaining decisions

This closes [T017](../../../specs/005-exchange-administration/tasks.md#verification) for [ADM1 through ADM3](specs/exchange-administration/spec.md) under the [ratified Phase 2 scope](owner-ratification.md). Admission covers disposable synthetic loopback qualification. It grants no QA change, deployment, live Frappe installation, clinical routing or site acceptance. The historical baseline tasks 4.1 and 4.2 remain documented separately, and OpenEMR task 4.3 remains deferred.

Keep all three feature 005 PRs open until Brett answers the separate merge question. Do not start feature 006 without separate direction. Do not archive the OpenSpec change as part of this admission record.
