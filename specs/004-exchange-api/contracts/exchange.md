# Isolated HTTPS contract

Use the unchanged [v1 schemas](../../../contracts/v1/README.md). One HTTP/1.1 request per TLS 1.3 connection. Bound the header to 8 KiB and request body to 64 KiB. Require an unambiguous length and JSON for POST. Reject transfer encoding, duplicate fields, aliases and unsupported operations. Close after the response. Never log bodies. Use no-store responses.

| Method and path | Actor and evidence | Outcome |
| --- | --- | --- |
| POST /v1/events | Registered publisher and independently verified native projection | 202 and delivery_id after source and hub commits. Return the original ID on retry, 409 on identity conflict. |
| GET /v1/deliveries/{id} | Participant with status permission | 200 with delivery_id and state only. Unknown and inaccessible IDs give identical 404. |
| GET /v1/capabilities | Participant with discovery permission | 200 with scoped profile, direction, operations and mapping only. No billing support assertion. |
| POST /v1/receipts | Recipient and native handling proof after dispatch | 204 empty on durable acceptance or identical repeat. Retry only for pending correction, reconcile only for unresolved withdrawal. Both remain held. |
| POST /v1/facts/read | Recipient with a fresh request and signed peer transaction | 200 with the request ID and unmodified native packet encoded for transport. Verify nonce, current versions, review revision and live grant before use. |

TLS rejects absent or untrusted certificates during handshake. Unregistered credentials at HTTP get 401. Conceal protected resources with 404. Invalid schema, pin, action or format gets 422. Unavailable verification yields no evidence. The private adapter channel is never caller-controlled. Native IDs, keys, finality, policy and clinical data are excluded from public notices, administration and logs.

The source, delivery and receiver boundaries inherit the [003 contract](../../003-durable-delivery/contracts/delivery.md). Duplicate public acknowledgments do not dispatch again. Only the latest acknowledged version can be read. There is no site endpoint.
