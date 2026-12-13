# Feature 001 data model

| Entity | Identity and ownership | Validation and lifecycle |
| --- | --- | --- |
| Route | Tenant, source, destination, link, profile, purpose and immutable schema and mapping pins | Checker accepts a synthetic pilot snapshot only. Disabled or paused denies all. Active and historical grants differ. |
| Patient link | Verified peer relationship with its own 1.0 revocation and receipt | Historical permission is explicit. Intake or possession of a pointer does not confer authority. |
| Source event | Stable origin ID and native message ID for one change | Maps to one delivery in this profile. Identical replay retains its content and identity. |
| Fact pointer | Kind, opaque reference and bounded integer version | Final targets, exact advancing predecessor pairs or a complete withdrawal list. No content in notices. |
| Delivery and receipt | Route, recipient, delivery ID, action and event digest | Accepted is terminal for delivery only. Retry for a correction and reconcile for a withdrawal remain unresolved. |
| Review revision | Recipient decision linked to the version read | A fresh signed read creates usable evidence. Prior affected work is held. Already submitted work is reviewed separately. |

The Rust process has no persistent history. Native adapters own the test ledgers.
The harness discards temporary state on exit. A future server must authenticate
sources and independently establish relationship history and replay identity.
