## Context

Shared QA qualified one synthetic relationship on 2026-12-12. clinical-facts 2.0 is active there. The separate patient-link channel stays at 1.0. The two peers authenticate a particular direction, subject, billing purpose and exact schema digest. A relay cannot change those bindings. A signed checkpoint closes admission to legacy clinical facts.

## Goals / Non-Goals

**Goals**

Provide a reproducible baseline using upstream implementations. Define a small exchange protocol that retains enough evidence to compare route behavior. Separate administrative availability from message delivery.

**Non-Goals**

This change does not install a Frappe app, run a server, create keys for a site, copy a clinical database, activate a route or enroll a real patient. FHIR import, claim writing, X12, code substitution, general openEHR translation and cross-system patient matching are deferred.

## Decisions

1. One standalone Rust executable will serve versioned HTTPS endpoints and a bounded pool of workers backed by PostgreSQL. In Phase 1 only the offline profile checker exists. No JVM. A separate Frappe app will submit versioned configuration and show redacted operational metadata. Rust owns validation and authorization. Frappe has no clinical database access and cannot issue a clinical signature.
2. Use a dedicated publisher and receiver for each pilot relationship. Assign immutable source, destination and tenant IDs and verify the patient link outside the event. A source adapter checks the native message and maps it to an opaque event. Do not relay a billing packet, expose a patient identifier in a notice or share a direct key. Authenticate the exchange separately. The Phase 1 test adapter uses temporary opaque references and has no routing authority.
3. openChart owns finality and fact history. openPractice owns review, holds and prior submissions. The exchange stores routing and delivery evidence. Keep signed facts at the source. A fresh read is separately authorized, revision-specific and limited to billing fields. Preserve the openPractice 2.0 facts response schema in the source adapter. A future OpenEMR profile must identify its own issuer and prove finality, corrections and retractions before enabling billing.
4. The source will commit event identity and reference alongside the change. An after-commit trigger and recovery sweep feed a durable outbox. Persist fan-out and ingestion together. Queue per relationship and encounter, lease work briefly, retry with the original identity and reconcile uncertain receipts before retrying. Hold gaps. Never wait for a network call inside the signing transaction.
5. Authenticate site services with dedicated identities and TLS. Evaluate grant, subject, audience, link and key validity at ingress, delivery, read, retry and before release. Fail closed if authority is unavailable. Publish configuration with compare-and-swap revisions. Retain versioned routing evidence, restrict access to audit data, encrypt transient content and purge under explicit retention rules. Keep raw bodies, identifiers and secrets out of telemetry.

## Risks / Trade-offs

- A receiver acknowledgement can precede a clinical review. Keep their states separate. Corrections can require reconciliation, and a withdrawal can affect an already submitted revision.
- A message ID differs from the upstream source-event ID. Persist the original association and reject conflicting replays. Compare semantics across pairs and exact digests within a pair.
- A digest proves equality only. Verify identities and authority before accepting any message. Model a distinct administrative pause that blocks even historical delivery.
- Synthetic parity cannot prove the live server works. Before any future switch, require an isolated pilot, sign-off from both sites, drain and reconcile every ledger, fence one sender and enable the other. To reverse, pause, reconcile through the last acknowledged delivery and resume just one sender. Preserve the external checkpoint, encrypted ledgers and audit history. Never restore one peer alone or re-enable clinical 1.0.

## Verification

Use the locked upstream Git objects, schema hashes and loopback tests. Compare only synthetic data. Run the same signed-visit scenario with distinct peer keys and ledgers. The comparison branch validates each projected event and receipt using the Rust checker. No other process may consume these events. Phase 2 must separately prove persistence, restart behavior and a full hub-mediated round trip.
