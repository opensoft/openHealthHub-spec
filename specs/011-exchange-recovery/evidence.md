
# Recovery qualification record

## Entry on 16 December 2026 Pacific

[011 authorization](../../openspec/changes/recover-exchange-service/decision.md)
follows the [010 record](../010-installed-peer-exchange/evidence.md).
Verified all hosted main heads, local main and origin/main, parent pairs,
reviewed trees and the two sorted SHA-256 digests before selection.

| Repository | Verified merge | Tree SHA-256 or gate |
|---|---|---|
| Assembly | `0bfe631f4d3db2c2a1bd18b23c740ce90f1e5f7b` | Gitlinks, manifest, naming, workflow references, 11 protected files passed |
| Spec | `5849baaf93a0495f1a2b60452c7c40780cfd4eef` | `e5d4b19cbb18daa33fd935633c80ddf3a2b2aec583cdd4cfe2ed23812a8339e3` |
| Code | `6125823267cc6f042976659692412ff8dbc572e9` | `4fdd846b15be465e49ded2668acc021e187c210ddb60d088b2c8c24f7978599f` |

Confirmed Samsung placement and protected 002 at all three original heads.
Preserved status, staged entries, index bytes, seven modified files, five
untracked files, ignored selection, modes, digests and stashes. Under Q2
selected only `011-exchange-recovery` in all three repositories, setting
both feature variables explicitly. Creator returned `spec/specs/011-exchange-recovery/spec.md`.

## T001–T002 · Spec Kit

Ran the host specify, clarify, plan, tasks and read-only analysis sequence.
Used the explicit creator, paths-only prerequisites, setup-plan and task
prerequisites with tasks required and included. Recorded the [analysis](analysis.md)
separately. Updated the assembly plan link. All ten pinned core hashes
matched. No suite has run.

## T003 · Verified inputs before any suite

Used [010 input checks](../010-installed-peer-exchange/quickstart.md) with
011 selected and the locked CLI integrity check. OpenSpec 1.12.0 on Node
22.24.0, 80 dependencies installed with scripts disabled, normalized tarball
SHA-256 `899c274a6451aaa6fdccf1000ac9cbe16fe67ca3842ce83e7aad9c0ee3a39072`.
Offline strict validation passed for recover-exchange-service and all 11 changes.
Verified six bare upstream commits, four gitlinks, canonical schemas and
four packaged copies. Matched contract lock e53c186c and mapping b29b3169.
Matched 006 archive, package and extension inventories, 40/40 platform checks
and ineligible status. Matched 007 archive and 21 blobs, bench and OS
inventories, 008 browser, driver and profiles. Verified all eight wheels
against the pinned chart lock, 010 archive and 23 blobs, layer chain,
imports and inventory against the [010 digests](../010-installed-peer-exchange/evidence.md).
The 21 installed sources hash to 9ba1b9ec. The current exchange image
`sha256:b80f15d1ffbfad1e52fa7b8ba33da59a2c35ef94af43f45b78f8f3aeb500dd0e`
has a different image ID. Matched the 13-layer layout, ten base layers,
configuration, all 19 packaged files, exchange 90a52c2c, seccomp df79d556
and package c5280853 digests. No input drift in the service or installed peers.

### Recovery inputs and observation plan

Pin the predecessor code tree above, including Dockerfile.delivery 5dc4f0a7,
locked Rust dependencies 4f4fca2d, supervision 949c79da, retention 4535baf2,
preflight fa95bc06, installed site 3abf1d57 and committed reader f4be5134.
In the verified image measured these SHA-256 values.

| Input | SHA-256 |
|---|---|
| Python 3.12.16 | `4dbf3143240288fb2170257ffaa7bd030cdda5d2703d1f5f30b627042267e2e3` |
| Independent timeout | `5ef0eaaaa4220593add7716aad74da927ca3bb10605e964330de64fecc3ef15e` |
| PostgreSQL 15.20 | `4d22e86a2fe2e869b2d16e8e050d540f7a8506dee5ae6ed40a55f51646a4420d` |
| pg_ctl | `7fdcf20418124116a569ad6b31b7b0c2cfc45833c9f680c0d9497254ca56be68` |
| psql | `a1a88af404a5780be42feac5407e705bc665fa70a02de68c029222702793d925` |

No existing 011 implementation is assumed. Provision new run-bound keys,
an authenticated journal, private external witness excluded from the
checkpoint, monotonic creation and decision limits. Observe source and
receiver commits from other sessions after actual process loss. Observe
PostgreSQL from a separate reader around Rust service and worker death,
database restart and fenced restore. Compare against the independent
witness before approval. Recheck every new artifact and relevant isolation
conditions before first use.

### Isolation clearance before first suite

