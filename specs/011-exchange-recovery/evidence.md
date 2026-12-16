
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

## T014–T015 · Review regressions before correction

Reviewed 4d6cabc, ef1d6f4 and 629ea36 against the verified 010 mains.
The local panel covered architecture, contracts, integrity, reliability,
security, performance, maintenance, static quality and installed qualification.
These heads did not qualify for publication.

- RC1. A real deferred PostgreSQL trigger stopped commit after staging.
  Terminating that exact backend left the original committed row and job
  intact but reopen failed. Interrupting a second backup while its update
  waited also lost the previous image. A separate response-pipe barrier
  was missing. The first acknowledgement regression failed on the missing
  barrier. Filling the real response pipe then verified zero reply bytes
  while a separate connection saw the commit. Added paired controls for
  a committed pending record with the current row and a stale row.
- RC2. Reproduced a lost acquire response with no recovery path after
  30 seconds, completion before send, no one-use permission at the
  practice effect, two held jobs exhausting both worker slots, and an
  eligible correction after a conflicting replay of its predecessor.
  The original practice supervisor returned the supposedly lost answer
  alongside its crash marker. The boundary-only regression rejected it.
- RC3–RC4. A committed receipt was unrecoverable across either fence
  or restore. Resume reused a comparison after loss of a current vote.
  Both a withdrawn item and the publication it superseded could be read.
  Eight 128-target publications exceeded the old aggregate frame limit.
  Unit commands accepted unexpected arguments, including revoke and pause.
- The supervisor regressions rejected fixed sequence and action values,
  a 78-second wait under a 60-second limit, unsupported second native
  retries and a four-second hub backoff, missing final authorization,
  and absent stop-on-failure and skip handling. On a fresh installation
  with two pending encounters the retry stopped at the single-item
  assertion in rehearse.py. The workflow regression rejected omission
  of the supervisor checks. Both the failure and the later qualification
  use disposable peers only. No clinical source or QA instance is involved.

## Second review and disposition of the regressions

The isolated checks used `python3 -IB code/recovery/qualify.py`'s
runner with the named case files and the previously verified image.
Used `python3 -IB code/recovery/test_supervisor.py` and
`python3 -IB code/recovery/test_workflow.py` for the host checks and
the installed runner in [quickstart](quickstart.md) for the two
independent scenarios. The first review regressions are in code
`88545c1`. Against the previous executable, the missing operation,
unsafe acceptance, failed reopen and count mismatches above were
observed. The response barrier and both pending-state controls then
passed against the old executable as expected. The fixes in `e4c25b0`
passed the 50 process tests, expiry, orphan, nine supervisor cases,
the workflow and the four native timer cases. On two separate fresh
installations all five restart and two history cases passed.

Follow-up review found four gaps. Tests at `b7de7e4` against `e4c25b0`
reproduced an unsent resolution accepted on attempt one, permission to
activate after changed peer records, settlement without a successful
post-restore receipt check and truncation of eight full intents on the
installed pipe. The last three failed in the host supervisor suite.
The first failed in the isolated `test_shape.py` group. Changed the
shared receipt guard, rechecked the ledgers at approval, moved practice
confirmation after restore and bounded aggregate observations at 4 MiB.
All local panel roles cleared the revised code at
`18f1a0b68df3d016ed4cb983785f1138d9f714c2` on follow-up.

### Reverified artifacts before execution

| Artifact | SHA-256 |
|---|---|
| Recovery image | `f8dadf9d34a506d504a789ba679c009431d23af83d0a7388e0f0f0bcdfedc956` |
| Recovery executable | `b727ab564f241e842615765f93839f12b0b95824bfedc9940c58e147f5e6ef31` |
| Six Rust source files | `7df5387dd0330bd5085294bd1c888f82681ef08c253276a979b8aa134701cfb1` |
| 22 supervisor, controller and test sources | `5ef7251f158b4a784e2a8464f918f7b2189538561531db114f77be7cd48b79e6` |
| Exchange executable | `881aa2bb3a3cf1941db8291040ca5e74dfc8cc8d59790511fe1410eea796170d` |

Checked all 19 exchange files, original dependencies, package inventory,
base layers, configuration and installed peer sources. Verified isolated
PostgreSQL restart, 28 separate namespace identities, fresh trust,
normal and abandoned removal, timeout, no mounted storage or published
ports. Formatting and Clippy passed for all targets.

## T014 and T015 · Local qualification

The [quickstart](quickstart.md) groups passed on reviewed code
`18f1a0b68df3d016ed4cb983785f1138d9f714c2`. All 708 distinct local
checks passed without skips. Repeated runs, wrappers and preflight probes
are excluded from this count.

