# Implementation plan for Durable Delivery

**Branch** `003-durable-delivery` · **Date** 2026-12-14 · [Spec](spec.md) · [Ratified P2-1–4](../../openspec/changes/add-exchange-runtime/owner-ratification.md) at `7f370b81ecaf133b2f05d955436c6be456d7cfc7`

## Summary
Deliver [DD1–DD4](../../openspec/changes/add-exchange-runtime/specs/durable-delivery/spec.md) in the isolated pilot. The owner authorized starting 003 after [002 admission](../../openspec/changes/add-exchange-runtime/002-admission.md) and its three merges. The 002 timing exception ends there.

## Technical Context
Rust 2021, pinned Rust 1.93 build image, synchronous PostgreSQL 15 over a disposable local socket, 002 path dependency and ring authenticated encryption. Run in Linux Docker from native PowerShell. Use two or more independent connections, synthetic source, receiver and recovery witness, and one hub. One delivery per authorized destination. No shared database, applications, direct-route changes or external endpoints. See [decisions](research.md).

## Constitution Check
[Constitution 1.0.0](https://github.com/opensoft/openHealthHub/blob/a869c66e7a6d020efbfddd99ef1caf37d5e0c426/.specify/memory/constitution.md)

| Principle | Before design | After design |
| --- | --- | --- |
| I | Approved synthetic scope and separate worktree | Require independently witnessed isolation, new test trust and expiry before any suite |
| II | Source owns finality, recipient owns review | Commit only a handling instruction and receipt. Never bill, sign or read facts |
| III | Keep v1 and the two distinct upstream pins | Immutable per-route event digest, checked upstream copies, exact lineage |
| IV | No offline authorization | Current grants, scope, pause, lease and recovery checks through each operation |
| V | No inherited entry exception | Record read-only analysis, preflight, red, green, local review, hosted checks and separate admission in order |

The design passes these checks. Runtime gates still require direct evidence.

## Project Structure
`spec/specs/003-durable-delivery/` owns this plan, [model](data-model.md), [contract](contracts/delivery.md), [quickstart](quickstart.md), analysis and results. `code/durable-delivery/` owns the crate and integration suite. `code/ci/` owns the disposable harness. Existing 002 authority and offline profiles remain separate.

## Delivery and validation
Verify the three tips, T013, upstream pin set and clean scope. Prove egress isolation, trust separation, watchdog termination and clock-controlled expiry before the inherited suite or DD tests. Recheck all 93 inherited cases including the original 57. Record failing executable DD1–4 scenarios before adding behavior. Exercise interruptions before and after each source, hub and receiver commit, concurrent duplicate and conflicting writes, exact deadlines, lost replies and restoration of a stale hub backup. Use [tasks](tasks.md) for sequencing. Revalidate and review before admission. Remove all disposable state on exit. Rollback stops the pilot and leaves direct delivery as it was.

## Complexity Tracking
No exception requested. Recovery deliberately retains evidence outside the restored hub. Test participants are local. HTTP operation parity belongs to 004 and administrative UI to 005.
