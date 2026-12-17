# Implementation plan for exchange operations

**Branch** `014-exchange-operations` · **Date** 2026-12-17 · [Spec](spec.md)
· [Ratified authority](../../openspec/changes/verify-exchange-operations/decision.md)

## Summary

Deliver local observation, independently timed incident handling,
a verified operator guide, a source-independent lifecycle rehearsal
and a decision packet for the identified private package. Follow the
[shared gates](../../openspec/changes/verify-installed-peer-exchange/gates.md).
Exclude deployment, live enrollment, external monitoring and QA changes.

## Technical context

Use the existing Rust service, Frappe 15.128.0, PostgreSQL 15.20,
the pinned amd64 runtime, Python standard library, offline package
verification and private Docker profiles. Tests use unittest and
the admitted private installations. Preserve 240 seconds per service,
64 decisions, volatile resources, 24-hour maximum retention and 30-day
redacted export limits. Exercise distinct tenants and independent control
sites. Use separate runs for irreversible cases. See [research](research.md),
[model](data-model.md), [contract](contracts/operations.md) and
[reproduction steps](quickstart.md).

## Constitution check before design

1. I · Use only generated isolated identities, private telemetry and synthetic sites.
2. II · Require independent chart, practice and billing-effect counts. Source and recipient responsibilities remain unchanged.
3. III · Verify both contracts, mapping, link, pinned inputs and active grants before each effect.
4. IV · Emergency pause remains independent. Hold uncertain results. Restore, compare and resume separately.
5. V · Require ordered entry, failure evidence, full regression, exact reviewed heads and a separate decision record.

## Project structure

- The assembly owns selection, README, pins and validation.
- `spec/specs/014-exchange-operations/` holds these records and observed
  evidence. `spec/ci/` checks traceability. The OpenSpec change remains
  `spec/openspec/changes/verify-exchange-operations/`.
- `code/operations/` holds the adapter, receiver, packaged runner,
  guide, controller, installed broker and readiness verification.
  Keep the signed predecessor bytes intact. Extend `code/ci/` and
  `code/.github/workflows/` for public checks only. Reconcile all
  three README files with the delivered guide and procedures.

## Delivery and validation

1. Verify the original 002 inventory and 013 predecessor, locked tools,
   exact archives and detached approvals. Verify inputs and independently
   exercise each private profile in normal and abandoned operation.
   No tests before entry. Reproduce all 975 checks through 013.
2. Start each behavior with a failing executable assertion. Build the
   read-only view first, then the independent receiver. Measure faults
   against the actual service, native sites and a controlled clock.
3. Package the guide, fixed operations, declared dependencies and signed
   predecessors. Independently verify their hashes. Rehearse from a clean
   environment with distinct operator, receiver and controller boundaries.
   Exercise receipt loss, stopped service, lost authority and lost storage.
   Verify late settlement, handback, reversal and disposal with independent
   native counts and an unaffected control.
4. Map every requirement to observed results. Reject missing, foreign,
   changed, skipped or conflicting evidence. Requalify changes. Repeat
   every inherited and new suite, strict validation and local reviews.
   Record hosted results separately, update both pins, verify the private
   App and apply Q4 B and Q5 A only to actual reviewed revisions.
5. On failure keep processing fenced, preserve only redacted evidence,
   dispose of isolated resources and restore 002. Withhold affected
   readiness claims. Return to the prior verified bundle only under
   the [013 procedure](../013-exchange-upgrades/quickstart.md).

## Constitution check after design

I and II retain synthetic boundaries and independent native observations.
III keeps pinned packages and fresh reads. IV separates operations and
administrative authority from telemetry. V requires red tests, per-input
verification, exact-head reviews and a separate readiness judgment.
No design conflict. Runtime and hosted claims await observed evidence.

## Complexity tracking

Brett's Q2 A checkout exception covers this feature with exact preservation.
A separate receiver, broker and fault controller prevent self-certification.
The outer release preserves approved 012 and 013 identities. A detached
evidence record avoids changing the artifact to describe its own result.
The final readiness decision and site permissions remain with the owner.