| Coverage | Count | Observed result |
|---|---:|---|
| Cumulative through 010 | 628 | Original groups and 18 installed cases, four separate installations |
| Additional trace regressions | 3 | All ten requirements and five success criteria mapped to tasks |
| Service process group | 51 | PostgreSQL, worker, recovery, handback, shape and review regressions |
| Full lifetime and orphan | 2 | Separate isolated clusters, real expiry and independent removal |
| Retry, supervisor and workflow | 17 | 4 native scheduler, 12 supervisor and 1 job contract |
| Installed recovery | 7 | 5 restart and handback plus 2 change and fencing cases |

- RC1. Stopped the chart on both sides of commit. Held the Rust write
  and separately blocked its reply pipe. Observed the original identities
  once, including after database restart. The staged write reopened only
  on a proven rollback or exact committed successor.
- RC2. Lost a worker, waited out the actual lease and observed the practice
  before any retry. Killed the receiver before and after commit. The latter
  process exported only a boundary marker. The replacement used the same
  practice's stored decision with the installed channel and read-only
  confirmation. No repeated receive, invented outcome or upstream write.
  Two concurrent intents exercised the three-attempt limit with both
  backoffs and the native scheduler's separate count.
- RC3. Lost a reply and restored behind an actual committed withdrawal.
  Verified the post-restore outcome before settlement, retained two
  consumed identities and rejected the earlier and withdrawn publications.
  Rejected a mismatch, an inappropriate approver and a stale comparison.
  Verified that ended grants stayed unavailable.
- RC4. Observed both direct and hub activation after independent comparison
  and approval. In the separate installation, fenced the sender while the
  practice waited at its commit boundary and observed no effect.
- RC5. The original 64-decision and 240-second boundaries closed access.
  All seven live recovery runtimes in the second installation matched the
  expected images, isolation, memory and namespace controls. Verified
  watchdog removal independently and checked for leftover runtimes.

The first recovery installation recorded five accepted effects. The other
recorded four, including a correction and a withdrawal on separate
encounters. Neither changed billing or claim batch counts. OpenEMR 8.6.0
remains ineligible with zero targets. The inherited 010 rehearsal was
already running during the final recovery-only fixes. Verified its exact
source inputs and all exchange image layers, OS, architecture and
configuration against the final build. The two image identifiers differed,
with identical root filesystems (inventory e45a6056). The revised recovery
binary and its two installed groups were run separately in full.

Passed strict validation of this change and all 11 changes. Confirmed
the ratified proposals, designs and 64 scenarios, locked dependencies,
Spec Kit core 10/10, manifest, neutral naming, both tree digests and
11 protected shape files. Local review findings above were resolved.
Hosted checks and revision-specific admission are separate.

## T015 follow-up · PR review and failing regressions

