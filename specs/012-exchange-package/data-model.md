# Release and installation records

- **Release** · Version, exact source revisions, selected builders and platform, tool versions, dependency and license inventory, separately required inputs, clinical pins, migration identities and ordered file hashes. No site-specific material.
- **Attestation** · Signature over a domain-separated release digest. Expected signer comes from an independent channel. The signing key is absent on the target.
- **Plan** · Closed versioned configuration for a single synthetic binding. Contains the target identity, pinned contracts, isolation and resource limits, retention and distinct credential references. No embedded key or activation flag.
- **Reservation** · Durable ownership binding for one target, release, verified plan and credential set. A repeat may use only the same binding. Unrelated files have no installation owner.
- **Ledger** · Private PostgreSQL cluster, schema revision, encrypted recovery record and independent witness. The service owns all transitions after initialization. A restart reopens the existing state. Missing or contradictory evidence stops it.

## Lifecycle

| State | Permitted next step | Refusal |
|---|---|---|
| Empty | Verify independently, then reserve | Any missing prerequisite, unrelated occupied installation path or unsupported plan |
| Reserved or staged | Build offline and verify or reverse owned setup | No traffic, no change to another owner's data |
| Initialized | Publish the complete installation with no grant | No activation by configuration |
| Installed | Inspect, start, stop, repeat or remove under exclusive ownership | No reinitialization, conflicting release or renewed limits |
| Running | Serve authorized operations or stop | No concurrent installer mutation or automatic approval |
| Removing | Finish only verified owned cleanup | No unrelated deletion or service startup |

An interrupted publication yields either complete installed state or a
recoverable private stage. On expiry or failure the independent watchdog
removes the disposable environment and all its credentials.
