# Authority data model

| Record | Content and constraints |
| --- | --- |
| Binding | Tenant, route, source, destination, verified link, billing purpose, profile and three exact pins. One direction per relationship. |
| Registered service | Exact certificate digest, run issuer, subject, role, route audience, tenant, generation, explicit operation grants and expiry. One identity per role and relationship. |
| Policy | Both opt-ins, distinct editor and approver, enabled state, current ordinary link, grants and independent pause and authority availability. |
| Attempt | Authenticated identity, exact operation, binding and event metadata, captured generation. Consumed once. No clinical fields. |
| Publication | Trusted relationship, original publication event, encounter, nonempty version set. |
| Withdrawal permit | Distinct withdrawal event, publication, message and delivery identifiers. A changed version or scope loses access. |

Verified work retains its original binding, event, message, delivery, encounter
and change. A route or work change fences the item even after a rollback.
Explicit reconciliation can clear the fence only for the original item on
its original binding. An alternative delivery needs separate verification.
One trust domain owns a shared irreversible deadline and retirement state.
Reconstructing an authority from the same policy cannot reset that lifetime.
The trust domain tracks the revision by tenant and route. All new verifications
start at zero. Only the current authority may advance the revision, including
on pause, outage or grant changes. A stale writer cannot retire the active
run. Rotation revokes the old certificate fingerprints for the rest of the run.
A higher generation label alone cannot make an old key eligible.

Start disabled. Only a trusted provisioning action may publish a reviewed pilot.
The operator may pause. A new policy revision requires reauthorization even
when effective values return to their initial state. Lost authority, rotation,
restore or teardown invalidates outstanding attempts. Revoked ordinary links
require separate historical authorization. A pause overrides that exception.
