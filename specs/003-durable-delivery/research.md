# Delivery decisions

## Inputs
[Approved P2-1 through P2-4](../../openspec/changes/add-exchange-runtime/owner-ratification.md) and [design](../../openspec/changes/add-exchange-runtime/design.md) bound this work. The [clarification pass](spec.md) found no open product decision. Timeouts and budgets below are synthetic test choices.

| Decision | Rationale and alternatives |
| --- | --- |
| Use a separate Rust crate with synchronous PostgreSQL transactions over a private Unix socket. | Independent connections exercise real contention. In-memory queues and split destination commits lose acknowledged work. Limit concurrency to a small test pool. |
| Retain the source change and exact destination event separately. | One source event can have two legitimate recipients. Hashing a whole delivery as the source identity would reject the second grant. Verify the ordered v1 event per delivery using the [profile](../../contracts/v1/README.md). |
| Reuse the 002 authority with authenticated loopback peers and a trusted policy per work item. | The authority protects role, route, identities and current policy. It does not check the event digest, disposition, previous targets or lease. Do those in 003. A previously allowed request cannot authorize a retry. |
| Fence by relationship and encounter. Lock before a state transition and check again before commit. | Blind timeout retries can repeat a committed effect. Require an authenticated inbox lookup. Match the complete target set by kind and reference. The standalone final and correction examples target different kinds and cannot serve as a successful chain. |
| Use 30-second leases and three attempts total with 2 and 4 second delays. | A controlled, nondecreasing clock can exercise the exact deadline without sleeping. No policy grants unlimited attempts. |
| Keep a separate recovery witness outside the hub backup. | A snapshot alone cannot establish absence. Keep current generation, high water, uses and revocations live during restore. Recreate trust under separate approval. |
| Use per-run authenticated encryption and keyed indexes. | A plaintext digest of low-entropy identifiers leaks correlations across runs. Use volatile keys outside PostgreSQL and its backup. Use an independent watchdog far shorter than 24 hours and a controlled expiry probe for 24 hours and 30 days. |

No production migration, performance target or additional clinical contract follows from this choice.
