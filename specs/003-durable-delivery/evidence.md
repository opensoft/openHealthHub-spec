# Durable Delivery evidence

Only aggregate counts, source revisions, commands and limitations are retained. No runtime records, keys or backup contents belong here.

## Entry on 2026-12-14

The project owner directed the start of 003 after the [002 disposition](../../openspec/changes/add-exchange-runtime/002-admission.md) and subsequent merges. QA and direct delivery stay unchanged. No merge or later feature was authorized.

1. Checked `git ls-remote --heads origin` in all repositories. Started a separate assembly worktree and matching 003 branches at [assembly a869c66](https://github.com/opensoft/openHealthHub/commit/a869c66e7a6d020efbfddd99ef1caf37d5e0c426), [spec 83200ce](https://github.com/opensoft/openHealthHub-spec/commit/83200ce2762b4f631a9746b8d8246608a2b3ed94) and [code 0ad3ce1](https://github.com/opensoft/openHealthHub-code/commit/0ad3ce14ec3c01286d12855d7d4bb00d89166d39). `python -B scripts/validate-pins.py` confirmed both gitlinks, both content digests and all 11 shape copies.
2. Verified [upstreams.lock.json](../../contracts/upstreams.lock.json) at SHA-256 `e53c186cb1f8990e02f30f73f8c9572ef849363ab08d3cf1ddfc8d9712d2a78d` against the merged tree. Used `git --no-replace-objects` with `rev-parse`, `ls-tree` and `show` on the locked read-only peers. Both assembly heads, four component heads and gitlinks, two canonical schemas and both implementations' copies matched before any suite.
3. Completed [read-only analysis](analysis.md) and constitution checks. The 002 exception does not apply.
4. At 13:45:52–13:46:08 UTC, before the first regression or feature suite, ran `python -I code/ci/delivery.py --preflight` on the native Docker builder. Both isolated invocations verified non-root, read-only root, memory-only private temporary storage, only loopback, no external IPv4 or IPv6 routes and PID 1 timeout. Fresh disposable signing trust rejected the previous signature. File canaries verified teardown, the 24-hour deadline and the day-30 export boundary with a controlled clock. A separate five-second watchdog terminated an abandoned child with live canaries and the container and mounts disappeared. The hard runtime deadline is 300 seconds. No persistent exports are enabled. These are preflight controls, separate from later restore exercises and the full ADM3 disposition.
5. At 13:46:25 UTC started the first inherited tests with the [002 procedure](../002-route-authorization/quickstart.md). Checked all 27 build inputs against the code merge archive. The 4 checker, 4 isolation and 31 authorization cases passed at 13:46:45. A Docker transport reset stopped the first comparison image build before execution. The identical comparison rerun from 13:47:06 to 13:47:36 repeated the watchdog and namespace checks, verified both locked peer assemblies, their four pins and both schemas, and passed 45 upstream, 8 comparison and 1 watchdog case. All 93 inherited cases passed, including the original 57. Direct delivery, QA, site data and grants remain untouched.

## Failing acceptance tests before delivery behavior

- Committed the 18 scenarios first at code `5244f363c74f9adfa9dd4e6d639b442e6cf7501f`. An isolated `cargo test --locked --offline --test delivery --no-run` stopped at E0432 for the missing crate. This is a compilation observation only.
- At code `881a1393553d47ce8d2d58ff6c43c4ffcf1e6986`, `python -I code/ci/delivery.py` repeated preflight, initialized disposable PostgreSQL 15, authenticated loopback test actors and ran all 18 executable cases. Zero passed. Five DD1, five DD2, four DD3 and four DD4 cases failed at the unimplemented operation boundary. No delivery logic existed at this point. Later assertions behind those boundaries still needed to execute.

## Review and requalification

The first implementation passed 16 of 18. A queued correction was permanently held behind its valid predecessor. The recovery fixture lacked an explicit read grant. The corrected fixture also checks that receipt-only authority cannot consume a read.

Local review covered persistence, concurrency, authority, contract mapping, cleanup, performance, traceability and reproducibility. Added negative cases before corrections. Runs progressed from 18/27 to 18/30 and 18/32 at code `bb04cd48bb73b34b62281d1bbbbaf6ad5b4832a5`. The latter reproduced partial multi-recipient intake, a conflicting source before its first sweep, incomplete fan-out holds, modified event content, transferable leases, disputed ancestry, clock jumps, resumed grants crossing a link change or loss of evidence, incorrect pending-chain recovery and orphaned receipt evidence. A follow-up 29/32 exposed mismatched approval keys. The final rerun passed all 32.

- [Code aa928f5](https://github.com/opensoft/openHealthHub-code/commit/aa928f574510af3b24f8fe5994a8d3c1ca7b5621) passed `python -I code/ci/delivery.py` with independent preflight, locked builds, formatting and Clippy with warnings denied. All 32 PostgreSQL cases ran, with none ignored.
- `python -I code/ci/validate.py` also passed the 39 inherited Rust cases after extending the shared authority to revalidate a group under the same run lock. The original 53 private peer cases and watchdog passed at entry. The checker, original contracts and comparison inputs stayed unchanged.
- The simulated Docker disconnect and the three specification trace mutations failed before their fixes and passed afterward. Run `python -IB code/ci/test_delivery.py` and `python -IB spec/ci/test_trace.py`. The latter covers a lost mapping, an unknown reference and an invalid story.
- Traceability covers 10 functional requirements, five success criteria, 17 tasks and four stories for 003. Run [the quickstart](quickstart.md) for strict OpenSpec, assembly checks and the earlier feature suites.

## Hosted review on 2026-12-14

[Code review on aa928f5](https://github.com/opensoft/openHealthHub-code/pull/2#discussion_r4914472552) identified a DD1 and DD4 interruption. A source transaction could commit before its first successful sweep. Comparison required an existing delivery for every intent, so even an unrelated acknowledged route could remain paused.

- Verified the assembly pins, locked upstream revisions and schemas, then repeated the isolation, expiry and fresh trust preflight before regression testing.
- [Tests only](https://github.com/opensoft/openHealthHub-code/commit/9a277c2458a9248225f1e722a6b3ec6bb70ab8bd) ran against the reviewed implementation. Three of 36 cases failed with `Conflict` at comparison. They covered the interrupted first send, a second destination alongside a prior acceptance, and a chain of unsent revisions. The guard against gaps, contradictory records and orphan receipts passed.
- [Recovery correction](https://github.com/opensoft/openHealthHub-code/commit/9bbf45178b09f4e5f9110fd91338c43fdfef5766) records intake progress in the independent witness and reconstructs verified unsent work inside the paused comparison transaction. The original IDs survive repeated comparison. Approval remains scoped to the current route and generation. A conflict rolls back reconstruction.
- `python -I code/ci/delivery.py` passed all 36 PostgreSQL cases with no skips. The 39 inherited Rust tests, launcher regression and three trace mutations also passed. T017 was open at this point.

### Direct intake

[Follow-up review on 9bbf451](https://github.com/opensoft/openHealthHub-code/pull/2#discussion_r4914610782) identified a second interruption. Direct intake could commit without source or witness history, making the resulting delivery unverifiable on restore.

- A builder connection timeout stopped the first attempt before test execution. The [test-only revision](https://github.com/opensoft/openHealthHub-code/commit/121dc74f5ba47c9b9a4fd753c6476c5e7183cbbb) then ran 40 cases. All four new cases failed. A lost response after direct intake and a batch with one prior intent both failed comparison. Intake accepted an unavailable source and a conflicting event.
- [The correction](https://github.com/opensoft/openHealthHub-code/commit/131569696a5643b19d99e9f245e1fc152b8b6ec7) checks all destinations against available source evidence before creating any new intent. For direct intake, publisher authorization covers both the journal and the queue in one transaction. Restore still requires agreement with the independent witness and approvals remain per route.
- The isolated PostgreSQL rerun passed 40 of 40, including the original 32. Formatting, Clippy and the independent preflight passed. The owner had not yet admitted 003.

### Retry authority

[Review on 1315696](https://github.com/opensoft/openHealthHub-code/pull/2#discussion_r4914707325) identified a DD2 race between the operator check and release of a retry lease. The [regression](https://github.com/opensoft/openHealthHub-code/commit/3c7f2c0b099356d65f0f6c84d15f1578e1eb028c) holds the witness write in disposable PostgreSQL, waits for the blocked transaction and revokes just the operator. The original implementation issued the lease with the operator revoked. The other 40 cases passed.

The [fix](https://github.com/opensoft/openHealthHub-code/commit/6d3e670fb0476974b46fa86234866e4bbe23503f) revalidates the operator and worker together at commit. The isolated rerun passed 41 of 41 cases. The second and third attempts both roll back to the retry queue on revocation. A current operator can then authorize the same attempt without losing a token.

### Resume approval

[Review on 6d3e670](https://github.com/opensoft/openHealthHub-code/pull/2#discussion_r4914878896) found a DD4 race while resume waits for a locked hub row. The [regression](https://github.com/opensoft/openHealthHub-code/commit/a382dd79be3a7f6a4fa5b1b1a91b4fe0f20ff026) revoked the publisher and the designated approver separately during that wait. The former correctly blocked resume. The latter allowed approval, giving one failure in 42 cases.

The [correction](https://github.com/opensoft/openHealthHub-code/commit/b366a12f7af4bfda82b3be2dbf12525f590f81d6) verifies both identities in the same trust domain and publishes scoped approval under its release lock. The isolated run passed all 42 cases. Revoking either identity during the wait prevents approval and leaves the queued work paused. T017 remained on hold during review.

## Limits and admission

The tests use real local PostgreSQL transactions, regenerated loopback credentials and isolated synthetic actors. Interruptions are injected immediately before commit or after commit before returning. A fresh sender recovers journaled intents within the same disposable controller. Restore replaces the encrypted logical hub snapshot while the peers, independent witness and key custody remain outside it. Destruction of the controller retires the run. This does not establish recovery after loss of the entire cluster or key custody.

No site credentials, clinical facts, native API parity, production retention or QA deployment are involved. Clock probes use disposable canaries. No runtime audit exports are retained. The full ADM3 exercise remains separate. The [T017 decision](../../openspec/changes/add-exchange-runtime/003-admission.md) records the reviewed heads, checks and accepted limitations.

## Integrated verification

On 2026-12-14, all 135 local acceptance cases passed. The 93 inherited cases comprise 39 Rust cases, 45 upstream tests, eight comparison tests and the isolated watchdog case. The 42 delivery cases include the original 32 and ten regressions added during hosted review. The launcher cleanup and three specification trace tests also passed. The [quickstart](quickstart.md) gives the commands and isolation requirements.

Hosted validation verified both private pins, strict OpenSpec and traceability, isolation, Rust and PostgreSQL delivery. The 53 private peer cases ran locally. The four code findings above were resolved and all three final reviews were clean. Brett Heap admitted 003 on the reviewed heads and accepted the cancelled SonarCloud analyses and skipped Sourcery reviews for this feature only. Leave the PRs open, keep QA unchanged and do not start 004.
