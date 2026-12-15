# Management v1 · synthetic loopback

One tenant and route per service. Two mutually authenticated loopback listeners share a trust domain. The service provisions leaf-to-role assignments outside the request. No guest access, redirects, caller-supplied role, database selector, policy snapshot, key material, mapping override or arbitrary URL. A newly provisioned route has no active permission.

| Principal | Allowed operation | Required conditions |
| --- | --- | --- |
| Editor | draft, review | Current revision, fixed provisioned binding. No self-approval. |
| Source or destination | grant or revoke its own opt-in, review | Exact scoped draft. Each party controls one bit. |
| Approver | review, publish, resume | Different identity from editor, current revision and exact digest, both grants live. |
| Operator | review, pause, retry | Pause works directly without Frappe. Retry is one eligible original delivery with fresh authority. |
| Auditor | audit | Only the redacted outcomes for this service. |
| Other or unknown | none | No policy change or clinical response. |

The Frappe method forwards only editor, approver, operator or auditor actions using a trusted session-bound transport. It cannot sign clinical messages or grant participant access. It returns redacted outcomes and opaque review data only.

## Wire protocol

- POST `/management/v1/control` on the control listener. Closed JSON includes `operation`, `tenant_id`, `route_id`. Mutations except emergency pause require `revision`. Grant, revoke, publish and resume also require `digest`. Review and audit are POST queries. No additional fields or duplicate names.
- POST `/management/v1/retry` on the delivery listener. Require the same scope, operation retry, expected revision and original `delivery_id`. Check exact lookup, authority, queue state, ordering and attempt budget before dispatch. A possible previous commit requires reconciliation. Never retry through a hold.
- Successful control returns 200 and only revision, draft digest, state and grant indicators, or a scoped audit list. Successful retry returns 200 without echoing identifiers. No-store. Malformed or denied operations produce empty failure responses. Do not distinguish a foreign delivery from missing work.
- Audit and export fields are exactly `time`, `run`, `role`, `revision`, `operation`, `outcome`, `counts`. Use internal aliases, finite operation and outcome names, and numeric time and counts. No request values, tenant names, service addresses, payloads or credentials. No arbitrary log or export path.

The controller accepts no management commands for clock changes, recovery override, retention extension or access to facts. The worker validates route revision again at each effect and before release.

## Bounds used in qualification

The disposable controller has four listener workers and one serialized delivery channel. Each service keeps at most 64 in-memory decisions. It reserves space for an in-flight result and a terminal denial. Loss of recording capacity retires the route. The auditor may still inspect the retained decisions while authorized. Run authority lasts at most 240 seconds. A fixture can shorten the operator grant at provisioning. No request can extend it.

The delivery budget remains three attempts with a 30-second lease and 2- then 4-second backoff. An authenticated receiver receipt settles a known effect. Only independently established absence permits another attempt after expiry and backoff. No response or an unverifiable response leaves the original delivery unresolved. The retry request cannot supply the proof.