All initial probes passed. Independently checked private and Rust profiles,
assessment, delivery, exchange, Frappe, participant file, process and
network confinement, Chromium sandbox alone and paired, and six peer
installations with 24 separate namespace identities. Verified independent
timeout, fresh trust, teardown, 24-hour and day-30 controls. Normal and
abandoned exits were 0 and 137 respectively with confirmed removal.

For recovery used the frozen peer image twice and exchange image once.
Observed 12 disjoint network, PID, mount and IPC identities. Verified
private loopback, external IPv4 and IPv6 denied, nonroot, no host mounts,
ports, logging or added capabilities, read-only roots, 256 process limit,
768 MiB hub and 3 GiB peer memory caps without extra swap, bounded noexec
tmpfs. Created private mode-0600 witness, checkpoint, restored copy and key
canaries. Confirmed fork isolation and persistent database cluster identity
through a real PostgreSQL stop and start on a private peer-authenticated
socket without TCP. Verified voluntary teardown and independent watchdog
expiry, then an empty scoped Docker inventory. Original 010 code unchanged.
T003 cleared before any suite.

## T004 · Baseline after clearance

Reproduced the [010 commands and distinct counts](../010-installed-peer-exchange/evidence.md)
with 011 explicitly selected. 628 passed, zero failed, zero local skips.
Private 54, Rust 39, launchers 2, delivery 44, protocol 24, native 11,
administration 35, assessment 132 including installed and zero eligible
targets, Frappe 16, screen 19+10+18+24+30+11, participant 45+8, trace and
paths 19+2+1, installed fixture 9+36+5+16 and installed cases 18. Counted
repeated protocol and management runs once. The installed wrapper verified
four runs in 722.959 seconds. An independent observer confirmed all nine
runtimes and image configurations in each of four installations. No scoped
remnants. No change to 010 code before completion. Separately checked
Rust and Cargo 1.93.1, rustfmt 1.8.0 and Clippy 0.1.93 on the dependency
stage and matched Cargo.lock.

## T005 · Trace regression

`python3 -IB spec/ci/test_trace.py` initially failed in all three new
mutations. It accepted an unmapped recovery task, unknown story and
missing requirement. Added the 011 trace check. The unchanged 22 tests
passed. `python3 -IB spec/ci/trace.py` confirmed 15 identifiers, 17 tasks
and four stories.

## T006 · Restart regressions

After matching test input hashes and repeating the private recovery probes,
ran the new probes via `code/recovery/qualify.py` against the frozen exchange
image. All eight initial and then 11 expanded cases reported the missing
restartable executable. A separate packaging assertion confirmed the absent
target. Rechecked the six-peer isolation and input inventory. The first
harness invocation could not import its sibling under isolated Python. Fixed
the test import and repeated `python3 -IB code/recovery/rehearse.py "$PEERS"`.
Only the second failure counts. The actual installed source refused the
crash-before-commit operation at installed_cases.py line 9.

First recovery build used the same locked dependencies and shared binding
and item validators. Confirmed the delivery build target and binary b3531610,
configuration, existing packaged inventory, Rust and Cargo 1.93.1, private
socket restart, isolated normal and abandoned cleanup. The first 11-case
run passed ten. Reproduced acceptance of an extraneous notification field
in a new single-purpose assertion. Two of 12 failed before tightening
deserialization.

### Service verification

Applied a closed field set to the opaque Item. Verified the recovery target
and 14 layers, existing runtime configuration and packaged sources on the
updated build. The shared validator visibility and Item decoding change
also rebuilt the exchange executable. Reverified the dependency lock,
packages, seccomp, independent preflight and normal and abandoned recovery
probes. All 12 cases passed on recovery binary 97399b93. The negative
probe now rejects an additional field. Stopped the Rust process while
blocked on the independent PostgreSQL lock and again after a separate
reader observed persistence before acknowledgement. Reopened the same
database and rejected absent or altered witness, identity mismatch,
stale pause evidence, unverified grants and repeated initialization.

### Installed source and hub

The supervised site fixture starts the real installed application in a
separate process with the original MariaDB store. Rechecked installed
inventory 8614fd98, recovery input 87fbc377 and the seven-runtime
configuration including private IPC, PostgreSQL restart, all 28 namespace
identities, normal removal and abandonment. Repeated the installed assertion
against the verified recovery image. SIGKILL before source commit left all
counts unchanged. After commit a fresh application recovered one outbox
entry. Stopping Rust before its write and after durable ingestion preserved
respectively zero and one jobs. After database restart the same identity
was recognized once and no acknowledgement or receiver effect escaped.
The installed exercise passed and removed its runtimes. Delivery of this
recovered commitment follows in US2.

## T008 · Worker and practice regressions

