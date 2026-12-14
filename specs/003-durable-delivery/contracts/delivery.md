# Internal boundary for DD1–DD4

Use only trusted synthetic input under [002](../../002-route-authorization/contracts/authority.md) and the [v1 profile](../../../contracts/v1/README.md). There is no new network endpoint.

| Transition | Conditions and observable result |
| --- | --- |
| Source commit and sweep | A failed transaction leaves no reference. Restart submits committed intent with unchanged event, message and delivery IDs. |
| Ingest | Verify publisher and canonical SHA-256 of the bound v1 event. Commit ingestion, delivery and outbox together before 202. Return the original delivery on repeat and 409 on conflict after persisting the hold. |
| Dispatch | A worker leases ready, authorized work for 30 seconds. Check generation, strictly increasing token, expiry, predecessor, active grant and pause through commitment. A retry uses the same identity and requires fresh authority. |
| Inbox and receipt | Commit identity, handling and answer together. Match trusted recipient, route, delivery, event digest and exact action. Only accepted succeeds. Retry is limited to pending correction and reconcile to unresolved withdrawal. No answer releases a billing hold. |
| Reconciliation | Require authenticated positive evidence or verified absence. Unknown, mismatched or regressive replies never advance work. After absence the delay is 2 then 4 seconds. Hold after attempt three. |
| Recovery | Pause and advance independent generation before importing a stale snapshot. Compare witness, both peers, immutable records, receipt history, consumed IDs and revocations. Do not reuse the prior trust domain. Approval must be current, scoped and distinct from editing. |

All clock boundaries are inclusive for expiry. Controlled time never moves backwards. Teardown or a 24-hour hard limit removes credentials, data and backups. Any redacted exports expire at day 30. Only aggregate results enter version control.
