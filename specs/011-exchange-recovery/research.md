# Recovery design decisions

## Process and storage boundaries

The [010 runtime](../010-installed-peer-exchange/plan.md) ties the routing
index and delivery keys to process lifetime. A fresh launch of that pilot
would allocate a new schema. Instead supervise a dedicated internal Rust
executable over private pipes. Keep PostgreSQL on an isolated volatile
filesystem independent of that process. Use the existing locked cryptography.
Serialize durable updates, including worker ownership. Keep the witness and
original key material outside the restorable copy. A copied counter or an
in-memory worker map alone cannot detect rollback.

## Installed proof

Use independent source and receiver sessions over their existing Frappe
stores. Stop real application processes on both sides of commit. Read
committed rows through a separate connection after the stop. A lost reply
and a missing hub row are both insufficient to prove absence. The [installed
contract](../010-installed-peer-exchange/contracts/installed.md) requires
exact identity and effect evidence. Retain the original receipt and no facts.
Use an independent observer for job counts, generations and retained limits.

## Authorization and time

Keep the [management roles](../005-exchange-administration/contracts/management.md)
and independent grants. Bind control to provisioned identities, revision,
generation and current route. Neither an old credential nor a backup can
renew a lease, authorize a read or approve a handback. Use monotonic time
within a run with forward-only qualification offsets for exact boundaries.
A process-local timer would grant extra lifetime.

## Recovery choice

Restore only from this run's authenticated checkpoint. Retain later witness
evidence and compare both installed stores before any activation. A full
environment rollback would lose revocation and replay protection. Reject
incomplete evidence and leave unresolved items held. Drain or explicitly
hold work before either path switch. Both directions require the same
barrier and separate approval.
