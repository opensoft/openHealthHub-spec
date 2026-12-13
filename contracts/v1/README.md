# openChart billing profile v1

This is a proposed exchange profile. The existing direct channel keeps its own native protocol and admission rules. Phase 1 has no listening endpoint. Files use UTF-8 and LF, JSON Schema 2020-12 with format checks, and closed objects.

## Roles and messages

| Boundary | Contract | Required behavior |
| --- | --- | --- |
| Administrative publication | [Route](route.schema.json) | Trusted, versioned authorization snapshot supplied by the service. Never accept it from an event sender. The server derives this state from the verified tenant, grant, peer identities and link. New routes start disabled. |
| POST /v1/events | [Event](event.schema.json) | Authenticate the publishing connector. Recheck every binding. Return 202 with the delivery ID only after a durable commit. Reject an ID conflict with 409. A notice alone confers no read authority. |
| POST /v1/facts/read | [Request](facts-read.schema.json) | Bind an authenticated reader and one-use request ID to an acknowledged delivery, link, encounter and event digest. Reject denied or withdrawn data. Do not cache. Revalidate before release. |
| POST /v1/receipts | [Receipt](receipt.schema.json) | A verified recipient binds a delivery and digest to a handling action. Persist before returning 204. Accept identical retries idempotently. |
| GET /v1/deliveries/{id} | Scoped status | Return only delivery ID and one of queued, leased, retrying, acknowledged, held or blocked to a verified participant. Suppress unauthorized existence. |
| GET /v1/capabilities | Site profile | List only granted profiles, directions, operations and mapping revisions. Advertise no billing support until qualification. |

Reject a malformed or oversized request before processing. Unauthenticated callers get 401, inaccessible resources 404 and unsupported or invalid content 422. Failed authority checks must never produce cached facts. Exact HTTP responses and transport identity provisioning are implementation work.

## Source of truth

The native 2.0 notification, capability and facts-result schemas belong to [openPractice-spec](https://github.com/opensoft/openPractice-spec/tree/4521f33c48172670c310558501281127a07097c9/openspec/changes/define-mvp-practice-foundation/contracts). [The upstream lock](../upstreams.lock.json) pins both native digests. The receiver verifies the exact signed response against the original request nonce and link. A valid facts result must refer to the requested encounter and exact fact versions, include clinician confirmation and final documentation, and pass current billing authorization. An unavailable, stale or refused read supplies no usable evidence. A procedure reference alone cannot create a charge.

A future authorized facts response pairs the one-use request ID with the approved version of the native billing subset, preserving the source and fact versions. Native payloads never enter event notices, receipts, logs or administration. No production facts endpoint or generic FHIR translation is defined by these fixtures.

## Translation rules

The [mapping table](openchart-mapping.json) is pinned by SHA-256 over its exact bytes. Verify native authentication and schema first. Resolve the configured source and destination from a trusted binding. Map resource type and ID to a stable opaque reference scoped to that binding. Keep the issuer and original identifier crosswalk protected at the connector. Keep the verified native link and message IDs distinct from the source event UUID and destination delivery UUID. Allocate once, reuse on retry and bind all to one immutable event. Never derive a patient identity from demographics.

- Final requires a new authorized read. The notice cannot contain a diagnosis.
- Correction requires a nonempty one-to-one match on kind and reference, each advancing to a strictly newer version. Missing ancestry requires reconciliation. Hold prior review and independently read the replacement.
- Withdrawal names the complete target set. The specific reason entered_in_error applies to a single Condition or Procedure only. Normalize unknown or missing reasons to withdrawn after native verification. Historical grants allow only independently verified previously published withdrawals. Disabled or paused routes cannot deliver anything.

For these ASCII-only keys, token values and bounded integers, hash compact UTF-8 JSON of the event alone, keys sorted recursively, no trailing newline. Keep array ordering. The receipt echoes this SHA-256. This is correlation evidence. It provides no authentication. Verify the authenticated recipient, delivery and route before accepting it. Only accepted is terminal success. Retry applies to pending corrections, reconcile to unresolved withdrawals. Neither releases a billing hold.

## Comparison examples

[Final](examples/final.json) · [Correction](examples/correction.json) · [Withdrawal](examples/withdrawal.json)

The three files are offline test bundles. Their route snapshots belong to the harness. A live caller must never choose a trusted route, finality or grant. The checker verifies structural and cross-field constraints. The native peers supply signatures, historical validation, authority, durable effects and billing review behavior. Testing a running hub is a separate milestone.