The local nine-role PR review examined the three published heads and
review threads. No hosted Codex review was requested. The first
[code check](https://github.com/opensoft/openHealthHub-code/runs/153651125095)
cancelled with 14 annotations on `18f1a0b68df3d016ed4cb983785f1138d9f714c2`.
Q5 did not cover that result. The following checks use the [quickstart](quickstart.md)
commands with the named suites or installed cases selected independently.

| Red revision | Failure before correction | Correction and retest |
|---|---|---|
| `4903e5f` | Six tests in `test_quality.py` reproduced five shared temporary path warnings, two assertion diagnostics, four dictionary constructors, the duplicate entrypoint, overly broad exception handling and branch cost 16. The workflow test missed the new command. | `4530898` narrows error handling, separates control dispatch, uses explicit fields and assertions and shares the entrypoint. All six and the job contract passed. |
| `4903e5f` | `test_shape` observed cluster state outside the private source directory. It also showed noncanonical nested identities and unknown event fields accepted, and a queued correction unavailable after a confirmed predecessor. | `4530898` verifies ownership, path and 0700 access before cluster creation. PostgreSQL reported private data and socket paths. Admission and comparison require a canonical round trip. A contiguous correction waits across restart until the prior receipt is settled. |
| `4903e5f` | `test_supervisor` failed on a real pipe with eight 128-target records and on a held checkpoint. Installed `test_streams` stopped at line 16 when the unrelated second item tried to advance during worker loss. | `4530898` bounded the full response at 4 MiB, checked explicit holds against both peers and kept separate native and service retry accounting. A lost worker now leaves the chart a local negative reply without forwarding the item. |
| `f9e0d56` | The new `test_due_held_head` stopped on unrelated delivery at line 94. The supervisor regression required refusal before assignment if a held head could not be accounted for. | `cc62062` verifies the due head before assignment. A held chart packet receives only local refusal. The practice never receives it. |
| `e2bf20a` | The same installed test stopped at line 114 when the older held retry was six seconds from due, inside the chart's ten-second lookahead. | `9454421` waits within a bounded interval and rechecks native eligibility. Two other commitments each reached the practice once, the first remained held through handback and the installation was removed. |

The final timing case passed on six fresh peers and one recovery process.
The QA reviewer rechecked this change and cleared the timing finding.
No native schema, upstream peer, lease, backoff, authority lifetime or
review requirement changed. The practice's independent receipt and
acceptance counts and the chart's remaining outbox were checked.

### Changed input verification

| Input | SHA-256 |
|---|---|
| Recovery image | `1e81d2fa4cb05540912125dce232e212212d87e312301b8269ce5ae3422c53b1` |
| Recovery executable | `50fb72b3eb5c5a2d4fdd8a05ffeca270db2e35dda69435644a26a8cf03eeb053` |
| Six Rust sources | `858adb48ae51fa3b7920bd8db50501193fcbb0f76c76a8798e8ac7aaa3b777c1` |
| Final 23 Python sources | `4ed2d07341d1182252850ae503f5c293fce2d94d4bf389dd1b6d398a73093434` |
| Installed peer driver sources | `c809b9c2576b8b53a7e5a77f3fcea55b7f3e3bd891a67fb5811a842feba8a134` |

An independent probe attempted to create its private directory in the
wrong order and stopped. Corrected the fixture and repeated the complete
normal and abandoned preflights before qualification. Verified the private
cluster and restart, 28 namespace identities, watchdog and removal.
Verified all seven installed runtime profiles, all 19 exchange files,
unchanged exchange executable, dependency inventories and exchange
preflight. Formatting and Clippy passed on the completed sources.

## T016 · Initial publication

| Private review | Initial revision | Required GitHub Actions |
|---|---|---|
| [Specification 12](https://github.com/opensoft/openHealthHub-spec/pull/12) | `772c9850f3e8c16921172c2cfe9f85d76d3ca51f` | [Passed](https://github.com/opensoft/openHealthHub-spec/actions/runs/49862290741) |
| [Code 10](https://github.com/opensoft/openHealthHub-code/pull/10) | `18f1a0b68df3d016ed4cb983785f1138d9f714c2` | [Five jobs passed](https://github.com/opensoft/openHealthHub-code/actions/runs/49862446943) |
| [Assembly 12](https://github.com/opensoft/openHealthHub/pull/12) | `9eaaa24d64e355ce57d3be1d3d53b567f7963246` | [Passed](https://github.com/opensoft/openHealthHub/actions/runs/49862656983) |

The read-only App fetched both exact private commits. The gitlinks,
pin records, tree digests a51ef351f69d and 45bbe9a99c02, and 11
protected files matched. Sourcery skipped each initial revision under
its public-only plan. SonarCloud passed specification and assembly.
The cancellation and findings on the code head prompted the corrections
above. These initial runs are superseded for admission.

### Local requalification after review

Reviewed code `94544210338e7cbf663be14df443613502b36b72` passed
721 distinct checks with no local skips. The total includes the
628 inherited checks, 3 new trace cases, 54 service cases, 1 real
expiry, 1 orphan cleanup, 15 supervisor, 4 schedule, 1 job contract,
6 quality and 8 installed recovery cases. Observed all nine runtimes
in each of the four 010 installations. Checked independent removal.
The 011 groups ran separately on identical verified inputs with fresh
sites each time. The five restart cases, two backlog and fencing cases
and one held retry case passed. The backlog test delivered an unrelated
item before settling the first, observed both original backoffs, then
verified handback past an explicitly held item on a different encounter.

One 007 HTTP run disconnected while recording a synthetic receipt
during the outage scenario under concurrent load. Excluded that run.
Repeated the entire unchanged group with less concurrency and the same
deadlines. All 16 passed. The browser group passed all 11 installed
cases. OpenEMR 8.6.0 stayed ineligible with no targets. No external site
or QA change was involved.

### Follow-up on the corrected PRs

| Revision | Hosted observation |
|---|---|
| Spec `e1034cfc2e173011f494c1bc1f0b80d61b64e5c2` | [Passed](https://github.com/opensoft/openHealthHub-spec/actions/runs/49868644400), SonarCloud passed, Sourcery skipped under its public-only plan |
| Code `94544210338e7cbf663be14df443613502b36b72` | [SonarCloud cancelled with one new finding](https://github.com/opensoft/openHealthHub-code/runs/153673105896), Sourcery skipped under its public-only plan |
| Assembly `9f8677461340d7881c77d31a59641dc790a2f041` | [Passed](https://github.com/opensoft/openHealthHub/actions/runs/49868703099), SonarCloud passed, Sourcery skipped under its public-only plan |

The read-only App verified those private components and recomputed
86a7ba0889b1 and 9bf975393e7c. The code finding was in the new chart
dispatcher path. In `2c1a6a9` the existing `test_command_branch_budget`
in `python3 -IB code/recovery/test_quality.py` was extended to all
recovery modules. It failed on `guarded.handle` at 16 against a limit
of 15. In `97eac77cc5a444122563cc2847138a3cba9c97db` the dispatcher
scored 13 and the separate correction and withdrawal handler scored
2. Local review confirmed preservation of both native operations, result
validation and the stop boundary. No new test was counted for the
expanded assertion.

The 23 recovery Python files now hash to
`2bf35d85a3e15121b5244b66d6d5f8dd3f5b2bab1c79dafc1982a7d98e2df536`.
Rechecked normal and abandoned isolation before running all three fresh
installations, supervisor and quality cases, schedule and workflow,
service processes, full lifetime and watchdog. These passed with no
change to the other inputs or cases. The inherited checks and hosted
checks are accounted for separately below.

## T016 · Reviewed heads after corrections

| Repository | Reviewed revision | GitHub Actions |
|---|---|---|
| [Specification 12](https://github.com/opensoft/openHealthHub-spec/pull/12) | `d661111d0f77f00297f16d27d3319e9bfc18a959` | [Passed](https://github.com/opensoft/openHealthHub-spec/actions/runs/49870640793) |
| [Code 10](https://github.com/opensoft/openHealthHub-code/pull/10) | `97eac77cc5a444122563cc2847138a3cba9c97db` | [Five jobs passed](https://github.com/opensoft/openHealthHub-code/actions/runs/49870989651) |
| [Assembly 12](https://github.com/opensoft/openHealthHub/pull/12) | `dc0d905a8917671ffd7fc0e55e6c2d1d01218a59` | [Passed](https://github.com/opensoft/openHealthHub/actions/runs/49870706589) |

The five jobs also passed on the [superseded code revision](https://github.com/opensoft/openHealthHub-code/actions/runs/49868676511).
The final local tally was 721 with no skips. Repeated all inherited
groups with unchanged inputs, including all 16 installed HTTP scenarios,
11 browser cases and the 18 installed 010 cases, and all recovery
groups. Rechecked all eight recovery cases directly against the revised
Python files and the same verified Rust binary. All scoped runtimes
were removed. The local review panel and follow-ups left no unresolved
findings. Verified PR membership, bases, checks and zero open threads.

The assembly action used the approved App with contents read to fetch
both exact private revisions. Commit pins, gitlinks, manifest, sorted
tree digests and all 11 protected files matched. Independently calculated
specification and code digests respectively were
`96d7248a6da1add2b567bef2690556b9e474f7d7da0c50a91899b31687ada027` and
`6986b455c43e24893500df71d0876f380413f194f8c6322c1632b2e1475a77d9`.

Hosted specification validation confirmed 22 trace tests, 15 mapped
requirements and criteria, 17 tasks, four stories and 11 strict changes.
Hosted code validation covered locked Rust checks, delivery, exchange,
administration, participant and recovery. The service group and real
lifetime case passed together with 55 cases and removal. The offline
assessment reported 126 tests with one installed-class skip. Local
assessment covered 132 tests including the installed class. Private
peer and browser evidence remains local. Actions reported inherited
Node.js 20 deprecation warnings.

[Q5](../../openspec/changes/verify-installed-peer-exchange/standing-directions.md)
applies separately to these exact revisions. The public-only Sourcery
plan skipped specification, code and assembly in checks 153679567276,
153679708392 and 153679803783 respectively. SonarCloud passed specification
and assembly in checks 153679881914 and 153680881974. The
[code analysis](https://github.com/opensoft/openHealthHub-code/runs/153680133420)
cancelled after the earlier 14 findings and one follow-up were corrected.
Its check, annotations endpoint, single-check suite 134802239911 and
discussion reported zero findings. Both retry requests returned HTTP
404. The provider reported analysis failure without a cause and required
authentication for diagnostics. The code quality gate remains unverified.
No finding was suppressed and no required result was waived.

## T017 · Admission

The [011 decision](../../openspec/changes/recover-exchange-service/decision.md)
records the conditional admission for the reviewed heads above. Verify
the evidence-only update and coordinated pins again on GitHub. Verify
each merged component's tree against its reviewed head and check the
private fetches of the merged commits before merging the assembly.
