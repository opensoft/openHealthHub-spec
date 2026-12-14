# Internal authorization contract

The [profile](../../../contracts/v1/README.md) remains unchanged. The operation
and binding are typed inputs to a local guard. The adapter derives operation
type from the actual action, authenticates native input and resolves published
evidence independently. Never deserialize caller-supplied policy or grants.

| Operation | Authenticated role | Historical exception |
| --- | --- | --- |
| Event | Publisher | Exact withdrawal only |
| Dispatch | Worker | Exact withdrawal only |
| Retry request | Scoped operator | Same verified withdrawal identity only |
| Receipt | Recipient | Same withdrawal only |
| Status, capabilities | Publisher or recipient | None |
| Facts read | Recipient | None |
| Pause | Scoped operator | May block any route in its scope |

The role matrix is an upper bound. An active registration must also grant the
individual operation. Pause is a separate control permission. Reject ambiguous
active leaves, roles and subjects in the relationship. Bind historical permits
to the original link, publication, withdrawal, message and delivery. All five
identifiers must be distinct. Match the permit's versions against both the
request and the independent publication record.

A caller cannot choose another participant, submit a route snapshot or grant
itself permissions. A failed check returns one opaque denial. Record a count
only. A successful entry returns an opaque attempt. A successful completion
consumes it and permits only the bound operation under current authority.
A sibling cannot commit a pause, revocation or retirement between the final
revision check and the bounded local effect. The run lock covers both.
Do not re-enter the same run or perform network I/O in that callback.
An operator waiting for the lock still needs an unexpired pause grant.
A retry must use an existing eligible identity. A transport retry request is
distinct from the receipt disposition called retry in the v1 profile.

Fixture administrators model trusted provisioning. HTTP parsing, signed
native ingress, durable retry eligibility and administrative endpoints remain
separate work. No handler may infer authority from a successful test fixture.
