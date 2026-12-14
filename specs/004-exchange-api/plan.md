# Implementation plan for Exchange API

**Branch** `004-exchange-api` · **Date** 2026-12-14 · [Spec](spec.md) · [Ratified scope](../../openspec/changes/add-exchange-runtime/owner-ratification.md) at `7f370b81ecaf133b2f05d955436c6be456d7cfc7`

## Summary

Run a bounded Rust exchange between synthetic peers under [the Phase 2 design](../../openspec/changes/add-exchange-runtime/design.md). Compare a separate direct path. No deployment, live credentials, administrative surface, generic translation or site migration.

## Technical Context

Use the locked Rust 1.93 build, rustls TLS 1.3, 002 authority, 003 encrypted PostgreSQL 15 ledger and test-only Python 3.12 connectors. One temporary route and serialized requests per service, short timeouts, no throughput claim. Linux Docker isolation, native Git snapshots and separate disposable SQLite peer ledgers. Only the five [operations](contracts/exchange.md) cross HTTPS. A private inherited channel associates verified source, dispatch and receipt evidence with caller requests. Fail closed if the verifier is absent.

## Constitution Check

| Principle | Before design | After design |
| --- | --- | --- |
| I | Ratified API1–3 and 003 admission verified. Require no egress before tests. | Loopback, separate pairs, ephemeral mounts and watchdog. Prove pin and namespace failure. |
| II | Source owns finality and practice owns decisions. | Use native publication, receiver and signed reads. No claim or charge interface. |
| III | Both native schema copies and mapping must agree. | Verify locked bytes and strict typed requests. No fallback or persisted facts. |
| IV | Reuse existing grant and commit boundaries. | Require the correct TLS leaf, immutable binding and latest acknowledged lineage. Recheck on release. |
| V | Require test-first evidence and review. | Preserve preflight, inherited baseline, red and green counts separately. Hosted validation and owner admission remain open. |

Both design screens pass against constitution 1.0.0. The controls still need runtime proof. The 002 timing exception has no application here.

## Project Structure

- `spec/specs/004-exchange-api/` holds [research](research.md), [data model](data-model.md), [contract](contracts/exchange.md) and [quickstart](quickstart.md).
- `code/route-authorization/src/transport.rs` owns bounded TLS. `code/durable-delivery/src/bin/exchange/` uses the existing ledger.
- `code/tests/` holds synthetic connectors and process tests. `code/ci/exchange.py` runs isolated acceptance. `spec/ci/trace.py` checks the package.

## Delivery and validation

After preflight and read-only analysis run the 135 inherited checks. Capture all new failures first. Implement authenticated admission and receipt, then fresh reads, review transitions and independent parity. Re-run the inherited suites and check the real pilot separately from self-contained hosted cases. Verify both components and advance both assembly pins together. Stop on drift, failed isolation, missing reviewer authority or parity mismatch. Destroy the run on exit. Rollback requires only discarding isolated state.

## Complexity Tracking

The private native channel keeps the v1 body closed and raw keys out of the hub. Two paths are necessary for an independent comparison. No constitutional exception or new infrastructure.
