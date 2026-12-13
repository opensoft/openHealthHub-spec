# Phase 2 · Prove the Rust exchange on isolated peers

**Proposed for owner review.** No implementation, site or deployment approval.
The [Phase 1 decision](../define-exchange-baseline/owner-ratification.md)
covers only the baseline in [assembly 8adb840](https://github.com/opensoft/openHealthHub/commit/8adb840dea16baa56a76cb0662e7ecbc79c92cff). Record a new decision against this proposal's
exact revision before starting a feature.

## Why

Phase 1 compares outcomes offline. It cannot show whether a running exchange
preserves the same review decisions across a crash, a lost receipt or a
permission change. We need that evidence before considering any site pilot.

## What Changes

- Exercise the [v1 profile](../../../contracts/v1/README.md) over authenticated
  loopback HTTPS through a standalone Rust server, an isolated openChart
  publisher and a separate openPractice pilot receiver.
- Persist reference deliveries in PostgreSQL, recover interrupted work and
  reconcile a restored ledger without applying a review effect twice.
- Enforce live authority separately from administrative availability. Add
  scoped controls and a minimal Frappe interface for synthetic routes.
- Compare final visits, corrections and withdrawals with a separate direct
  control pair. Require permission and restore tests alongside the 57
  existing checks. No production or QA traffic enters either test path.

## Capabilities

### New Capabilities

- `route-authorization` — verify participants, revocations and route state at each boundary.
- `durable-delivery` — commit, deduplicate, order, recover and reconcile notices and receipts.
- `exchange-api` — serve the pinned profile and compare the running path with direct peers.
- `exchange-administration` — propose, approve, pause and inspect routes with restricted data retention.

### Modified Capabilities

None. Carry forward [routing](../define-exchange-baseline/specs/exchange-routing/spec.md)
and [compatibility](../define-exchange-baseline/specs/ehr2-compatibility/spec.md)
unchanged. This proposes work for baseline tasks 4.1 and 4.2. Task 4.3
(OpenEMR) stays deferred.

## Impact

Future code would live in openHealthHub-code, with isolated PostgreSQL,
a separate Frappe app and disposable peer adapters. The assembly would pin
reviewed legs after validation. No native contract change, shared key,
patient data, claim submission, site enrollment or cutover is requested.

## Decisions requested

| Decision | Proposed boundary |
| --- | --- |
| P2-1 · Scope | Four ordered Spec Kit features, 002–005, synthetic loopback only. |
| P2-2 · Control | A separate approver publishes or resumes. An operator may pause immediately or request a scoped retry. Rust checks current authority every time, with no offline grace. |
| P2-3 · Recovery | At-least-once delivery with idempotent effects. Hold conflicts and uncertain receipts. Restore paused and reconcile both peers before resuming. |
| P2-4 · Retention | No stored facts. Destroy test ledgers, keys and backups at teardown with a 24-hour hard limit. Keep redacted test evidence and audit for at most 30 days. |

See the [design](design.md) for trade-offs and [tasks](tasks.md) for the
test-first handoffs. Approval would permit only this isolated scope.
