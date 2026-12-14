# Feature 002 Route Authorization admission (T013)

Brett Heap, project owner, admitted feature 002 on 2026-12-14, effective that day.
This is a transcription of his decision in the project conversation.

> I approve T013 for feature 002 on the reviewed heads and accept the SonarCloud and Sourcery limitations. Record admission, update the assembly pins and rerun validation. Keep QA unchanged. Do not merge or start 003 yet.

## Reviewed revisions

| Pull request | Approved head | Hosted review | Passing project check |
| --- | --- | --- | --- |
| [Spec #3](https://github.com/opensoft/openHealthHub-spec/pull/3) | [`31481186debbfb61b34a345a39c74fcd948c293c`](https://github.com/opensoft/openHealthHub-spec/commit/31481186debbfb61b34a345a39c74fcd948c293c) | [Codex](https://github.com/opensoft/openHealthHub-spec/pull/3#issuecomment-7699884957) | [Strict OpenSpec and traceability](https://github.com/opensoft/openHealthHub-spec/actions/runs/49292966023/job/151664892094) |
| [Assembly #3](https://github.com/opensoft/openHealthHub/pull/3) | [`ae784c40ffacdb6201dec46ab0b3e2c9dfecbc4c`](https://github.com/opensoft/openHealthHub/commit/ae784c40ffacdb6201dec46ab0b3e2c9dfecbc4c) | [Codex](https://github.com/opensoft/openHealthHub/pull/3#issuecomment-7699918969) | [App-backed component pins](https://github.com/opensoft/openHealthHub/actions/runs/49293219589/job/151665771834) |
| [Code #1](https://github.com/opensoft/openHealthHub-code/pull/1) | [`04c55c9d0376cb0af313a00f968e80dd9d83c398`](https://github.com/opensoft/openHealthHub-code/commit/04c55c9d0376cb0af313a00f968e80dd9d83c398) | [Codex](https://github.com/opensoft/openHealthHub-code/pull/1#issuecomment-7688334794) | [Isolation and 40 tests](https://github.com/opensoft/openHealthHub-code/actions/runs/49217376430/job/151662828879) |

The reviewed assembly pins the two component revisions above. The decision
covers RA1 through RA3 within the [ratified scope](owner-ratification.md).
The follow-up specification record and assembly pin update carry this
decision forward. The reviewed code stays fixed.

The [integrated verification](../../../specs/002-route-authorization/evidence.md#integrated-verification)
covers all 73 original tests and 20 regressions. The local rerun on 2026-12-14
passed all 93, including 53 private peer checks. The hosted code job covers
40 tests. The assembly job used the read-only GitHub App to verify both
private components against their gitlinks and tree digests.

## Accepted limitations

- SonarCloud cancelled analysis because the organization exceeded its
  private lines-of-code allowance. See the [spec](https://github.com/opensoft/openHealthHub-spec/runs/151665057250),
  [assembly](https://github.com/opensoft/openHealthHub/runs/151666051596) and
  [code](https://github.com/opensoft/openHealthHub-code/runs/151410987289) checks.
- Sourcery supplied no independent result for this admission. The
  [spec](https://github.com/opensoft/openHealthHub-spec/runs/151665434928),
  [assembly](https://github.com/opensoft/openHealthHub/runs/151666541732) and
  [code](https://github.com/opensoft/openHealthHub-code/runs/151410888690) checks were skipped.

The owner accepted these gaps for 002 only. Neither service counts as a pass.
The [one-time gate 1.2 exception](002-gate-1.2-exception.md) remains limited
to the missed first-run timing. Later checks cannot establish the original
egress and expiry conditions. Future entry gates and [ADM3](specs/exchange-administration/spec.md)
backup expiry and audit disposal obligations still apply.

## Scope of admission

This closes [T013](../../../specs/002-route-authorization/tasks.md#verification)
for the isolated, synthetic loopback feature only. QA, live access, clinical
routes, direct delivery and deployments stay unchanged. Keep the pull
requests open and the Phase 2 change active. Merging and starting feature
003 require separate direction.
