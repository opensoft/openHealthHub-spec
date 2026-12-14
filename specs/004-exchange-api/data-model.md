# Records and ownership

| Owner | Record and key | Invariants |
| --- | --- | --- |
| Authority | One run, tenant, route, participant pair, link, purpose and pins | Distinct verified TLS leaves per role, no caller-supplied policy. Live grant and pause checks. |
| Publisher | Source event, native message, opaque delivery and sequence | Stable for a retry. Verify signed input before resolving native references into scoped UUIDs. |
| Hub | Delivery, encrypted reference event, outbox, lease, receiver evidence and digest | Immutable canonical event. Queued → leased → acknowledged, or held on uncertainty. A terminal receipt cannot regress. |
| Practice | Native message, receipt, reviewed revision and evidence references | Commit before acknowledgment. An accepted handling action permits only a separate read attempt. |
| Reader | Tenant and one-use UUID, native nonce, expected revision | Consume in PostgreSQL before requesting data. Keep native packets in memory only. No stale or failed read can be reused. |

## Review transitions

The initial reviewed revision is unchanged. A correction must advance every predecessor by kind and reference, hold the old revision and require another read. The replacement revision is distinct and unchanged until the exact withdrawal holds it. For either retired revision, submitted work yields `review_correction_or_void`. No automatic financial mutation. Block reads of superseded, pending or withdrawn versions. Compare versions within their own run, never across independent identifier spaces.