Rechecked the new input inventory and ran the existing isolated recovery
runner on the T007 build. All six new cases failed, then eight of 20 failed
when the send fence and malformed request cases were included. No lease or
receipt command was available and the gap was not held. Repeated the
installed exercise with the worker and receiver assertion. The T007 source
case passed and the new check stopped at installed_cases.py line 34 because
no supervised worker recovery operation existed.

## T009 · Worker recovery

Reverified binary e36d5c21, packaging and isolated three- and seven-runtime
probes, updated inputs 7a02ee4d. The same 20 service tests passed including
actual 30-second lease expiry, 2- and 4-second waits, three attempts,
late completions, a two-slot bound, gap and unrelated progress. The
installed cases passed with normal cleanup. Killed a separate worker
after acquisition, restarted the service, verified exact scoped absence,
then retried only beyond expiry and backoff. Stopped the practice
application after commit and recovered the original signed response
against its committed receipt in a fresh session. Stopped a second
transaction before commit, independently verified no receipt and retried
only after the additional native scheduler delay. Two jobs, two receipts,
two accepted intents, zero outstanding envelopes and no change to billing
or batches. Held or unverified outcomes never authorize a blind resend.

## T010 · Restore regressions

The first seven and then nine isolated restore cases failed because the
service had no authenticated checkpoint operation. The installed additions
also failed at the first backup request in both scenarios. The same run
found an intermittent failure entering chart retry at installed_cases.py
line 53. The previous installed run had passed. Two new chart timing
assertions failed for a missing independent due-time check. Implemented
the bounded check against the installed chart schedule. Both cases in
`python3 -IB code/recovery/test_schedule.py` passed. This replaces the
fixed extra wait. The native scheduler must also independently accept the
same original identity, due status, attempt and retry reason.

### Restore service

Rechecked the packaged service cd718e08 and the affected inputs and
isolation probes. All nine restore checks passed. Verified physical hub
storage replacement, authenticated restored bytes and independent witness,
stale or corrupted backup rejection, consumption, revocation, failed and
successful comparisons, key rotation, separate approval and the pause
barrier. Installed confirmation remains a separate gate.

### Installed restore and retry verification

The first combined run exposed an early wake. The source still reported
a positive wait on the second observation, so the exercise stopped.
Added early-wake and stuck-timer tests and confirmed both failed before
adding a bounded read-only wait. All four schedule tests then passed.
Rechecked the source and test inventories, independent isolation with
28 distinct namespaces and the installed run. The source supplied
permission to retry only once the original record was actually due.

All 29 combined service checks and four installed cases passed. Verified
rollback and committed delivery again, then backed up before the third
event, accepted it, performed the installed review and consumed its
actual nonce. Reconciled the outboxes, practice receipts, consumption
records and witnessed state. A mismatch and an operator's resume both
failed. A different approver resumed only on the matching revision.
Rejected replay. In a separate transition a link ended at both peers
and remained unusable after stale restore. Verified runtime removal,
Rust formatting and Clippy for all targets with warnings denied.

## T012 · Reversal and lifetime regressions

On T011, all five new sender and budget tests failed before adding the
direct identity, sender transfer and retirement status. The separate
duration case failed on missing retirement status and the release command
omitted that case. The abandonment test already passed with the existing
watchdog on a populated recovery installation. No change to that mechanism
was needed. The first installed run mixed the older service with a newer
role set during startup. Excluded it. Repeated using the complete driver
from c1401d1 and prior executable cd718e08. Four preceding cases passed.
The new installed test failed precisely at the first fence on line 100.
The independent workflow test failed on a missing recovery job before
adding the job. It then passed with a pinned read-only checkout and an
explicit preflight dependency.

## T013 · Both transitions and nonrenewable limits

Verified fe7349a0, all 19 existing packaged files, the updated exchange
881aa2bb and unaffected packages, configuration and preflights. Repeated
the isolated group and private schedule and workflow checks. All 34
shorter service cases, one full 240-second authority run and the orphan
probe passed. Independently observed 64 decisions and no additional
mutation after restart or restore. The watchdog stopped an abandoned
run with original and restored copies, witness and data present and
the launcher verified removal. The lifetime case ran in its own cluster
and verified expiry after both restart and restore. Formatting and
Clippy passed for all targets with warnings denied.

On the seven-runtime installation all five ordered cases passed with
removal. Observed the source and hub on both sides of commit, worker
loss, both practice stops, original receipt and one current read, stale
restore, rejected mismatch and separate approval. Fenced hub to direct
then direct to hub. Killed the coordinator before each activation and
observed both paused. Verified a matching checkpoint, rejection of the
old sender and one new accepted delivery per transition. Final practice
counts showed five effects and no billing or claim batch changes. After
the last backup, ended the link at both sites. Restore remained paused.
The additional private profile preflight first refused uncommitted code.
Repeated after committing the changed code. Normal and abandoned
profiles then passed without changing the guard.
