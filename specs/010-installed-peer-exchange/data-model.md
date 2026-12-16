# Installed evidence model

| Entity | Key and invariant | Authority and lifetime |
|---|---|---|
| Pair | One tenant, source, practice, billing purpose, link, independent clinical, link and mapping pins | Site configuration and verified retired witness. No shared trust, cache, credentials, network or ledger between pairs |
| Route | Pair, revision, policy version, two matching opt-ins and distinct editor and publisher | Rust management journal. Disabled → draft → independently approved → active. Revocation pauses in the same revision. Separate approval to resume |
| Source event | Stable chart UUID, encounter, increasing versions and exact published pointers. A correction names the previous set | Chart signs and commits event, history and outbox atomically. Rollback leaves nothing |
| Delivery | Source event, native message, delivery ID, versioned digest and exact projected digest | Preserve the association across the chart ledger and Rust journal. Queued → leased → acknowledged only on proof. Pending predecessor or uncertainty cannot imply absence |
| Receipt | Exact issuer fingerprint, event UUID, content binding, accepted time, action and outcome | Committed practice decision plus signed reply. No retry, pending edge or conflicting evidence is acceptance |
| Review | Link, encounter, exact current pointers, fresh nonce, revision, authority and practice disposition | Practice alone. Re-evaluate on correction, loss of access and withdrawal. Keep submissions immutable |
| Historical authorization | Exact earlier publication, old link, explicit grant, active route and exact withdrawal identities | Only the matching pointer withdrawal can pass. Pause overrides all grants. No reads |
| Comparison | Independent view of each ledger and the direct path's equivalent decision | Compare local identities exactly and decisions semantically across pairs. Export only allowlisted aggregate results |

Keep native envelopes and clinical content within the peer boundaries.
Retain no facts in PostgreSQL, exports, browser storage or diagnostics.
Use volatile stores with independent expiry at teardown or within 24 hours,
whichever occurs first. Limit sanitized audit exports to 30 days. Keep
permanent project evidence to commands, input digests, limits and counts.
