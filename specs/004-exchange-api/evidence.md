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
