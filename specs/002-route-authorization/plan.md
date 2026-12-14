# Implementation plan for route authorization

**Branch** 002-route-authorization · **Date** 2026-12-13 · [Spec](spec.md) · [Ratification at 8c04711](../../openspec/changes/add-exchange-runtime/owner-ratification.md)

## Summary

Prove RA1, RA2 and RA3 with one disposable Rust authority per relationship.
The guard operates without Frappe or a site. No queue, live integration,
production policy writer or clinical action is part of 002.

## Technical Context

Rust 2021, rustls with AWS-LC, rcgen with ring, SHA-256, serde and generated test certificates.
Use memory only, two or more synthetic routes and controlled time. Build
locked binaries before executing them on Linux. Run the isolated suite with
loopback mutual TLS, a clean environment, read-only binaries and no external
network. An independent supervisor limits the suite to five minutes. Verify
abandoned-run teardown and the network boundary before service grants.
No throughput target. See [research](research.md),
[model](data-model.md), [contract](contracts/authority.md) and [reproduction](quickstart.md).

## Constitution Check

| Principle | Before design | After design |
| --- | --- | --- |
| I | Owner-approved scope and explicit feature | Disposable identity, local transport and expiry preflight required |
| II | No clinical authority | Local guard returns no facts and performs no billing |
| III | Preserve all three pins | Exact comparisons and a separate dependency lock |
| IV | No grace or hidden trust | Two checks, opaque attempt, epoch invalidation and publication match |
| V | Test-first workflow required | Analyze first, capture failures, test and review before admission |

Design review found the plan consistent. See the subsequent
[execution evidence](evidence.md) and [T013 owner admission](../../openspec/changes/add-exchange-runtime/002-admission.md).

## Project Structure

Use `spec/specs/002-route-authorization/` for the feature handoff and
`code/route-authorization/` for the independent crate. Put the guard in
`src/lib.rs`, verified transport in `src/transport.rs` and acceptance tests
in `tests/isolation.rs` and `tests/authorization.rs`.

## Delivery and validation

Run prerequisites and analyze tasks. Establish the test-only isolation gate
first, then fail and pass each story's checks in order. Recheck baseline and
record limitations separately. Stop at 002 for review. Discard the local
test process to retire trust. Admission leaves the assembly's main branch
unchanged. A merge requires separate authorization.

## Complexity Tracking

No design exception was requested. A separate crate avoids adding transport
dependencies to the offline checker. The contract lists deferred integrations.
