# Upgrade evidence · 16 December 2026

## T001–T002 · Source and selection

Checked [ratification and scope](../../openspec/changes/rehearse-exchange-upgrades/decision.md),
[012 admission](../../openspec/changes/package-exchange-runtime/decision.md)
and [the main verification and limits](https://github.com/opensoft/openHealthHub/pull/13)
before 013. The three local mains, tracking refs, GitHub mains, parents and
reviewed trees matched. Verified both gitlinks, workflow references, digests,
11 protected shape files, manifest, naming and 10 assembly core files.
The handoff, proposal, design, ten scenarios and common gates matched the
ratified ancestor. The 012 post-merge run passed all 835 local checks.

| Component | Verified base | Sorted tree SHA-256 |
|---|---|---|
| Spec | `cb7e6b293b543b9edf03fc8fe6ee04a3b07ff1c5` | `4d048323858d8cc787dc5a74a12db1fded2400aab30c3d2f1696a81e9e1f10a3` |
| Code | `5b9fb656888b59bb243c5be77d7ddba656f1b75e` | `f215c93c36f337238724cff9a2c6f2a3fa44edaf46edb2e450347c1ee0288a15` |
| Assembly | `9a72dbc78bc62a92a575cfb7bff3cbb218784cac` | `93742680f12a94da32257d835bc097d66f210dc821451e5dad6bb87955d4dec8` |

Used the approved PowerShell launcher and Linux project mount. Verified 002
restoration after 012, then protected its three tips, 13 file contents and
modes, ignored selection, staged state, index bytes, pending changes and
stashes under Q2 A. Selected matching branches with SPECIFY_FEATURE
`013-exchange-upgrades` and SPECIFY_FEATURE_DIRECTORY
`spec/specs/013-exchange-upgrades`. No hooks or second specs tree.
Used the assembly creator, paths-only clarification, setup-plan and setup-tasks
with the project templates. Completed both constitution checks and
[read-only analysis](analysis.md) before implementation.

## T003 · Entry before the first suite

### Scope and inputs

- OpenSpec 1.12.0 from the verified 80-package lock, scripts disabled. Checked the CLI inventory digest 899c274a and ran the selected change and all changes with `--strict --no-interactive` offline. Passed 11 of 11. All five proposals, designs, capability files and 64 scenarios remain intact.
- Verified [the actual private package](https://github.com/opensoft/openHealthHub/pull/13) by regular file ownership and modes, independent bootstrap, signer fingerprint `d10e437f0360f1ef94f6eed0da2d05ef77616977af1635b32145a4ae5d45b115`, detached proof, archive SHA-256 `2f0f6ec5669c0fd7fceace1d08de7a689c75f551ef32d69906d61f99eb9394de`, manifest `7a8427cc5ab1cae63e5f101c7887bb0a24905788018f615443efb5af9f6fa3c8` and 27 payload files including executable ed188e2b. The embedded source e484df1a and merged code trees match.
- Compared upstream lock e53c186c, both upstream assemblies, four heads and gitlinks, both canonical schemas, all packaged copies and mapping b29b3169. Inspected 21 installed driver files 2066a9e0 and 23 recovery inputs 97c68373.
- Verified 21 and 23 archive blobs for Frappe and installed peers, eight wheel hashes and versions, browser, driver, MariaDB, Redis and platform inventories. The 8.6.0 archive, all 187 packages, lock, installed inventory and 40 platform checks matched. OpenEMR remains ineligible.
- Rebuilding unchanged Docker stages produced different IDs. Stopped to compare complete root filesystems, configurations, architectures, operating system, binaries, 19 packaged sources and package lists. All matched. Rechecked exchange 881aa2bb, recovery 464cd80f and kept the admitted images e609219d and df27c121 for pinned runs.
- Verified 15 compiler inputs b6741ccc against merged code and locked dependencies 4f4fca2d. Reviewed the approved [compatibility matrix](contracts/upgrade.md), additive migration outside the restorable singleton and independent high-water checks. Inspect later candidate bytes and their actual migration separately before any populated upgrade.

### Population inputs and count oracle

Inspected both installed assignments, their 17 generated encounters, the
source and practice observers, read tracking, retry bounds, grant removal,
sealed copy and restore paths. For **each of two** original bindings require
four jobs in order, one settled, one uncertain after dispatch, one queued,
one held. Attempts 1, 1, 0, 0. One consumed read, one revoked grant, one
source acceptance, three outstanding notifications, one receiver receipt
and zero senders. Separate return baseline one settled, with one additional
receipt in the late case. This is the predeclared oracle. Check actual native
counts independently before and after the installed transitions.

### Independent isolation and clearance

The builder and runtime matched image, configuration and layer inventories
from 012. All 129 locked crates matched, aggregate 53fc6abd. Verified
Python 3.12.16, PostgreSQL 15.20, OpenSSL 3.0.22 and seccomp df79d556.
Checked delivery, assessment, private, Rust, participant, Frappe, standalone
and paired browser, six peers, independent recovery, build, signing,
installation and upgrade topologies. Normal shutdown and abandoned
watchdogs removed every scoped runtime. Verified private loopback, blocked
external IPv4 and IPv6, isolated processes, no binds or ports, volatile
storage, no persistent logging, read-only roots, no added capabilities,
resource limits, generated identities, new trust, retention at teardown,
24 hours and day 30. Browser sandbox and evidence controls retained.

Two builders, signer and two targets had 20 distinct namespaces. Verified
28 per recovery or packaged target with six peers, then 32 with two targets
and six peers. Checked independent keys, socket paths, restricted directories,
database restart, exclusion of a second lock holder, witness and transition
storage. Both ordinary and abandoned inventories were empty afterward.
Rechecked required prerequisites, manifest, pins, core, unchanged code and
empty runtime inventory. Entry cleared before the first suite.

## T004 · 835 checks before new behavior

Repeated [012 qualification](../012-exchange-package/evidence.md) on the
clean code base. Ran the private 005 procedure, code CI, delivery, exchange
and participant commands, 132 assessment checks including installed cases,
Frappe HTTP and browser suites, trace and assembly checks. Ran installed
exchange and independent observation of four fresh nine-runtime groups.
Recovery passed 55 service checks plus orphan and full lifetime, and all
eight installed cases in fresh groups of 5, 2 and 1. Total through timing
and trace checks 728. Ran the distribution workflow assertion and all 100
discovery tests. Compared two new independent builds of e484df1a and
qualified the installation, compiler, app and lifecycle cases. Same archive
2f0f6ec5 and 27-entry manifest 7a8427cc. All 835 distinct checks passed
without skips. Repeat probes do not inflate the count. Verified removal.

## T005 · Trace gate

Red · `python3 -IB spec/ci/test_trace.py` ran 28 cases, three expected
failures. A lost mapping, an unknown story and a substituted success
criterion in 013 were accepted without the required exit.

Green · The same 28 passed. `python3 -IB spec/ci/trace.py` covered 15 identifiers, 17 tasks and four stories for 013.

## T006 and T007 · Compatibility

Red · `python3 -IB -m unittest discover -s code/upgrades` first returned 12 failures for the missing
release pair, invalid archive and unsupported plan assertions. No
upgrade implementation was present.

Red · Independent trust · Five additional checks require the prior release reader, pinned source, role separation, schema and actual endorsement validation. Run `python3 -IB -m unittest discover -s code/upgrades` returned `failures=17`.

The negative cases retain the original artifact, plan and evidence for comparison.

Green · All 17 passed unchanged. Verified the retained archive, detached
signature, trusted public key and exact bootstrap through the new prior
reader. The candidate builder requires identical controlled builds before
signing and rejects an unchanged binary. Signed candidate and populated
readback are separate checks after migration and coordinator implementation.

## T008 and T009 · Installed migration

Red · Launched `code/upgrades/migration_check.py` with the 011 isolated
launcher, probe and admitted recovery binary. Excluded an initial unittest
argument selection error and fixed only the harness before proceeding.
The actual five cases (input digest 9ae57743) then ran against private
PostgreSQL. Four failed at the new upgrade request. The high-water
negative control already refused. Verified removal.

Red · Switch and verification · Concurrent owners, mixed endpoint, ownership and work continuity checks need the coordinator. Run `python3 -IB -m unittest discover -s code/upgrades` returned `failures=6`.

Preconditions identified before mutation. Reject absent upgrade support and hold stale or ambiguous work.

Green · Rebuilt the Rust image with locked dependencies. Checked unchanged
base layers, package inventory, exchange executable, isolated images and
both normal and abandoned private recovery topologies before the probe.
The same 9ae57743 input passed all five checks against b599af92, including
preserved transaction ID after repetition and restart, duplicate row refusal,
checkpoint loss, terminal revocation and coordinated restore. The six switch
and exclusion checks also passed. The complete operator path still needs
separate executable checks.

Red · Operator integration · Actual ledger probe, installed evidence, additive storage check and authenticated ownership transfer are absent. Run `python3 -IB -m unittest discover -s code/upgrades` returned `errors=6`.

Green · 29 upgrade checks passed, including exact private probe frames, rejected physical paths, mismatched components and authenticated transfer of installed ownership. Installed PostgreSQL and peer readback remain part of T014.

Red · T010 · Interruption · Reopen after each intent, applied effect and verified outcome. Detect changed evidence, missing entries, competing plan and premature handback. Run `python3 -IB -m unittest discover -s code/upgrades` returned `failures=7`.

Use an authenticated append-only sequence with an independent before and after measurement. Each action has three durable boundaries.

Green · Corrected a harness attribute collision that hid the planning
helper without changing assertions. All 36 passed, including 21 reopen
points, duplicate completion, competing keys, partial deletion and changed
state. A disagreement keeps the installation fenced. Real interruption
and startup remain separate installed checks.

Red · Operator boundaries · The new transition must reject wrong generations, unsupported actions, absent proof and traffic before verification. Run `python3 -IB -m unittest discover -s code/upgrades` returned `failures=8`.

Red · Independent checkpoint · The checkpoint step used its previous drain measurement without checking the ledger again. Substituting a new work count should stop migration. Run `python3 -IB -m unittest discover -s code/upgrades` returned `failures=1`.

Green · All 45 passed. The independent checkpoint now reopens the ledger
and compares the complete fresh inventory with the bound work and prior
drain before permitting a migration.

Red · T012 · Return · Require the original compatibility range, independently attested current observations, late receiver accounting and approved generation changes. Run `python3 -IB -m unittest discover -s code/upgrades` returned `failures=9`.

Red · T012 counter alignment · Aligned the return fixture with the independent one-job and two-job baselines and reran before implementation. Run `python3 -IB -m unittest discover -s code/upgrades` returned `failures=9`.

Record refusal before any restore or executable change. No automatic retries.

Green · 54 checks passed, including refusal of stale reports, missing
votes, late effects on a direct return and unresolved work.

Red · `python3 -IB -m unittest discover -s code/upgrades -p test_handback.py`
reported one failure and four missing operations. The forward path could
start in the presence of a pending return. Require a separately verified
outcome, owner and component generation before earlier service startup.

Green · 59 checks passed. A pending return excludes forward startup.
Returning to the prior binary requires independently verified completion,
a distinct ownership key and fresh component generation. T014 exercises
the actual two release artifacts and installed senders.

Red · T014 · Trusted entry · Check exact stream framing, reject wrong inputs before loading executable content, require operator instructions and both verified releases. Run `python3 -IB -m unittest discover -s code/upgrades` returned `failures=6`.

Green · 65 public-input checks passed with bounded frames, verified member selection and the operator procedure. Candidate bytes are generated only from a committed review input.

Red · Installed rehearsal · Excluded a test filename collision with 012. The new public assertions require two separate paired installations, the complete work inventory, exact peer reconciliation and version comparisons. Run `python3 -IB -m unittest discover -s code/upgrades` returned `failures=6`.

Red · Hosted job · The existing workflow omits the new upgrade checks. Run `python3 -IB code/ci/test_upgrades.py` returned `failures=1`.

Green · All 71 upgrade checks and the hosted workflow assertion passed.
Two independent offline builds at 47e5744 produced the same candidate
binary `0905b9810067a07bbad252cda99fd2563f787ab58feab1aecae228d7dd8011cf`
with 129 packages. For development runs alone, reuse compiled inputs after
checking the cache digest, compiler input archive, driver and independent
inventory. Rebuild twice for qualification.

Red · Installed follow-up · The revoked pair completed and a diagnostic run exercised compatible and coordinated returns. A separate isolated, queued-work restart failed after clean shutdown. Protect authenticated activation, scope each vote to the complete plan and return, expose only bounded failure categories, measure candidate health and check each mixed component. Run `python3 -IB -m unittest discover -s code/upgrades` returned `failures=6, errors=1`.

Green · 77 public checks + workflow passed. The queued-work smoke test reopened a second time and both installed returns passed with the normal transport. Nine local review roles then inspected code a6aaad0, the Spec Kit and OpenSpec changes and assembly selection.

Red · Local panel · Exercise authorized signer and immutable plan, preflight against actual evidence, first legacy fence, idempotent requests, late-effect reconciliation, accurate retained schema reports, paused startup, current frame and restore approvals, duplicate checks, publisher version and child timeouts. Run `python3 -IB -m unittest discover -s code/upgrades` returned `FAILED`.

Red · Hosted migration guard · The public PostgreSQL gate and its own job guard were absent from hosted validation. Run `python3 -IB code/ci/test_upgrades.py` returned `failures=1`.

Red · PostgreSQL commit · The SQL transaction could cross the original work deadline without a check before commit. Run `python3 -IB -m unittest discover -s code/upgrades -p test_migration.py` returned `failures=1`.

Red · 21 public regression failures at a6aaad0. Disposable PostgreSQL returned three failures in eight cases. A committed job placed on hold lost that flag in totals, an altered nullable journal column was accepted, and the executable lacked read-only stopped-witness inspection.

Red · Installed inventory · A valid 012 manifest includes named contract versions as well as individual content pins. The isolated queued-work preflight refused that valid profile. Check each independently and reject unsupported versions. Run `python3 -IB -m unittest discover -s code/upgrades` returned `failures=1`.

Green · Eight PostgreSQL checks and the workflow guard passed locally,
including the hosted migration command and removal check. 101 public
checks passed. Two fresh optimized binaries matched at f0188893.
A different valid signer of the same artifact was refused and the
isolated queued-work probe reopened the service twice. Both installed
pairs had passed at a6aaad0. Recheck them on the revised operator.

Red · Local static review. `python3 -IB -m unittest discover -s code/upgrades -p test_quality_review.py`
reported 28 failures covering ambiguous exception scopes, packet
construction, repeated names, byte patterns and assertion precision.

Green · All 107 public upgrade checks pass. Enforce a single call
per exception assertion, directly compare required sets and use one
definition for each repeated return marker. The hosted database launch
requires exactly eight successful cases without skips.

## Local review and resolution

A nine-role pre-PR panel reviewed a6aaad0 across the three repositories.
The operator uses the earlier package in its original form. Its publisher
now refuses to mark a new HEAD as 0.12.0. Bind the new signature and digest
before loading candidate code, verify the authenticated witness with
the stopped cluster identifier and recheck the actual paused service,
migration relation and executable. Return can use only a verified schema
with an additive journal. A deployment already in another recovery
generation requires a separate supported upgrade path. This pair
refuses it during planning. A late receipt on the supported pair requires
coordinated restoration. Require fresh authority during the actual write
and before switching. A client that cannot authenticate the new component
generation cannot send commands through either executable.

The reviewer regressions cover an earlier owner attempting to reopen at
first intent, a competing plan, replay of a lost reply, an independently
provable completed operation, contradictory records, elapsed approval
time, missing votes, unsupported schema, stale service frames and both
senders for every returned job. Verify command timeouts and child cleanup,
bound diagnostic categories and report the retained journal even when
the earlier executable runs. Approval of a rehearsal identity conveys
no permission to install outside the disposable environment.

Red · Independent timing · The sequential rehearsal reached the late tenant’s health assertion only after waiting on the entire earlier transition, with little or no original lifetime left. It failed there and all eight resources were removed. Require separate installations to run their stopped-target checks independently. Keep all live-peer decisions serial and preserve both deadlines. Run `python3 -IB -m unittest discover -s code/upgrades -p test_installed_upgrade.py` returned `failures=1`.

Green · All 108 public upgrade checks and the workflow guard passed. The new scheduling regression requires two separate target identities and waits for both stopped-state verifications before any live peer action. The pinned Rust checks stage passed formatting, locked Clippy with warnings denied and test compilation.

## Installed verification · 16–17 December

Code 8b18a57 verified two groups with two installations and six peers
per group, including the unrelated control. The first prior run of
the revoked pair expired before handback after the observation gap.
Excluded it, confirmed cleanup and reran both revoked installations.
Each reopened 21 boundaries. They had 82 and 101 whole seconds left
after transition, respectively. Their four deliveries retained the
settled, queued, uncertain and held states and one consumed read.
Revocation persisted across two real process starts, including refusal
of competing ownership, legacy startup and resume.

The other pair preserved one compatible commitment and reconciled a
second late commitment after coordinated restoration. The last pre-vote
observation had 46 whole seconds left. Valid and stale frames exercised
the same operator transport. Both peers agreed and both sender roles
were denied a second attempt on every settled item. No clinical ledger,
billing or control changes were attributed to the upgrade. Checked
both receipt histories, clean shutdown and removal. Retain the 240-second
lifetime, 64 decisions and original attempt limits.

The ten ratified cases use the signed 012 package, pinned inventories,
real migration, standalone PostgreSQL repeat and contradiction checks,
two installed groups, interruption records and independent observations.
An incompatible recovery or configuration manifest remains paused.
Only the supported late-receipt case authorizes coordinated restoration
in this profile. Repeat the entire cumulative qualification on review
and merged inputs before advancement.

## Cumulative validation · 17 December

For code `8b18a57a9d0935245e4ba1e6f67e2f45e84dd543`, specification
`aeaad64b9693e61e6ca7ccdce55956b22408dc0d` and assembly
`842e77877d0e4ee61a1d14eb563b7c6fced02749`,
all 958 distinct checks passed locally without skips. Count the 835
inherited checks once, three new trace cases, 108 public upgrade
tests, one workflow guard, eight isolated PostgreSQL checks, one
reproducibility case and two paired installed groups. The PostgreSQL
repeat retained one physical journal row with the same insertion
transaction across restart. Both the additive migration and recovery
preserved independent workload evidence. The original 012 rebuild
matched its 4,413,440-byte archive. Verified 11 administration files,
129 crate identities, all four installed exchanges, all three installed
recovery groups and all three predecessor package lifecycles.

Two independent builds produced the same 4362240-byte private delta.

| Measurement | SHA-256 |
|---|---|
| Archive | `593dcde8a490bab7294c5b6a84a031429c92433422ade7fc20decd34e014636b` |
| Manifest | `abc6810041aafb70c7ce2f438254864ca38ca1738fe312345114764a93783cf6` |
| Recovery binary | `f0188893abc499a63005780cc934688b49f30062f3b3010cfe367351327c9e5c` |
| Disposable public signing key | `90641efeadee67791bad1893aa599ff5ad60f8a66324ac6790e5c132d3de30ba` |

Verified a second valid signature of those bytes is insufficient without
independent approval. Each pair used six upstream installations, two
separate targets and current trust. Every transition reopened 21
boundaries. Verified compatible and coordinated returns, both revoked
tenants, independent removal and no remaining test containers. The
OpenEMR 8.6.0 assessment remains ineligible with zero clinical targets.

Rechecked all five ratified inputs and 64 scenarios, the Spec Kit core
(10/10), 28 trace tests, all 15 feature outcomes, four stories and 17
tasks, both pins and sorted digests, 11 shape files, manifest and repository
naming. Strict OpenSpec passed the selected change and all 11 changes.
Local review corrections passed on these inputs. Hosted review status,
private component access and application of Q4 and Q5 remain separate.

Red · PR startup follow-up · The operator lacked a verified post-failure record that permits a safe reversal after the real service has touched PostgreSQL. Require an independent unchanged inventory and authenticated stopped observation before allowing a return. Run `python3 -IB -m unittest discover -s code/upgrades -p test_followup.py -k failure` returned `failures=2`.

Red · Initial hosted analysis · [Three annotations on code 8b18a57](https://github.com/opensoft/openHealthHub-code/runs/154419744613) flagged two fixture methods and a caller-supplied prior release path. Verify the source location before even attempting to read a member. Run `python3 -IB -m unittest discover -s code/upgrades -p test_hosted_review.py` returned `failures=3`.

## T016 private PR review and test-first corrections

Initial PR heads [spec #14](https://github.com/opensoft/openHealthHub-spec/pull/14) `7e3989fe9cec376dd0901576755781c24eace842`,
[code #12](https://github.com/opensoft/openHealthHub-code/pull/12) `8b18a57a9d0935245e4ba1e6f67e2f45e84dd543`
and [assembly #14](https://github.com/opensoft/openHealthHub/pull/14) `01068fc327f8821b0b99da3b4af22321aedc90ed`.
[Specification](https://github.com/opensoft/openHealthHub-spec/actions/runs/50084540358),
[seven implementation jobs](https://github.com/opensoft/openHealthHub-code/actions/runs/50084626428) and
[private component verification](https://github.com/opensoft/openHealthHub/actions/runs/50084707389) passed.
These results cannot admit the revisions. Local PR review found additional issues.
The [cancelled code analysis](https://github.com/opensoft/openHealthHub-code/runs/154419744613)
reported three annotations. None received an exception.

- Red before controller fixes. The Python upgrade suite produced eight failures
  and six errors across 119 tests. The cases cover interrupted ownership,
  post-effect observations, progress resumption, wrong-generation lease leakage,
  deadline and retired-service handling, plan constraints, independent identities
  and return proof. Further tests failed on absent startup evidence and missing
  independent verification. A first launch failure called the failure recorder
  zero times even with independently proven unchanged work.
- Red before changing Rust. A separate PostgreSQL case could not recover the
  committed message and read identities. After adding commitments computed
  from the sorted identities all nine isolated database cases passed with
  removal verified. The database job now requires nine.
- Red before hosted fixes. Two tests in test_hosted_review failed three
  assertions for fixture helpers on test classes and filesystem access through
  an unapproved directory. Limit prior release reads to the reviewed local
  directory and isolate helpers from test methods.

Local PR follow-up on `b946b8b5b9eacdf263d016069416a1805511f821` passed 124 upgrade tests and the
workflow guard. The two optimized Rust builds agreed on
`e3d9f659c6e5b6313921c5152499270a10f7bd875cf204b473a1a63a210378da`
with 129 dependencies. A focused signed run reopened all 21 boundaries
on each of two targets with six independent peers. One exercised a
failed readiness check with a real paused process before any forwarding,
the other a late practice commitment. Both authenticated earlier binaries,
confirmed exact receipts, enforced one path and verified teardown.
The test also rebuilt the console from its last acknowledged stamp.
No expiry, retry or decision budget was extended. Uncertain effects,
missing observations and unsupported versions remain fenced.
Full cumulative and hosted evidence follows separately.

## Verified T016 revisions and T017 disposition

- Specification `63513f95332d37e4a4f52fee9f60692aeabc13d1` · [Required validation](https://github.com/opensoft/openHealthHub-spec/actions/runs/50102242107) passed. [SonarCloud](https://github.com/opensoft/openHealthHub-spec/runs/154476937105) passed with zero new issues. [Sourcery](https://github.com/opensoft/openHealthHub-spec/runs/154476615882) skipped this private revision under its public-only plan.
- Code `b946b8b5b9eacdf263d016069416a1805511f821` · [Required validation](https://github.com/opensoft/openHealthHub-code/actions/runs/50102293428) passed. [SonarCloud analysis](https://github.com/opensoft/openHealthHub-code/runs/154477276628) cancelled with zero annotations after the three initial annotations were addressed. Both check and suite retries returned HTTP 404. Diagnostics required authentication. The visible issue query returned zero. The private quality gate remains unverified. [Sourcery](https://github.com/opensoft/openHealthHub-code/runs/154476824255) skipped this private revision under its public-only plan.
- Assembly `74881f96a65c867d0f77dd8b7c53cca93af36aea` · [Required validation](https://github.com/opensoft/openHealthHub/actions/runs/50102337657) passed. [SonarCloud](https://github.com/opensoft/openHealthHub/runs/154477435075) passed with zero new issues. [Sourcery](https://github.com/opensoft/openHealthHub/runs/154476922012) skipped this private revision under its public-only plan.

The assembly read both exact private revisions through the read-only GitHub App and verified both gitlinks and independently recomputed tree digests. All three reviews had zero unresolved threads. Local review covered code, contracts, assembly and final corrections. The reviewer follow-ups verified exact message and read commitments, version holds and console reopening. The hosted offline assessment ran 126 checks with one installed class skipped. The local assessment ran all 132 without skips and found zero eligible clinical targets. All seven hosted code jobs passed including 124 upgrade tests and nine migration cases. Actions reported inherited Node 20 deprecation warnings.

The corrected local run passed all 975 distinct checks with zero skips. Counted once each were 838 inherited and trace checks, 124 public upgrade tests, one workflow check, nine isolated PostgreSQL cases, one reproducibility check and two installed groups. Strict validation passed this change and all 11 changes. The 64 ratified scenarios remained byte-identical. Spec Kit, 28 trace tests, coverage of 15 outcomes, 17 tasks and four stories, assembly digest and manifest checks all passed. All ten upgrade scenarios passed, including all 21 durable transitions on each of four installed targets across two independent groups. The revoked pair stayed fenced. Verified recovery and independent peer confirmation passed for both other targets. No installation remained.

The reviewed 4372480-byte signed candidate archive had SHA-256 `438314fe1a577f0cac69aeb6477fa6221936284a029f9b22e95f12b3d609bda5`, manifest `dda894fd3727445445fea43bf0dc60a75387393bd594d177e0c0cca6bd705600`, binary `e3d9f659c6e5b6313921c5152499270a10f7bd875cf204b473a1a63a210378da` and public signer fingerprint `d1245dc91eb54305147daa69f39f3ef644d313786f1dba8f0b26e8d9acddb6a7`. A different signer on the same bytes was rejected. The post-merge rebuild must reproduce the payload independently and record its own public signer. No key or usable patient, practice or peer data is recorded here.

See the [conditional decision](../../openspec/changes/rehearse-exchange-upgrades/decision.md) for the limited scope. Later revisions and main verification are recorded against the exact revisions in the three PRs. QA, public release, deployment, upstream peers, archive and clinical eligibility remain unchanged.
