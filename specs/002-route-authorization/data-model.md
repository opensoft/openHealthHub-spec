# Authority data model

| Record | Content and constraints |
| --- | --- |
| Binding | Tenant, route, source, destination, verified link, billing purpose, profile and three exact pins. One direction per relationship. |
| Registered service | Exact certificate digest, run issuer, subject, role, route audience, tenant, generation and expiry. One identity per role and relationship. |
| Policy | Both opt-ins, distinct editor and approver, enabled state, current ordinary link, grants and independent pause and authority availability. |
| Attempt | Authenticated identity, exact operation, binding and event metadata, captured generation. Consumed once. No clinical fields. |
| Publication | Trusted relationship, original publication event, encounter, nonempty version set. |
| Withdrawal permit | Distinct withdrawal event, publication, message and delivery identifiers. A changed version or scope loses access. |

Start disabled. Only a trusted provisioning action may publish a reviewed pilot.
The operator may pause. A new policy revision requires reauthorization even
when effective values return to their initial state. Lost authority, rotation,
restore or teardown invalidates outstanding attempts. Revoked ordinary links
require separate historical authorization. A pause overrides that exception.
