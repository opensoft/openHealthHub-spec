# Interface trace for feature 001

The [billing profile](../../../contracts/v1/README.md) and [upstream lock](../../../contracts/upstreams.lock.json)
own the exact wire definitions. This page links existing contracts without copying them.

| Input | Requirement | Boundary checked |
| --- | --- | --- |
| [Trusted route](../../../contracts/v1/route.schema.json) | FR-008, FR-010 | Configured binding, grant and pause |
| [Event](../../../contracts/v1/event.schema.json) | FR-004, FR-005, FR-007 | Exact version pointers, field closure and lineage |
| [Read request](../../../contracts/v1/facts-read.schema.json) | FR-003, FR-004 | Shape of request. Native signed response and freshness checked separately |
| [Receipt](../../../contracts/v1/receipt.schema.json) | FR-006, FR-008, FR-009 | Destination, action, digest and disposition |
| [Mapping](../../../contracts/v1/openchart-mapping.json) | FR-001, FR-008 | SHA-256 of exact mapping bytes and native pins |

No HTTP listener is implemented in the Rust checker. Examples are synthetic
input bundles. A future authorization service must resolve routes itself.
