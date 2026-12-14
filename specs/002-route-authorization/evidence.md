# Feature 002 review corrections

## Integrated verification

2026-12-13 · [Code under review](https://github.com/opensoft/openHealthHub-code/commit/04c55c9d0376cb0af313a00f968e80dd9d83c398) · [Reproduction](quickstart.md)

**93 local tests passed**. The 73 original cases comprise 57 compatibility
checks and 16 route checks. With 20 new cases the totals are 4 checker,
45 upstream, 8 comparison, 4 isolation, 31 authorization and 1 watchdog test.
Both upstream assemblies, all four component pins and both native schemas
matched the original lock. The comparison ran with loopback-only networking,
read-only inputs and disposable temporary storage. Rust 1.93.1 formatting
and Clippy with warnings denied passed for both crates.

### Regression sequence

- On `6198861` the fragmented handshake exceeded the deadline at 5.02 seconds.
  Rebinding, retirement, duplicate registrations, historical identity and
  alias checks failed. With the new permission fields alone the explicit
  operation, pause and historical grant checks still failed.
- On `73dd2d0` the existing 25 route checks passed. Six additional tests
  failed before the follow-up fix. A fresh verification could bypass a
  changed grant or pause. A stale writer could retire the current authority.
  A retired gate exposed its policy to updates. An old leaf could return
  under a new generation. Expired or rebound pause authority and link
  identifier collisions were accepted.
- The corrected tests enforce shared revisions by tenant and route, terminal
  teardown, key revocation, distinct identifiers and current pause scope.
  Separate tests cover withdrawal operations without their individual grant
  and both directions of the pause and retry permission split.
- On `531f7d6` the Linux supervisor regression failed when the readiness
  marker arrived with status 137. The Bubblewrap launcher expected 124.
  GNU timeout now preserves the killed child's status. The test checks a real
  child and rejects an early success, status 124 or a missing marker. This
  checks the status contract separately from namespace cleanup.
- On `f1c8a16` a sibling authority committed a pause while the release
  callback was still running. Serializing the check and effect exposed
  another failure. An operator waiting for that effect could still pause
  after its grant expired. The two-thread tests require an ordered release,
  denial after a committed pause and grant revalidation after lock waits.

### Isolation and limits

The first hosted Linux job [failed before admission](https://github.com/opensoft/openHealthHub-code/actions/runs/49215625630)
when the runner refused bubblewrap loopback setup. The Docker preflight
rejected a connected control and an unsupervised control independently.
A one-second PID 1 watchdog killed the probe. A new, read-only container
allowed loopback and had no external route on either IP family.
The five-minute supervisor and isolation binary precede authorization. The
hosted job covers the watchdog test, four checker tests and 35 route tests. The 53
private peer checks remain a separate local qualification.

On 2026-12-13 Brett Heap approved a [one-time exception to gate 1.2](../../openspec/changes/add-exchange-runtime/002-gate-1.2-exception.md)
for the missed first-run verification timing in 002. The original run lacks
independent pre-run evidence of blocked egress and externally enforced expiry.
The owner accepted the corrected reruns as the current baseline. They cannot
establish the original conditions. No backups or runtime audit exports were
created. Backup retirement and day-30 deletion remain untested and required
under ADM3. The owner held T013 pending separate review.

On 2026-12-14 Brett Heap [admitted 002 under T013](../../openspec/changes/add-exchange-runtime/002-admission.md)
on the reviewed heads and accepted the SonarCloud and Sourcery limitations.
All 93 tests passed again on the same code revision. QA stays unchanged.
Merging and starting 003 remain on hold.

## Earlier revision

2026-12-13 · [Owner decision](../../openspec/changes/add-exchange-runtime/owner-ratification.md)
· [Tested code](https://github.com/opensoft/openHealthHub-code/commit/73dd2d0fea283889dcf28e29a35b4e74dc2725e8)

### Reproduction and red tests

Use the [quickstart](quickstart.md) on Ubuntu 26.04. Original local results
appear below for provenance. They did not verify isolation independently.

Before correcting the guard at `6198861`, four new regressions failed on
a rebound read, changed withdrawal identity, ambiguous registration and
reuse of saved policy after teardown. The trickle test took 5.53 seconds
against a three-second handshake budget. The per-operation grants and
reconciliation cases failed to compile against the earlier API.

The first abandonment probe also failed. Killing the outer launcher left a
child holding the pipe. The revised harness puts GNU timeout at PID 1 inside
the disposable namespace. The short preflight proved expiration and pipe EOF
for an uncooperative descendant. A separate supervised namespace verified
loopback availability, both IP families without external routes, no home or
drive mounts and a zero core limit. No test trust was provisioned until those
checks passed. Failure of the isolation binary prevents authorization tests.

### Aggregate readback

- Locked offline execution passed four isolation and 21 authorization tests.
  The fragmented handshake stopped at the three-second budget. Both crates
  passed formatting and Clippy with warnings denied.
- All seven operations were tested for two consumers sharing a tenant, issuer
  and source event, with different destinations, audiences, credentials,
  message and delivery IDs. Tests include per-operation revocation, duplicate
  actor and role denial, reconciliation, expiry without a sleep, saved policy,
  shared run retirement and separately bound historical identities and versions.
- The 57 original tests passed again. Four checker tests ran offline. The
  pinned comparison driver verified both assemblies, all four component revisions
  and both native schema digests before 45 peer and eight comparison tests
  in a disposable network namespace with temporary storage.
- No site, persistent storage, backups, live grants, direct delivery or QA
  settings were involved. No runtime exports were created. The later ADM3
  storage, backup and audit retention duties remain untested. Gate 1.2 remained
  open at that revision because the original pre-run evidence was incomplete.
  These reruns cannot retroactively attest to the first run.

Hosted check results and review status belong to the PRs. Neither this evidence
nor a successful CI run confers admission for 003.

---

## Original run before review


2026-12-13 · [Decision](../../openspec/changes/add-exchange-runtime/owner-ratification.md)
· Starting assembly `5fe25f897e7a07883be0e36fa2573789cf196d7c`
· Tested code `6198861015bcd2a24ce4f1f0a2454e85cda316b7`

### Entry

Assembly naming, manifest, both gitlinks, both tree hashes, upstream lock,
native schema checks and all 57 original checks passed. The merged assembly
pin was also verified directly against GitHub trees. Hosted validation on
the pin PR skipped its private-repository check. Feature 002 uses independent
local branches and has no hosted result.

### Test-first evidence

Run from `code/route-authorization` with the [reproduction steps](quickstart.md).

- The isolation suite first failed with E0432, missing transport. The three
  tests passed before exercising role grants.
- The story suite first failed to compile without the operation type. With
  deny-all stubs, six of eight tests failed, including all three positive paths.
  A guard that simply refuses all requests cannot satisfy this suite.
- A later negative test caught normalization of uppercase UUIDs. Requiring
  canonical text fixed it. Replacing the deprecated TLS provider with AWS-LC
  cleared the strict lint finding.

### Final results

| Scope | Result |
| --- | --- |
| FR-001, FR-007 and SC-004 | Three isolation tests passed. Fresh root per lab, authenticated loopback, foreign and absent credentials refused, non-local addresses rejected before dialing, controlled expiry and teardown. |
| FR-001 through FR-003 and SC-001 | Role matrix, independent consumers, conflict, exact pins and identifier validation passed. |
| FR-004, FR-005 and SC-002 | No final effect after revocation, key change, recovery, pause, expiry, stale policy or authority outage. Unavailable pause state denies new work. |
| FR-006 and SC-003 | Only the bound withdrawal survives ordinary revocation. Unknown publication, changed target, duplicates, reads and paused or disabled routes refused. |
| Crate checks | 13 authorization tests and 3 isolation tests passed in the final locked offline run. Formatting and Clippy with warnings denied passed. |
| Phase 1 compatibility | 4 Rust, 45 upstream and 8 comparison tests passed. Original checker and contracts unchanged. |

### Evidence limits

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
