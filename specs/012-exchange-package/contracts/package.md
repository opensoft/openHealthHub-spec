# Distribution and operator contract v1

## Release

Version 0.12.0 for Linux amd64. Normalize an uncompressed tar archive
with fixed modes, timestamp zero, numeric owners zero and ordered regular
files. Accept only the canonical encoding and bounded inventory. Reject
extra data, duplicate names, path traversal, links, devices, altered modes,
substitution and omission. Bind the manifest to the exact archive with an
external Ed25519 signature. Compare the release digest and approved signer
against independent inputs. Never invoke package code to establish initial
trust.

The operator receives an independently verified bootstrap, signed release,
expected public key, offline platform and prerequisite inventory. The
archive contains the optimized service, supervisor, administration app,
participant clients, peer adapters, database migration instructions,
configuration schema, inert example, license inventory and guide.
No private peers, fixtures, databases, certificates, secrets, test controllers
or synthetic provisioning are payload members. Treat redistribution as
restricted pending separate review.

## Plan

Accept only unambiguous bounded JSON with a supported version and exact
fields and types. Require canonical distinct tenant, chart, practice,
route and link identifiers, scope for billing only and the
[three approved pins](../../010-installed-peer-exchange/contracts/installed.md).
Require a dedicated local database and private transport, loopback only,
explicit resource bounds and original retention and authorization limits.
Resolve each named reference from a separately provisioned private source.
Reject empty, shared, unknown or missing keys and cross-target inputs.
No path, arbitrary command, callback URL, grant, revision, override, clock
or credential value can be selected by configuration.

## Lifecycle

- Verify trust, inventory, platform, input identities, closed plan and target before durable mutation. A successful preflight grants nothing.
- Apply under exclusive ownership. Stage only approved files and initialize the [011 schema](../../011-exchange-recovery/contracts/recovery.md) on the private cluster. Publish disabled. Return version, schema and state without sensitive data.
- Start through supervision with the verified plan, role credentials, original witness, fresh authority checks and no shared database. Deliver signed commands only over the private channel. The service checks current authority on every effect.
- Stop before restart or removal. Restart reopens committed state. Verify the same expiry, decisions and receipts. Reject parallel writers, mismatched identities, ambiguous recovery and altered assets.
- Repeating the same plan preserves the installed state. Resume or reverse an interrupted setup only under the same reservation. Remove owned resources only. Verify unrelated content and permissions. The independent watchdog bounds the lifetime of each rehearsal.

Version, status and category-only errors may be recorded. Never echo input
values, material from the role store, service messages or native evidence.
Observe the original 64 decisions and 240 seconds, removal at teardown or
24 hours at the latest and a maximum 30 days for redacted run exports.
