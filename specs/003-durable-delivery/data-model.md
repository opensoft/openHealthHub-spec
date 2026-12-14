# Durable delivery model

- **Source.** Tenant, source and source-event ID identify immutable encounter and ordered change. The change and send intent commit together. A sweep preserves message and delivery IDs after a missed response.
- **Hub.** One ingestion per source identity. One delivery and outbox entry per source event, route and destination. Bind tenant, source, destination, route, verified link, profile, purpose and pins. Unique message and delivery identities. An identical retry returns the original identity. A collision durably holds affected work without modifying immutable content.
- **Lane.** Tenant, source, route, destination and encounter define order. Require the immediately preceding accepted revision, the same binding and exactly matching targets. A correction advances each version. Withdrawal closes the chain. An unresolved predecessor blocks only its lane.
- **Outbox.** Queued → leased → acknowledged after verified acceptance. An ambiguous or expired assignment requires reconciliation. Only confirmed absence permits retrying after backoff. Exhaustion, gaps and conflicts hold. Accepted evidence is monotone.
- **Receiver.** One inbox entry per scoped delivery. Its encrypted receipt and review instruction commit together. Repeating a verified delivery returns the original result. Unknown is distinct from absence.
- **Witness.** External generation, current grants and revocations, prior uses, immutable source history and receipt evidence remain outside the hub snapshot. Restore pauses first, invalidates old attempts, compares complete histories and reconstructs only provable rows. Fresh authority and separate approval follow reconciliation.

Use domain-separated keyed indexes for lookup, per-run authenticated encryption for identifiers and records, and a volatile key outside snapshots. No facts are permitted. Timers and attempt counters are internal metadata.
