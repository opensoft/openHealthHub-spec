# Feature 002 local evidence

2026-12-13 · [Decision](../../openspec/changes/add-exchange-runtime/owner-ratification.md)
· Starting assembly `5fe25f897e7a07883be0e36fa2573789cf196d7c`
· Tested code `6198861015bcd2a24ce4f1f0a2454e85cda316b7`

## Entry

Assembly naming, manifest, both gitlinks, both tree hashes, upstream lock,
native schema checks and all 57 original checks passed. The merged assembly
pin was also verified directly against GitHub trees. Hosted validation on
the pin PR skipped its private-repository check. Feature 002 uses independent
local branches and has no hosted result.

## Test-first evidence

Run from `code/route-authorization` with the [reproduction steps](quickstart.md).

- The isolation suite first failed with E0432, missing transport. The three
  tests passed before exercising role grants.
- The story suite first failed to compile without the operation type. With
  deny-all stubs, six of eight tests failed, including all three positive paths.
  A guard that simply refuses all requests cannot satisfy this suite.
- A later negative test caught normalization of uppercase UUIDs. Requiring
  canonical text fixed it. Replacing the deprecated TLS provider with AWS-LC
  cleared the strict lint finding.

## Final results

| Scope | Result |
| --- | --- |
| FR-001, FR-007 and SC-004 | Three isolation tests passed. Fresh root per lab, authenticated loopback, foreign and absent credentials refused, non-local addresses rejected before dialing, controlled expiry and teardown. |
| FR-001 through FR-003 and SC-001 | Role matrix, independent consumers, conflict, exact pins and identifier validation passed. |
| FR-004, FR-005 and SC-002 | No final effect after revocation, key change, recovery, pause, expiry, stale policy or authority outage. Unavailable pause state denies new work. |
| FR-006 and SC-003 | Only the bound withdrawal survives ordinary revocation. Unknown publication, changed target, duplicates, reads and paused or disabled routes refused. |
| Crate checks | 13 authorization tests and 3 isolation tests passed in the final locked offline run. Formatting and Clippy with warnings denied passed. |
| Phase 1 compatibility | 4 Rust, 45 upstream and 8 comparison tests passed. Original checker and contracts unchanged. |

## Evidence limits

These tests use in-memory synthetic service registrations and preverified work.
The handshake supplies authenticated identity evidence. There is no HTTP
application listener, native signature adapter, persistent audit store, database
or real authority service. Runtime credentials are generated in memory and
discarded with the test process. The harness limits socket paths to loopback
and tests deadline enforcement. This does not establish independent network
policy, real backup erasure or a 30-day export purge. No runtime exports are
created. The 30-day disposal exercise belongs to ADM3 before any exports exist.

No shared QA, site, direct queue, deployment or OpenEMR changes. Local review
and regression results do not confer feature admission. Require separate
review, hosted validation and admission before starting 003.
