# Integration decisions

## Source and practice

The [pinned peers](../../contracts/upstreams.lock.json) expose a signed publisher, receiver, loopback harness and independent durable receipt tables. Start with one confirmed Condition at version 1 in a finished encounter, correct it to version 2 and withdraw version 2. The 003 ledger requires the complete prior target set. Using an encounter-only notice for the first step would leave no exact Condition predecessor. Check the whole returned version set including the encounter. Use the practice's fresh nonce as the UUID request and guard the review revision through native acceptance.

## Rust and storage

Keep the existing 300-second trust lifetime and three-second TLS deadline. Bind roles to separately authenticated certificate leaves and use a fixed grant deadline. Commit reference ingestion with the 003 ledger before responding. Verify the signed handling proof before receiver persistence and reconcile identical repeats against durable evidence. Use the existing 30-second lease, three-attempt budget and controlled retry clock. Do not hold a policy mutex over peer I/O. Revalidate at release and prevent superseded reads even if an older receipt remains acknowledged.

## Isolation and evidence

Use a private pipe to the trusted pilot adapters. The public HTTPS client cannot assign policy, sequence, review revision or a successful native verification. Separate ephemeral direct and hub pairs, pinned Git exports, no host mounts and a PID 1 watchdog keep peer state disposable. Disable egress before minting run trust. Inject changed pins, stopped service, review drift, peer refusal and repeated identities. None can delegate to the offline checker. Hosted public-contract exercises cannot stand in for the private peer run.
