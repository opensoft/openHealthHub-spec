# Installed qualification contract

The [approved scope](../../../openspec/changes/verify-installed-peer-exchange/specs/installed-peer-exchange/spec.md)
adds no public endpoint. Retain the [exchange](../../004-exchange-api/contracts/exchange.md),
[management](../../005-exchange-administration/contracts/management.md) and
[participant](../../009-participant-opt-in/contracts/participant.md) contracts.

1. **Setup** Verify private bare sources, both independently pinned schema
   copies per site and the mapping. Stream reviewed source into isolated
   runtimes. Require the expected apps, versions, all 23 migrated ledger
   tables, independent databases, caches, trust, approval records and
   retired clinical 1.0 admission. On any discrepancy issue no grant.
2. **Transport** Use the peers' configured loopback origins, authenticated
   POSTs, exact Host and bounded private transport. One target per direction
   and binding. The direct control can relay directly. Mediated sends and
   reads require a live Rust service. Never select a target from a packet.
   Reject unknown, stale, malformed and foreign input without revealing
   existence. Keep participant access separate from the administration UI.
3. **Notification** Read the genuine committed chart event and outbox.
   Map only the permitted identifiers, versions and digests. Retain exact
   source, message and delivery identity. Check current authority on ingest
   and dispatch. Require prior publication and a separate grant for historical
   withdrawal. A pause supersedes this grant. Neither ingestion nor a
   pending predecessor settles a receipt.
4. **Confirmation** On the installed practice use the real receive operation.
   For Q6 corroborate the matching accepted outcome in a fresh read-only
   transaction. Require the exact pair and retired witness, no staged
   transition, exact issuer, canonical message, normalized binding, action,
   acceptance and matching effect. Reject a retry, reconciliation flag,
   missing predecessor, absent proof or disagreement. Never write evidence,
   issue a second send or synthesize a receipt. Confirm the exact proof via
   /v1/receipts and require the original signed reply before settling.
5. **Read** Route the practice's new request to the installed chart via
   /v1/facts/read. Recheck exact link, authorization, versions, nonce and
   source identity at release. A failed check returns no facts. The practice
   alone decides review and checks current status.
6. **Observer** Independently read committed source, exchange and practice
   state. Require exact cardinality, identity, hashes, versions and prior
   work preservation. A success response with absent or extra evidence fails.
   Only checked counts may exit. Missed observations, skipped cases,
   interrupted disposal or sensitive output invalidate qualification.

Use synthetic identities only. Keep the original 64-decision and 240-second
limits per service, bounded requests, separate setup deadline, independent
process expiry and post-run verification. No automatic retry or fallback.
