# Administration data model

One run has a fresh trust root and per-role leaves. The immutable binding includes tenant, route, source, destination, purpose, profile, link and three pins. Never disclose the binding via audit. Roles are provisioned independently of requests.

- **Draft** starts at revision zero, disabled, with no grants. An editor selects the provisioned binding. A fresh draft invalidates earlier grant decisions. Its digest covers the binding, run and draft revision.
- **Approval** compares digest and expected current revision, grants and authenticated participant identities. Publication moves draft to active. Pause moves active to paused. Resume requires the paused revision and separate approver. Removing a grant disables traffic. A pause, revision change or lost authority invalidates outstanding work even after recovery.
- **Delivery** keeps its original identity, immutable route, current proof, lease, attempt count, ordering and holds. Management cannot change any of those properties. A valid retry enters the existing dispatch gate.
- **Audit** uses only the [contract](contracts/management.md) projection. Bound state and append the outcome while holding the same lock. Never evict a denial to permit a policy change. Failure to retain an outcome must prevent further release.
- **Custody** keeps the backup separate from the key. Restore has no policy import. The existing recovery generation fences old credentials. Expiry and teardown are terminal. Replaying an old record cannot recreate a run.
