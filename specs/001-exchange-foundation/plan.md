# Implementation plan for the exchange foundation

**Feature** `001-exchange-foundation` · **Date** 2026-12-13 · [Specification](spec.md)
**Authority** Retrospective analysis of [OpenSpec scope](../../openspec/changes/define-exchange-baseline/proposal.md).
[Owner decisions](../../openspec/changes/define-exchange-baseline/owner-ratification.md) were recorded on 2026-12-13.

## Summary

Reconstruct the Phase 1 baseline from assembly dcb8b93, specification 119447a
and implementation e6c6852. Preserve one direct synthetic pair and a separate
native pair with a projected event and receipt check. A future service will have
to transport events itself and reproduce these results before any handoff.

## Technical Context

| Dimension | Decision |
| --- | --- |
| Runtime | Rust 1.93 offline CLI and Python 3.14 test driver on native Windows |
| Dependencies | Locked Cargo graph and pinned test requirements in the code component |
| Storage | Generated identities and disposable native SQLite ledgers, no hub persistence |
| Test scope | 4 Rust cases, 45 upstream interoperability cases and 8 comparison cases |
| Limits | One synthetic workflow, two independent pairs, 1 MiB checker input cap, no latency target |
| Interface | Local JSON evidence and loopback-only peer listeners. No database credentials or external sites |
| Future | Standalone exchange with durable storage and separate Frappe administration remains outside this feature |

## Constitution Check

Both columns are retrospective comparisons to constitution 1.0.0.
No prospective review is implied.

| Principle | Scope check | Design and evidence check |
| --- | --- | --- |
| I | Synthetic isolation required. Retrospective exception recorded. | Local exports and temporary pairs only. Prior governance ordering remains unproven. |
| II | Source owns confirmation. Practice owns billing. | Check signed revision, holds and submitted-work review. No claim transport. |
| III | Retain two independently pinned channels. | Compare upstream bytes, validate the profile and reject stale or unconfirmed results. |
| IV | Evaluate the offline subset. | Check route and receipt bindings. Runtime authorization, replay recovery and administration availability are deferred. |
| V | Preserve original implementation history. | Rerun tests, map outcomes and preserve the decision on missing historical gates. |

## Project Structure

### Documentation

The [change](../../openspec/changes/define-exchange-baseline/design.md) owns product scope.
This feature contains [research](research.md), [data model](data-model.md),
[contract mapping](contracts/profile.md), [quickstart](quickstart.md),
[clarifications](clarifications.md), [tasks](tasks.md) and [evidence](evidence.md).
The constitution and reusable tools belong to the assembly.

### Source code

Paths in the task list start at the assembly. Use code/src/main.rs for offline
profile checks. code/tests/qualify.py exports pinned inputs. code/tests/test_comparison.py
drives two native pairs. spec/contracts contains the authoritative lock, mapping,
schemas and examples. Never copy the upstream applications into these repositories.

## Delivery and validation

1. Verify the pins and input authority. Stop on drift before comparing results.
2. Run the direct sequence, independently project the second native sequence
   and compare actions, evidence, receipt counts and current review behavior.
3. Check negative and nonterminal evidence independently. A mismatch stops
   advancement. Compare every requirement and success criterion to the tasks.
4. Publish the resulting evidence for review. A failed backfill leaves the
   current assembly and direct sites intact. Discard only the disposable test data.

## Complexity Tracking

Two native pairs prevent a shared identity or ledger from masking replay errors.
The extra projection isolates profile semantics without inventing a server.
Existing code predates this record. Decision C accepts that sequencing exception.
Do not record a retroactive test-first pass or imply a live cutover.
