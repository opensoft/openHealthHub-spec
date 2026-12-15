# 005 qualification record Ã‚Â· 2026-12-14

## Scope and selection

The owner directed Exchange Administration from the verified 004 merges and authorized three PRs for hosted checks only. No QA change, merge, site connection or deployment. [Ratified decisions](../../openspec/changes/add-exchange-runtime/owner-ratification.md), [analysis](analysis.md) and [004 admission](../../openspec/changes/add-exchange-runtime/004-admission.md). No prior exception or external limitation acceptance is inherited.

| Repository | Verified main |
| --- | --- |
| opensoft/openHealthHub | [3feb362bdd511dce0e7b38dd5a95b0f7c38c569c](https://github.com/opensoft/openHealthHub/commit/3feb362bdd511dce0e7b38dd5a95b0f7c38c569c) |
| opensoft/openHealthHub-spec | [833df01f9b0097535a082e616c128a907012cbb0](https://github.com/opensoft/openHealthHub-spec/commit/833df01f9b0097535a082e616c128a907012cbb0) |
| opensoft/openHealthHub-code | [77d932eb3dfa818e8f993272efc7ee5596108169](https://github.com/opensoft/openHealthHub-code/commit/77d932eb3dfa818e8f993272efc7ee5596108169) |

## Before the first acceptance run

Selected `SPECIFY_FEATURE=005-exchange-administration` and `SPECIFY_FEATURE_DIRECTORY=spec/specs/005-exchange-administration` in a dedicated assembly worktree and matching component branches. Spec Kit specification, clarification, design, tasks and read-only coverage review completed. All four checklist items passed. Verified constitution 1.0.0 before and after design. The capability files agree byte-for-byte with ratified revision 7f370b81ecaf133b2f05d955436c6be456d7cfc7.

From 22:15:15 to 22:15:42 UTC on December 14, 2026, `git ls-remote` agreed on all three tips, `python -B scripts/validate-pins.py` verified both gitlinks, tree digests and 11 shape files. Checked all six bare Git heads, four upstream gitlinks and both native schemas in both code trees against canonical openPractice bytes. [Lock](../../contracts/upstreams.lock.json) SHA-256 `e53c186cb1f8990e02f30f73f8c9572ef849363ab08d3cf1ddfc8d9712d2a78d`. [Mapping](../../contracts/v1/openchart-mapping.json) SHA-256 `b29b3169874e0e5a372c8af6e90874ef360c635d81a443667d8891a5ee01168b`. Both agreed with the verified spec and independent code pins.

`python -IB code/ci/delivery.py --preflight` passed in a non-root, read-only namespace. Loopback worked, IPv4 and IPv6 egress were unavailable. Fresh trust rejected a prior signature. The clock probe verified teardown, 24 hours and day 30. The independent watchdog expired a deliberately abandoned process with its canaries and the volatile namespace disappeared. The first inherited acceptance run began at 22:15:48 UTC. See [commands and boundaries](quickstart.md). Only aggregate results are retained.

## Baseline

Before changing the runtime or tests the 165 inherited cases passed. The isolated watchdog, private peer and comparison checks were 1 + 45 + 8. Locked Rust checks were 4 + 31 + 4. PostgreSQL delivery passed 42. The combined 004 protocol and native comparison passed 19 + 11, ending at 22:18:53 UTC. The two launcher checks passed separately.

## Red checkpoints

[Code 9c0f5e7](https://github.com/opensoft/openHealthHub-code/commit/9c0f5e7891124de32ffa28115578264949086138) contains the new tests and fixture changes only. `python -IB code/ci/exchange.py` passed all 19 earlier protocol cases and failed all 16 administration cases. The pilot started enabled, had no management operations, client or irreversible custody interface. Several scenarios stopped at their first missing draft prerequisite. In the locked Docker build stage, `cargo test --no-run --offline --locked --test delivery` failed E0599 for missing Ledger::recovery_audit. [Spec c2e2846](https://github.com/opensoft/openHealthHub-spec/commit/c2e284629688163550e6b6f4bc30b2de67230a61) failed the two new mutations under `python -IB spec/ci/test_trace.py` because 005 was absent from the checker. These failures preceded implementation.

## Local review and additional red checkpoints

Local review covered the contract, correctness, reliability, test coverage, maintainability, project conventions, performance, static checks and control boundaries. Findings were exercised against the candidate before correction.

- [3c3fc16](https://github.com/opensoft/openHealthHub-code/commit/3c3fc165c0006f47f397f72e151db3d32387895e) failed two cases for the session channel and an unsent lease during pause. Both passed after [2f00e5f](https://github.com/opensoft/openHealthHub-code/commit/2f00e5ffbc944f5219ed3bf1c7d9f3c1b9924898).
- [331db1f](https://github.com/opensoft/openHealthHub-code/commit/331db1ffa159ade51328cfd615fa03de751efc7e) added twelve administration cases and one delivery case. Six of the first seven failed on unregistered access, journal limits, malformed client results or pause during a partial request or database wait. The historical case already passed. Unknown retry, receipt recovery, interrupted input and expired operator checks failed. One initial TLS setup error on the absence case was excluded as behavioral evidence. The isolated repeat failed at its expected assertion. The delivery run passed 43 and failed one unrecordable restore.
- [445283d](https://github.com/opensoft/openHealthHub-code/commit/445283dbcd8931957b05f582a57fc2b4e6abcd10) rechecks authority at commit, reserves journal capacity, isolates control requests and reconciles expired work with receiver evidence. A partial adapter response ends the session. The Frappe method checks the user and validates the response projection. No run credentials or private input were published.

### Fixture timing regression

After the local review fixes, one of 60 fresh pilot sessions failed certificate verification during bootstrap. The same sample measured two backward wall-clock corrections, up to 1.124 seconds. [a78d36b](https://github.com/opensoft/openHealthHub-code/commit/a78d36b97199fee77a11d52d7562d1552f90acdb) reproduced the issue with a two-second offset using OpenSSL verification against newly issued synthetic certificates. [f240064](https://github.com/opensoft/openHealthHub-code/commit/f24006435c45865af277337b4df58cd6035e809c) gives the entire disposable chain the same validity window as the Rust test fixture, from one minute before creation to five minutes after creation. The new test and all three previously affected scenarios passed together. The runtime TLS verifier, absolute deadlines, monotonic grant expiry and watchdog are unchanged. No automatic retry or skipped case.

## Initial local qualification

Final results for [code f240064](https://github.com/opensoft/openHealthHub-code/commit/f24006435c45865af277337b4df58cd6035e809c) using the [reproduction steps](quickstart.md) and unchanged pinned contracts.

| Suite | Inherited | Added | Passed |
| --- | ---: | ---: | ---: |
| Isolated watchdog, private profile and comparison | 54 | 0 | 54 |
| Locked Rust qualification | 39 | 0 | 39 |
| Durable delivery with PostgreSQL | 42 | 2 | 44 |
| Running HTTPS protocol | 19 | 0 | 19 |
| Private native comparison | 11 | 0 | 11 |
| Exchange Administration | 0 | 31 | 31 |
| Total | 165 | 33 | 198 |

Separate checks passed for both launchers, formatting and lint, seven traceability cases and strict OpenSpec validation of both changes with the locked 1.12.0 CLI. All ten functional requirements and five success criteria map to 17 tasks and four stories.

The private profile build initially timed out connecting to the builder before any case ran. An unchanged repeat passed. In one combined run the pause-at-grant case failed its activation prerequisite. It passed five fresh repeats. The following combined run passed that case but failed two other cases during TLS setup. The first activation failure could not be attributed conclusively.

## Disposition and limits

The [baseline tasks](../../openspec/changes/define-exchange-baseline/tasks.md) have separate evidence. For 4.1 the authenticated services, encrypted PostgreSQL replay state and administration API passed synthetic qualification. For 4.2 the running Rust service and separate pilot receiver passed the [004 parity scenarios](../004-exchange-api/evidence.md) again with explicit administration. Both are submitted for owner disposition. No change to the historical checklist or site routing. Task 4.3, OpenEMR assessment and any site pilot remain outside this decision.

Two disposable synthetic relationships exercised the Rust service. The Frappe method used a synthetic request context and scoped channel. No bench, site or live session was installed. The clock probes simulate 24 hours and day 30. A 300-second watchdog bounds actual execution. Hosted fixtures exclude the private peer inputs. T017 and OpenSpec 1.4 remain pending. No merge or archive.

## T016 Ã‚Â· Assembly and hosted validation Ã‚Â· 2026-12-14

The [first assembly commit](https://github.com/opensoft/openHealthHub/commit/3f34f2b8e2fa2376915f39a8f756f19b582a085e) moved both gitlinks, commit pins and tree digests together. Both digest calculations agreed with the GitHub trees. The assembly workflow obtained a read-only App token, fetched both private submodules and recomputed both pins. Naming, manifest, Phase 1 coverage and two feature selection tests also passed locally.

| Open PR | Verified revision | Passing project workflow | External analysis |
| --- | --- | --- | --- |
| [openHealthHub-spec #6](https://github.com/opensoft/openHealthHub-spec/pull/6) | [`35ff374deefb9e290fa032b6665bb3fa4e5e3d8e`](https://github.com/opensoft/openHealthHub-spec/commit/35ff374deefb9e290fa032b6665bb3fa4e5e3d8e) | [OpenSpec and traceability](https://github.com/opensoft/openHealthHub-spec/actions/runs/49413352852/attempts/1) | [SonarCloud cancelled](https://github.com/opensoft/openHealthHub-spec/pull/6#issuecomment-7716605564) |
| [openHealthHub-code #4](https://github.com/opensoft/openHealthHub-code/pull/4) | [`f24006435c45865af277337b4df58cd6035e809c`](https://github.com/opensoft/openHealthHub-code/commit/f24006435c45865af277337b4df58cd6035e809c) | [Isolated Rust, delivery and exchange](https://github.com/opensoft/openHealthHub-code/actions/runs/49413382531/attempts/1) | [SonarCloud cancelled](https://github.com/opensoft/openHealthHub-code/pull/4#issuecomment-7716611821) |
| [openHealthHub #6](https://github.com/opensoft/openHealthHub/pull/6) | [`3f34f2b8e2fa2376915f39a8f756f19b582a085e`](https://github.com/opensoft/openHealthHub/commit/3f34f2b8e2fa2376915f39a8f756f19b582a085e) | [Private component pins](https://github.com/opensoft/openHealthHub/actions/runs/49413418036/attempts/1) | [SonarCloud cancelled](https://github.com/opensoft/openHealthHub/pull/6#issuecomment-7716618934) |

The hosted spec job passed all seven traceability tests and both strict changes. The hosted code workflow passed its independent preflight, 39 locked Rust cases, 44 delivery cases, 19 protocol cases and 31 administration cases with self-contained fixtures. The private profile and 11 native cases remain local.

SonarCloud reported failed analysis without a reason in its GitHub summary. Sourcery skipped all three private repositories on the public-only plan. These limitations have no 005 waiver. Review was local. No hosted Codex review was requested. This record describes the initial assembled revisions. Revalidate the specification and assembly after the evidence update. T017 requires a separate owner decision on the reviewed heads.

## Hosted Codex review follow-up - 2026-12-14

Codex reviewed the initial [specification](https://github.com/opensoft/openHealthHub-spec/pull/6#issuecomment-7716937245) at `c253c87368654fa9738ffa871c5805fcf8cb7ef2` and [assembly](https://github.com/opensoft/openHealthHub/pull/6#issuecomment-7716937813) at `a1bbfbb99168c95161c301e8a0dfa89b9e477f76` without findings. The [code review](https://github.com/opensoft/openHealthHub-code/pull/4#discussion_r4921648271) at `f24006435c45865af277337b4df58cd6035e809c` found that a PostgreSQL lease claim could hold the control journal lock while waiting for a row, delaying direct pause or participant revocation.

[6d59d00](https://github.com/opensoft/openHealthHub-code/commit/6d59d002be6844da19b0e370cf6f7b291521da01) added a blocked lease test for each control action. Both failed with a one-second timeout against the reviewed code, while the existing database-wait and retry checks passed. [fc85ae6](https://github.com/opensoft/openHealthHub-code/commit/fc85ae6c4cb412d04f74c0f23a63998884ac874d) lets the database wait proceed without holding the management lock, then acquires the existing commit fence immediately before the claim commits. It also fences the adapter send. [a201e96](https://github.com/opensoft/openHealthHub-code/commit/a201e961cc03363001882257cfc493a3fbc0b94e) removes an unnecessary mutable binding found by locked lint. All four focused cases passed.

### Local rerun

The preflight and private profile checks passed again, including the watchdog, 45 private peer cases and eight comparison cases. Both launcher checks and 39 locked Rust cases passed. PostgreSQL delivery passed 44. The running HTTPS service passed 19 protocol, 11 private native and 33 administration cases. Total runtime qualification was **200 of 200**, comprising 165 inherited and 35 added cases. Strict OpenSpec, seven traceability tests and assembly validation are rerun after this evidence update.

The [fresh specification review](https://github.com/opensoft/openHealthHub-spec/pull/6#issuecomment-7718035915) at `09200d4e5ffcac8d35d4526c7ebf8a2725487781` found no issues. The [fresh code review](https://github.com/opensoft/openHealthHub-code/pull/4#pullrequestreview-6341828772) at `a201e961cc03363001882257cfc493a3fbc0b94e` identified a first-attempt queued retry that could dispatch after the initiating operator grant expired. [8aeae67](https://github.com/opensoft/openHealthHub-code/commit/8aeae67cd7a8f1b25693abee87db2cde58f10112) added an expiry-during-grant test. It failed because one dispatch occurred. [8064e7e](https://github.com/opensoft/openHealthHub-code/commit/8064e7e89ae3a9855a93f1aa4f00e0e0f52c8029) requires the operator grant at the claim commit even for a first attempt and rechecks the initiating identity under the send fence. The targeted expiry and contention tests passed.

The final preflight, watchdog, 45 private peer and eight comparison cases passed on committed code `8064e7e`. Both launchers, all 39 locked Rust cases, 44 PostgreSQL delivery cases, 19 protocol cases, 11 native cases and **34 administration cases** passed. Total runtime qualification was **201 of 201**, with 165 inherited and 36 added. Strict OpenSpec and assembly pins require another check after this evidence update. Hosted code validation and review of the latest heads remain subject to readback. T017 remains pending.
