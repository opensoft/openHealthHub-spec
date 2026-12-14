# Exchange API evidence

## Entry · 2026-12-14

The owner directed 004 after [003 admission](../../openspec/changes/add-exchange-runtime/003-admission.md) and the merges. Separate assembly worktree with matching 004 component branches. Explicit SPECIFY_FEATURE=004-exchange-api and SPECIFY_FEATURE_DIRECTORY=spec/specs/004-exchange-api. [Ratified scope](../../openspec/changes/add-exchange-runtime/owner-ratification.md) and [read-only analysis](analysis.md). No exception requested or inherited.

| Verified main | Commit |
| --- | --- |
| opensoft/openHealthHub | [2b7f1f88ed7fe8a0a565b94d44a340bcb64a58b0](https://github.com/opensoft/openHealthHub/commit/2b7f1f88ed7fe8a0a565b94d44a340bcb64a58b0) |
| opensoft/openHealthHub-spec | [d5225e092bdc7cebfea4ddad0189ce53d1c0d412](https://github.com/opensoft/openHealthHub-spec/commit/d5225e092bdc7cebfea4ddad0189ce53d1c0d412) |
| opensoft/openHealthHub-code | [ea69e66c14fb5891f42214485bbcf29a7ca8df8e](https://github.com/opensoft/openHealthHub-code/commit/ea69e66c14fb5891f42214485bbcf29a7ca8df8e) |

Before any acceptance test, git ls-remote and gitlink checks agreed. `python -B scripts/validate-pins.py` recomputed both tree digests and checked the shape files. Compared [upstream lock](../../contracts/upstreams.lock.json) bytes to the merged spec and checked two native heads, four gitlinks and component heads, and both schemas against the canonical files and both code copies. Lock SHA-256 `e53c186cb1f8990e02f30f73f8c9572ef849363ab08d3cf1ddfc8d9712d2a78d`. [Mapping](../../contracts/v1/openchart-mapping.json) SHA-256 `b29b3169874e0e5a372c8af6e90874ef360c635d81a443667d8891a5ee01168b`. The ratified API requirements and profile compare byte-for-byte.

At 16:19:37–16:19:52 UTC `python -I code/ci/delivery.py --preflight` passed in this worktree. Non-root read-only disposable namespace, loopback only, IPv4 and IPv6 egress denied, fresh trust rejected a prior signature. PID 1 expired the abandoned run with live canaries and removed its volatile mounts. Independent clock checks passed teardown, the 24-hour maximum and day 30. No site or QA activity. Only aggregate results retained.

## Inherited baseline

16:26:10–16:27:46 UTC, after the gate commit 98de307 and before any new runtime test or implementation. Ran the [inherited commands](../003-durable-delivery/quickstart.md) at merged code ea69e66. All 135 passed (39 Rust, 42 delivery, 1 watchdog, 45 pinned native, 8 comparison). The original 57 are included. The launcher cleanup and three trace mutations passed separately. Private peer objects were streamed to an isolated disposable runner with the unchanged lock. No private repositories were added to an image.

## Failing tests before implementation

- At spec b98d4d5, `python -IB spec/ci/test_trace.py` failed both new mutations. A missing reference and an impossible 004 story passed unchecked. The prior three passed.
- At code 2f65a2d, after repeating the independent entry preflight, copied tests only onto the unmodified Dockerfile.delivery gate stage. Ran `python3 -I /retention.py` and from /tests `python3 -B -m unittest -v test_exchange test_native` under the isolated launcher. All 12 public-contract and 8 native scenarios failed the explicit missing running service assertion. This initial red run established service absence, not separate behavioral failures. No endpoint, pilot adapter or trace implementation had been added.

## Local pre-PR review and focused failures

On a288a98 all 12 protocol and 8 native cases passed after bounding oversized request draining and writing one complete error response. The earlier run lost its no-store header on an invalid body. Reviewed against the three merged bases using local architecture, performance, authorization, QA, static analysis, contract, persistence, reliability and maintenance checks.

At 9b29aff the expanded private run failed seven protocol cases (eight failed assertions including both discovery and status) and three native cases. Reproduced pending successor starvation, ambiguous native commit, adapter deadline overrun, missing grant rechecks, two conflict fences, validation after lookup, silent direct substitution, lost confirmation and source version drift after signing. At 9ee1e24 the separate bad-archive regression proved the protocol runner could start before private input verification. Each failing test preceded its fix.

## Local completion · 2026-12-14

Code [59e6647](https://github.com/opensoft/openHealthHub-code/commit/59e6647e2c69bc2627fd93efbf32f25258cdae4c) follows the [initial failing cases](https://github.com/opensoft/openHealthHub-code/commit/2f65a2da2a68e4913e594157b01089b144d1ba00), [behavioral regressions](https://github.com/opensoft/openHealthHub-code/commit/9b29affdb4d74ef17ee076dcf2dccd0a2c4f95d3) and [ordering test](https://github.com/opensoft/openHealthHub-code/commit/9ee1e24d8c9043126ebe25d31218764c970f2aaa). See the [reproduction commands](quickstart.md).

| Local qualification | Passed | Evidence boundary |
| --- | ---: | --- |
| Locked Rust and authorization | 39 | Isolated build, formatting and lint |
| PostgreSQL delivery and recovery | 42 | DD1–DD4 with isolation and expiry repeated |
| Watchdog, native and comparison baseline | 54 | 1 + 45 + 8 on unchanged locked objects |
| Running 004 protocol | 19 | Actual TLS and PostgreSQL with private callback fixtures |
| Running 004 native comparison | 11 | Independent pinned pairs and live Rust service |
| Total runtime | 165 | All 135 inherited plus 30 new |

The final combined exchange run verified private pins before either suite. Also passed both launcher regressions, five spec trace mutations and two assembly path tests separately. Strict OpenSpec 1.12.0 passed both changes and the active change individually. Transient Docker builder connection failures were retried without restarting the environment. A closed-pipe cleanup error after intentionally retiring a timed-out pilot was corrected before the passing rerun.

### Review disposition

- Disputed submissions now reach the durable conflict fence only after independent verification. Ancestry is checked before consumption. Waiting successors resume after acknowledgment. A lost native reply permits lookup under the original lease without a second dispatch.
- The original absolute deadline extends through the adapter call. A hung adapter retires the run. Validate request formats before lookup and recheck permission before discovery and status release.
- Pilot selection is explicit. Native reads check current confirmation, the complete snapshot and the recipient revision again through acceptance. Negative cases assert that even the HTTP result contains no facts. Mismatched peer inputs stop qualification.
- For each path the confirmed final yielded one current review. Correction held it and required a fresh read for the replacement. Exact withdrawal held the replacement. Each submitted case yielded correction or void review. Both paths had three successful actions and zero pending deliveries, edges or unresolved withdrawals. Repeating delivery and receipt caused no duplicate effect. The synthetic harness has no charge, submission or submitted-work write interface.

### Limits

One synthetic relationship per disposable service. The 003 ledger tests recovery independently. No restart under a new trust domain can resurrect the pilot. No live acceptance or site configuration. Hosted code tests deliberately exclude the private peer archives. The T016 record below covers the first assembled revision and hosted readback. The owner made a separate T017 decision after hosted review. No prior feature exception or external-check waiver carries forward.

## T016 · Hosted review and assembly verification · 2026-12-14

The first assembly update advanced both component pins and both tree digests in [one commit](https://github.com/opensoft/openHealthHub/commit/ebda075f84a560c7c0f72d3b5c1f171632f3f47b). GitHub Actions fetched the private components with the existing read-only App. Both gitlinks and tree digests matched. Hosted Codex reported no findings for each exact head below. No implementation change or additional regression was needed for these reviews.

| Component | Reviewed commit | Hosted Codex receipt | Project validation |
| --- | --- | --- | --- |
| [openHealthHub-spec #5](https://github.com/opensoft/openHealthHub-spec/pull/5) | [`f9f7f0ebaf6f1aeb12b154c5ae0dac7fc4fafc23`](https://github.com/opensoft/openHealthHub-spec/commit/f9f7f0ebaf6f1aeb12b154c5ae0dac7fc4fafc23) | [No findings](https://github.com/opensoft/openHealthHub-spec/pull/5#issuecomment-7708509581) | [Strict OpenSpec and traceability](https://github.com/opensoft/openHealthHub-spec/actions/runs/49339467967/attempts/1) |
| [openHealthHub-code #3](https://github.com/opensoft/openHealthHub-code/pull/3) | [`59e6647e2c69bc2627fd93efbf32f25258cdae4c`](https://github.com/opensoft/openHealthHub-code/commit/59e6647e2c69bc2627fd93efbf32f25258cdae4c) | [No findings](https://github.com/opensoft/openHealthHub-code/pull/3#issuecomment-7708526398) | [Rust, delivery and HTTPS](https://github.com/opensoft/openHealthHub-code/actions/runs/49339494966/attempts/1) |
| [openHealthHub #5](https://github.com/opensoft/openHealthHub/pull/5) | [`ebda075f84a560c7c0f72d3b5c1f171632f3f47b`](https://github.com/opensoft/openHealthHub/commit/ebda075f84a560c7c0f72d3b5c1f171632f3f47b) | [No findings](https://github.com/opensoft/openHealthHub/pull/5#issuecomment-7708508613) | [Private component pins](https://github.com/opensoft/openHealthHub/actions/runs/49339649564/attempts/1) |

The hosted code run used self-contained protocol fixtures. The private native qualification is separate. SonarCloud cancelled analysis on all three original heads. Sourcery skipped private-repository review under the organization's current plan. Both limitations were open at T016.

This record completes T016 for the listed revisions. Recheck the specification and assembly after advancing the spec pin to this evidence. The T017 record below identifies the final reviewed heads.

## T017 · Owner admission · 2026-12-14

Brett Heap [admitted 004](../../openspec/changes/add-exchange-runtime/004-admission.md) on the final reviewed specification, code and assembly revisions. He accepted the SonarCloud and Sourcery limitations for those revisions only. QA and deployment settings remain unchanged. The three PRs stay open and feature 005 remains on hold.
