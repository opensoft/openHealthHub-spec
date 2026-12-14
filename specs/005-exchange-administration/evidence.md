# 005 qualification record · 2026-12-14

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
