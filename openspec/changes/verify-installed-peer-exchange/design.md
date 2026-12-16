# Design · Installed peer exchange

## Context

The [proposal](proposal.md) extends the installed proof beyond administration.
[004](../../../specs/004-exchange-api/contracts/exchange.md) exercises a real
service with disposable native adapters. Its SQLite comparison remains a
regression control. The [009 decision](../add-participant-opt-in/decision.md)
keeps participant approval outside Frappe.

## Goals / Non-Goals

Prove causality from a committed site event through the hub to a single
practice effect, and from a fresh read back to an authorized review. Cover
two tenants with independent runs where needed. Exclude edits to upstream
code, shared sites, clinical automation and changes to the public API.

## Decisions

### Build isolated site pairs

Use the [six pinned peer repositories](../../../contracts/upstreams.lock.json).
Install openChart and openPractice on separate Frappe sites with independent
MariaDB state, caches, identities and lifecycle hooks. Install Exchange
Administration on a separate site. Verify installed app versions and the
site ledger tables created by migration. Run a direct pair as a control and
a different pair through Rust and PostgreSQL. Sharing a sender, signing key
or receiver would make duplicate detection and path attribution ambiguous.

The pinned 007 archive contains Frappe 15.128.0 on Python 3.11. Static
inspection found neither jsonschema nor rfc3339-validator in its environment.
Both peers declare compatible ranges. Keep the existing hub harness pins
(4.25.1 and 0.1.4) separate from the openChart lock (4.26.0 and 0.1.4).
Resolve the complete installed closure in planning, including build backends
and platform wheels. Pin every byte, verify the installed inventory offline
and stop on incompatibility. The existing 007 image stays unchanged.

### Preserve the native transaction

Use the installed source's signing, correction and withdrawal operations
and its committed outbox. Point the isolated pilot's configured peer
transport at a dedicated local adapter for that binding. The adapter
validates the native envelope, projects only [opaque mapped references](../../../contracts/v1/openchart-mapping.json)
and preserves the source event, message and delivery association durably.
Keep native packets at their owning boundaries. Only a verified committed
practice result can settle the source receipt. An HTTP 202 proves ingestion
alone. Return an unresolved result when acceptance cannot be established.

The receiving adapter uses the installed practice's supported receipt and
review operations. The reverse facts path goes through Rust to the installed
source read with a fresh request and exact versions. Verify native evidence
and current authority before use. Do not replace a site method, inject effects
into tables or substitute a fixture response. Verify the supported integration
points before the first suite. If native evidence is insufficient, stop and
document the missing peer contract for a separate decision.

### Distinguish management from delivery

Use the role-aware screen for draft and separate publication, the two
participant clients for opt-in, and the independent pause control during a
management outage. Each service has one binding. Use an independent observer
to compare source outbox, Rust ledger, practice inbox, receipt and review
state. Compare semantic outcomes across pairs and exact versions and
digests within each pair. Export counts only.

## Risks / Trade-offs

- A direct call can hide a disconnected exchange. Deny the direct path on
  the hub pair and prove that interrupting Rust stops that pair only.
- Installation time can consume the decision budget. Complete isolated
  setup before granting authority. Bound setup and teardown separately.
- A repeated notification may mask an earlier commit. Reconcile against
  receiver evidence and hold on uncertainty. Never infer absence from timeout.

## Migration Plan

Use only fresh isolated sites. Start disabled, verify separation, authorize
each synthetic relationship and exercise the [acceptance cases](specs/installed-peer-exchange/spec.md).
End the run and verify disposal on success or fault. Existing delivery and
the verified 009 bases remain unchanged.
