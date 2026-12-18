# Design research · 015

The [ratified design](../../openspec/changes/add-persistent-deployment-profile/design.md) fixes the target and approval boundaries. Three read-only reviews checked these choices against code at `8cd3c3b700ad2bc496fe96891e50054d26d25513`. No live systems were sampled.

## Release and custody

Choose a separate, signed, closed inventory. Reuse the bounded read, canonical packaging and detached Ed25519 verification patterns of `code/operations/{bundle,intake,evidence14}.py`. Pin the expected digest and signer through independent custody. Inspect the real target as in `code/distribution/target.py`. A manifest that supplies its own root cannot prove provenance. Extending the earlier member set or the short rehearsal timers would invalidate the frozen release. Keep the clinical profile `openchart-billing-v1` separate from the deployment identifier.

A role model based only on `code/distribution/configuration.py` boot secrets cannot invalidate a prior grant during an operation. Use separately generated synthetic vault, issuer, signer, approval, installation, operating and participant identities. Require disjoint mediated and direct peers. Recheck signed scope, validity and revocation at operation and effect. Keep the external stop path usable during custody failure.

## Sender and evidence

In `code/durable-delivery/src/bin/recovery/{state,auth,journal}.rs` boot, elapsed time, consumption and keys are coupled. Reopening a new boot or extending its limits could hide lost authority. Use a separate Rust entry point, durable aggregate, exclusive PostgreSQL ownership and independently witnessed transitions. Bind a single-use successor decision to the last fenced checkpoint. Keep revocations, pending work and spent requests. Enforce fencing at the recipient as well as at sender selection.

In `code/durable-delivery/src/lib.rs` a calculated expected proof can check consistency only. Compare independently acquired native histories as in `code/installed/{committed,observer}.py`. Use the vote and transient release boundaries from `code/recovery/rehearse.py` and `code/installed/handoff.py`. No 015 approval exists for 010's lost-reply adapter. Hold unsupported outcomes. Require independently proven absence, lease expiry, remaining attempts, backoff and explicit retry authority before reusing an identity.

## Observation, recovery and removal

The five slots in `code/operations/receiver.py` and bounded instance counters in `monitor.py` cannot establish day-long service. Keep a separate installation clock and observation stream. Count per-generation work separately from interval totals. Separate interruption drills from the continuous run. Synthetic clocks can exercise boundary logic only. A staffed shift and uninterrupted day must be observed.

Use independent removal canaries and real teardown checks alongside the controlled boundaries in `code/ci/retention.py` and `code/installed/abandon.py`. A single ledger kept for the full day would exceed the oldest-copy limit with setup and cleanup. Close and destroy sets under the same observer, with independent trust for the next set. Recover to witnessed pause and reconcile before a separate resume. Keep site-specific evidence open.
