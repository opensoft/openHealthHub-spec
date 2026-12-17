# Transition data

| Record | Identity and contents | Invariant |
|---|---|---|
| Release pair | Approved source and candidate digests, signing identities, two manifests, platform and contract pins | Only the exact authorized forward pair |
| Installation | Target, cluster, private storage, binding, settings and roles | No substituted path, release, principal or target |
| Plan | Unique transition, expected component set, installation, generation, migration and return class | One immutable plan under exclusive ownership |
| Checkpoint | Sealed copy, independent revision and witness, original authority and deletion deadlines | Recheck before acceptance and any reversal |
| Upgrade journal | One committed migration record with plan and generation | Survives coordinated replacement of the recovery singleton |
| Independent progress | Authenticated ordered intents and outcomes tied to actual observed state | A missing or inconsistent observation blocks all advancement |
| Work inventory | Count and commitment evidence for jobs, proofs, consumed requests, holds, revocation, attempts and decisions | Never reconstruct authority or reset a retry counter |
| Handback | Component generation, health, peer comparison and separate authorization | One active sender at most |

## State transitions

A read-only plan precedes exclusive preparation, pause and drain, checkpoint
verification, additive migration, binary selection, verification and paused
handback. Persist intent first, check the actual effect and then record
completion. A reopened intent must match its exact precondition or a single
provable completed effect. Any other state escalates with the fence retained.
A failed health check may select compatible return or coordinated recovery.
Reconcile again after restore and before resume. Keep revoked bindings paused.

## Data limits

Retain only scoped commitments, versions, counters and opaque digests.
No native payload, facts, keys or arbitrary diagnostics in upgrade records.
Destroy volatile state on teardown or within 24 hours of creation. Limit
redacted evidence exports to 30 days. Copies inherit the earliest deadline.
