# Feature 002 decisions

## Authentication

Use rustls 0.23 with its AWS-LC provider, TLS 1.3 and mandatory peer certificates.
Generate a short-lived root and service leaves in memory with rcgen in tests.
Trust only that run's root. Authenticate the server by name and the client
by chain and exact registered leaf digest. Bind the digest to an issuer,
subject, audience, tenant, role, validity interval and generation. Do not use
host trust, bearer strings, early data or session tickets. An in-process
boolean would miss the transport and cross-run failure cases.

## Isolation and retention

Use a separate Rust crate and lockfile. The existing offline binary remains
independent. Generate only artificial IDs. No site clients, disk state, outbox,
facts, backup, key files or runtime exports. Limit the listener and client to
numeric loopback. Test address rejection without contacting an external host.
Run offline with a bounded process lifetime. A clock test must prove admission
ends at the earlier of expiry or teardown. Memory is scoped to the run.
A durable encrypted store, external cleanup and audit exports belong to later
features and must be tested before those stores exist in a pilot.

## Authorization

Use a trusted policy per relationship with immutable binding and a generation
counter. Changing any policy invalidates all its pending work. Consume a
single-use attempt at a fresh check under exclusive access before a local
effect. Keeping an allow response for later use could survive a pause.
The management UI has no role in the decision path.

## Historical evidence

The [correction](../../contracts/v1/examples/correction.json) and
[withdrawal](../../contracts/v1/examples/withdrawal.json) use distinct source
event IDs. Bind an authorized withdrawal to its original publication internally.
Compare exact maps of kind and reference to version, rejecting duplicates before
comparison. Do not add fields to the closed profile or treat a digest as
authentication. A fresh native signature check is a later adapter obligation.
