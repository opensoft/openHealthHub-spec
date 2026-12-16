# Internal recovery contract

Follow the [ratified design](../../../openspec/changes/recover-exchange-service/design.md),
[delivery](../../003-durable-delivery/contracts/delivery.md) and
[management](../../005-exchange-administration/contracts/management.md).
The supervisor provisions one synthetic binding. No caller chooses a
database, filesystem path, verifier, peer URL, role, time or policy. There
is no public recovery API. Only private authenticated or process-confined
channels carry evidence. Validate the closed message shape and fail closed.

| Operation | Preconditions | Observable postcondition |
|---|---|---|
| Open or restart | Same independent run, ledger, generation, original bounds and current authority | No implicit initialization on missing state. Recover only original committed work. |
| Acquire and deliver | Live bilateral authority, eligible sequence, active path and worker capacity | Durable attempt and unique 30-second lease before send. Recheck at effect. |
| Resolve | Original identity, current token and generation before expiry or independent successor reconciliation | Exact practice commitment settles once. Only proven absence permits eligible retry after 2 then 4 seconds. Maximum three attempts. |
| Consume | Exact authorized request and current generation | Persist one-use identity before release. Require fresh authority at release. |
| Restore | Same-run checkpoint, valid lifetime and independent high-water evidence | Advance generation, invalidate former capabilities, preserve newer holds, revoked rights and consumed requests. Stay paused. |
| Reconcile | Fresh independent source, hub, practice and witness records agree on every item or explicit hold | Bind evidence to current revision. Any uncertainty or later change blocks approval. |
| Activate | Distinct provisioned approver, matching revision and checkpoint, current grants and unspent lifetime | Exactly one path starts beyond checkpoint. Previous worker or sender cannot commit. |
| Retire or remove | Time, decision exhaustion or teardown | Refuse further mutations. Destroy keys, data, snapshots and restored copies on original schedule. |

A normal completion requires dispatch. The receiving transaction obtains a
single current permit before commit and observes the earlier of lease
and service expiry. A fresh destination proof may instead settle an
uncertain sent delivery while paused, without reactivating its old token.
If the acquisition reply was lost, independently verified absence binds
the exact delivery and attempt after lease expiry. Only an immediately
subsequent authorized decision can activate a compared revision.

For an interrupted write, the authenticated pending image carries the
prior witness digest and the PostgreSQL transaction identity in a
cluster-bound context. Promote only a committed successor matching the
database. Discard only a proven abort with the prior row and witness
intact. Preserve the previous checkpoint until the new digest commits.

Check identity and revocation at every protected action. Respect historical
withdrawal limits. Never export payloads, proofs, addresses or credentials.
Surface discrepancy categories and aggregate counts only. The independent
observer uses committed evidence and original bounds even if no worker survives.
