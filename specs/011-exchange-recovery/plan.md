# Implementation plan for recovery

**Branch** `011-exchange-recovery` · **Date** 2026-12-16 · [Spec](spec.md) ·
[Authority](../../openspec/changes/recover-exchange-service/decision.md)
at `02478ded835257c09a38bc538a3daed4b964f216`.

## Summary

Exercise the installed route across process loss, database restart, stale
restore and reversal. Preserve the existing delivery and management APIs.
The recovery coordinator is internal. No new public endpoint, upstream
change, live route, deployment or schema change in either peer.

## Technical context

Linux disposable Docker. Rust 1.93 with the locked durable-delivery dependencies,
PostgreSQL 15 via private socket, Python supervision, pinned installed Frappe
peers. One route per service, serialized effects, bounded workers and no
unbounded queue of live processes. Authority lasts at most 240 seconds and 64
decisions. Use a new run for independent workloads. Keep only aggregate counts.
See [research](research.md) for alternatives and [quickstart](quickstart.md)
for controls.

## Constitution check before design

1. I · Approved isolated scope only. Require independent network, storage, trust and removal probes before execution.
2. II · Source owns records. Practice owns review and billing. No automatic release or submitted change. Observe both stores directly.
3. III · Reverify canonical 2.0 and 1.0 and mapping. Only opaque references cross the recovery journal.
4. IV · Verify each grant at the effect, fence overlapping senders and require independent confirmation. Never infer absence from timeout.
5. V · Gate before baseline. Red then green per behavior and finding. Keep local, hosted and admission records distinct.

## Project structure

- `spec/specs/011-exchange-recovery` holds artifacts, [model](data-model.md), [contract](contracts/recovery.md), trace and evidence. Extend `spec/ci` to cover this feature.
- `code/durable-delivery/src/bin` holds the supervised Rust recovery executable. Use existing locked crates and the `code/ci` image stages.
- `code/recovery` holds supervision, independent observations, regression tests and the installed drill. Reuse `code/installed` peer setup and committed proof with scoped extensions.
- The assembly changes its plan link and coordinates both pins after component validation.

## Delivery and validation

Follow [tasks](tasks.md) in order. Probe the initial topologies independently.
Recheck packaged inputs before first execution. Prove process stops using
fresh readers and independent controller observations. Stop and discard
disposable runtimes on discrepancies. Require all inherited checks plus
the new scenarios, local reviews and hosted private checks before Q4.
Revert by removing the disposable run. No site is promoted or migrated.

## Complexity tracking

Q2 permits one existing Linux checkout with exact restoration. Q4 supersedes
the earlier merge hold conditionally for this feature. No technical exception
to the constitution. The independent witness and retained peer stores are
required to detect a stale copy.

## Constitution check after design

1. I · Private process channels, isolated stores and generated identities meet design constraints. Physical verification is an entry gate.
2. II · Independent installed counts and no peer schema updates preserve ownership. Observe no billing changes.
3. III · The model uses references only and preserves separate contract verification.
4. IV · Independent progress, single-sender barriers, distinct approval and fail-closed evidence cover recovery. Test under real interruption.
5. V · All five criteria require recorded failures, passing checks and fresh reviews. Design review grants no admission.
