# 007 qualification record · 2026-12-15

## Entry order

1. The PowerShell placement check returned the approved Linux project root.
   Verified the [three exact main commits and checkout authority](../../openspec/changes/verify-frappe-sessions/decision.md).
   Confirmed the preserved 002 contents, indexes and stash inventory.
   All three 007 branches started clean at the verified revisions.
   `python3 -B scripts/validate-pins.py` matched both gitlinks, commit fields,
   recursive digests and all 11 protected files. Advanced only the spec
   branch to the locally ratified proposal before recording the decision.
2. Selected `007-frappe-integration` and `spec/specs/007-frappe-integration`
   explicitly. Ran specify, clarify, plan, tasks and read-only analysis
   against constitution 1.0.0. See [analysis](analysis.md) for the result.
3. OpenSpec 1.12.0 strict validation passed for this revision and all four
   changes. The lock, mapping, six bare heads without alternates, four
   peer gitlinks and four packaged schema copies matched. Rehashed the
   [006 inputs](../../openspec/changes/assess-openemr-read-only/input-review.md)
   including the release, Composer lock, installed inventory and all 187
   production package versions and references. The exact 006 runtime
   image, package inventory, PHP, database and Composer versions matched
   [the preceding qualification](../006-openemr-read-assessment/evidence.md).
4. Verified Frappe 15.128.0 on Python 3.11.18 in the [pinned base](research.md).
   The isolated dependency image `sha256:70f4af2fbc88f86ea40b1e984c5685a709fe62e06b793f1f688846ae226ef711`
   adds MariaDB server and client core 10.11.19 and Redis 7.0.15.
   SHA-256 of `dpkg-query -W` was
   `dfe1777f4e0fc18786ebd8532faac89c309772ce5bba473c1783d092959d3940`.
   Sorted pip freeze-format inventory SHA-256 was
   `0f41fb6f09875da5f8ce7faa565b6d08f3aa589b1aedc2ed5bffb45b62138238`.
   Site and log mounts were empty. No shared site or host volumes.
5. Before any test, both inherited preflights passed. Ran the same
   preflight and retention programs with the isolated exchange image
   `sha256:3fb0110af401e31ec82541da14aee9f1c1d366d9774c8cffc6c32fc3c21d9612`
   and the paired Frappe image. The first observer lost a buffered
   acknowledgement. Stopped, read that line explicitly, then repeated both
   paths. Verified loopback only, no IPv4/IPv6 egress, nonroot, read-only
   roots, tmpfs, no published ports, fresh trust, rollback, 24-hour and
   day-30 boundaries. Independent timeouts returned 137 for both abandoned
   runtimes and 0 on normal exit. The observer verified both removals each
   time. No test ran before these results.

## Inherited baseline and first regression failures

Using the [quickstart](quickstart.md) on the verified code base before
implementation, the private profile passed 1 + 45 + 8 cases. Rust passed
4 + 31 + 4. Delivery passed 44. Exchange, native and administration passed
19 + 11 + 34. Both one-case launcher checks passed. The selected 006 archive
passed all 132 assessment cases without skips. Total 333 plus both launchers.
The independent CLI reproduced 12 refusals, zero targets and 36 rejected
bindings with clinical eligibility false.

At spec a68e323, `python3 -IB spec/ci/test_trace.py` failed the two new
mutations because an invalid story and an unmapped task were accepted.
Code 9fb2479 and 881a6d9 added installed scenarios and launcher tests first.
`python3 -IB code/frappe_qualification/test_run.py` failed six assertions
for the absent paired launcher, installed binding and input checks.

## Installed test sequence and local review

Traceability now covers 15 identifiers, 17 tasks and four stories. All 11
trace mutation checks passed. The initial site setup stopped on the SQL
import helper's module location. After correcting that setup-only import,
the regular Frappe installer registered exactly frappe and exchange_admin.
The private client defaults file kept setup passwords out of process
arguments and was removed immediately after import.

Against the unchanged 005 client in 310fab1, each of four installed cases
failed after real login. Review lacked a CSRF token. Approval, outage and
audit failed at the first protected management response. After adding the
request guard and authenticated channel, the selected review, approval,
retry and audit cases all passed. The focused run was correctly ineligible
for a complete receipt. The original six launcher and argument assertions
passed. A subsequent full run halted at site control. The expiry fixture
now reads the session ID from the actual session table with a bound value.

The local pre-PR panel reviewed the 007 component diffs at code 5fc1fad and
spec 36fd47f. Findings covered account independence, missing acceptance
cases, reused workers, protected artifacts, reproducibility, incomplete
receipts and cleanup. At 0a418b9 five launcher regressions failed, including
a 65,536-byte partial write of a 200,014-byte frame and an accepted partial
read after deadline. Two further checks at bf70016 failed for missing
disclosure and worker observations. The same 13 launcher checks passed
after 5642f08. Retain independent credentials and fresh authorization for
each case. Installation and login costs remain inside fixed deadlines.

A later integrated run stopped on the session expiry setup. The site worker
had committed its login in another connection. A new transaction and locked
lookup now verify the single current session before aging it and clearing
the cache. The original attempted cleanup reported failure even though an
independent inventory found no surviving runtime. The simulated daemon
removal race failed in 42e6f92 and passed after 5802eae alongside all
13 earlier checks. Cleanup checks both containers and reports forced
removal as a failure. The updated installed run verifies expiry first.

The 007 dependency archive was exported before any installation state was
added to the image. Its OCI index references the exact runtime ID. Rehashed
all content-addressed blobs and the outer archive. The [offline procedure](quickstart.md)
records the digest. No external delivery or clean-machine import was performed.

## Requalification on code 5802eae

The complete baseline passed again. The commands in the [quickstart](quickstart.md)
and [005 private procedure](../005-exchange-administration/private-check.md)
used the synthetic inputs above and no shared resources.

| Group | Result |
| --- | --- |
| Private profile and peer checks | 1 + 45 + 8 passed |
| Locked Rust checks | 4 + 31 + 4 passed |
| Delivery | 44 passed |
| Protocol, private native comparison and administration | 19 + 11 + 34 passed |
| 006 assessment | 126 offline and 6 installed passed with no skips |
| Inherited launcher checks | 2 passed separately |

The 333 inherited runtime cases include no new clinical admission. The
independent 006 CLI again reported two synthetic histories, 12 provenance
refusals, no readable targets and 36 denied mismatches. Clinical eligibility
remains false.

The components were reviewed locally. The permission model still belongs
to Rust. The client is limited to one qualified disposable Frappe build
and generated actors. This exercise does not qualify another release, a
graphical UI, a site identity service, production persistence or a shared
bench. No credential, session, request or database export is retained.

At 5802eae all 16 installed scenarios passed using the ordinary HTTP login
and logout endpoints, session cookies, CSRF and the actual whitelisted app
method. The launcher verified each named successful case and removal of
both runtimes. Independent observations included two distinct tenant
services, alternating and concurrent requests on reused workers, revocation
and logout, one winning publication, a late read during outage pause,
historical withdrawal with an active comparison, and one effect for eligible
original work. Foreign, missing, held, ambiguous, completed and exhausted
deliveries remained ineligible. Three real 30-second leases and both
backoffs were exercised. Missing, invalid and delayed responses produced no
false success. Auditors saw only permitted fields. Database and Redis
inspection used positive marker controls. No marker escaped the inspection.

Cross-checking FS2 found that an unmapped framework administrator still
needed a distinct installed login. At a6dc703 the credential inventory
assertion failed because the fixture provided only the five ordinary
accounts. At 4a64ed0 the setup account has independent credentials and
cannot be assigned a management channel. All 14 launcher and input checks
passed. The four changed files since 5802eae are under
`code/frappe_qualification/` only.

## Latest local results · code 4a64ed0

Re-ran the complete input set on
`4a64ed0f9d1c168941e455549c9f491321634a68`. The 333 inherited runtime cases
and both launcher checks passed again, including the private comparison
and all six installed 006 checks. The 006 CLI retained the exact negative
outcome. No QA credentials, shared sites or live clinical access were used.

The installed 007 launcher reported 16 named successes, zero failures and
successful paired teardown. It included the authenticated unmapped
Administrator with a current CSRF token and no dispatch. Combined runtime
total 349. The 14 new launcher and input checks are counted separately.

The local review covered authentication, scope, retry effects, containment,
failure handling, missing scenarios and reproducibility. The corrections
above were checked against the ratified contract and reviewed diffs.
The 16-case cold run completed inside the independent 600-second deadlines.
This is a functional qualification, with no site performance claim.

The trace gate covers all 15 identifiers and all 17 tasks. All 11 mutation
checks, both feature-path cases, manifest, repository naming and Phase 1
checks passed. The locked 80-package npm installation with scripts disabled
ran OpenSpec 1.12.0 under Node 22.24.0. Strict validation passed for 007 and
all four changes. Local code and spec commits are on `007-frappe-integration`.
At local qualification the assembly still pinned the main revisions.
At that point, admission, clinical use, merge and archive were outside scope.

## T016 hosted validation

The [publication decision](../../openspec/changes/verify-frappe-sessions/decision.md#t016-publication)
covers these three ready-for-review PRs against the verified main branches.
The following runs cover the initial publication, before this evidence
update. The PR checks show subsequent runs on the updated specification
and its assembly pin. That first evidence update left the code revision fixed.

| PR | Initial commit | Project workflow |
| --- | --- | --- |
| [Specification #8](https://github.com/opensoft/openHealthHub-spec/pull/8) | [0b4fb59](https://github.com/opensoft/openHealthHub-spec/commit/0b4fb5977d44d5742d1c7bceccf77ba3223e8bb5) | [Specification contracts passed](https://github.com/opensoft/openHealthHub-spec/actions/runs/49635175611) |
| [Code #6](https://github.com/opensoft/openHealthHub-code/pull/6) | [4a64ed0](https://github.com/opensoft/openHealthHub-code/commit/4a64ed0f9d1c168941e455549c9f491321634a68) | [Rust acceptance passed](https://github.com/opensoft/openHealthHub-code/actions/runs/49635182597) |
| [Assembly #8](https://github.com/opensoft/openHealthHub/pull/8) | [a41afea](https://github.com/opensoft/openHealthHub/commit/a41afeadb6a5f8ec8dfacf6567fd285b19819dab) | [Private pin validation passed](https://github.com/opensoft/openHealthHub/actions/runs/49635322026) |

The code workflow ran preflight, Rust, delivery and exchange on 2026-12-15.
The exchange log records 19 protocol cases and 34 administration cases
with zero failures. The installed
Frappe run and its 14 launcher and input checks remain local evidence.
The offline assessment job reported one skip. No hosted result is claimed
for installed OpenEMR or private peer comparisons.

The assembly advanced both gitlinks, both commit fields and both recursive
tree digests in one commit. The read-only GitHub App fetched both private
revisions. The log confirmed both gitlinks, both digests and all 11 protected
files. Local review found no assembly issues. The diff from main contains
only the plan link, the two gitlinks and the two manifests. All 254 published
tree entries matched their local counterparts.

### Findings at initial publication

SonarCloud cancelled all three checks. GitHub reported that the last
analysis failed without establishing a cause. The specification and assembly
checks returned zero annotations. The [code check](https://github.com/opensoft/openHealthHub-code/runs/152867111426)
returned six failure annotations and two warnings. See the follow-up below.

- Cognitive complexity exceeded 15 in `frappe_qualification/run.py`
  (`cleanup` 21, `main` 27), `exchange_admin/exchange_admin/api.py`
  (`submit` 20) and `exchange_admin/exchange_admin/session.py` (`protect` 36).
- The launcher repeated the literals `site.py` and `controller.py` three times each.
- The Dockerfile warnings requested a shorter install line and sorted packages.

Sourcery skipped all three private repositories under its public-only plan.
No 006 exception carried over. T017 was on hold during initial publication.

## 007 review follow-up · 2026-12-15

The first corrections on [code 2a834bb](https://github.com/opensoft/openHealthHub-code/commit/2a834bb56f80d2f2d36ca356ee885c9a19ff3ec5)
address the eight annotations on the initial publication. No framework,
database, cache, package set, service protocol or approval rule changed.

### Reproduction and repairs

Rechecked the ratified scope and 007 selection, Spec Kit analysis and prerequisites,
all ten core hashes, both component pins, all 11 protected files and strict
OpenSpec validation. The lock, mapping, six private peer heads, four gitlinks
and schema copies matched. Both dependency archives and installed inventories
matched the original inputs. The exchange image includes the app. Compared
with the pre-implementation image, only that source layer changed. Verified
all seven app files against Git and all 12 preceding layers and runtime
configuration against the original. Repeated the inherited and paired
isolation probes before testing. The observer confirmed normal exit, forced
expiry and removal for both sides.

On code `dacee63`, `python3 -IB code/frappe_qualification/test_quality.py`
failed eight of eight assertions on the original implementation. The two
new cleanup controls passed, covering a stuck client and a missing or
ambiguous ownership match. At `4e5ae3d` the same eight assertions passed.

| Function | Initial local score | Revised local score |
| --- | ---: | ---: |
| `cleanup` | 21 | 6 |
| `main` | 27 | 8 |
| `submit` | 20 | 8 |
| `protect` | 36 | 9 |

The local structural checks reproduce the four original scores and enforce
the 15-point limit for the affected functions. They do not certify a hosted
quality gate. The launcher now shares each entry point name across the
allowlist, transfer and execution. The installation command uses shorter
lines and sorted packages. The disposable run still uses the verified offline
image. The revised recipe was not used to replace that image.

### Rerun of local review

Reviewers found two further coverage gaps. A pre-dispatch refusal could
stand in for a losing approval. Two worker names alone could not establish
that different tenants shared a worker or that their requests overlapped. Three
controls failed at `47132bd` in `python3 -IB code/frappe_qualification/test_run.py`.
The worker path duplication check also failed at `370841f`.

At `f9adfa2`, the isolated observer requires both requests to arrive within
a bounded interval before either proceeds. The two matching approvals must
receive one Rust success and one refusal. Each paired tenant read needs
two successful service replies and the expected distinct results.
The site records worker names and temporary tenant aliases on authenticated
dispatch. Reuse requires one worker to have served both tenants. No account,
cookie, credential or request body is included in the worker record.
The follow-up review confirmed both gaps closed. A final check found three
copies of one test worker label. The fixture now shares it.

### Check results after the corrections

[SonarCloud on 2a834bb](https://github.com/opensoft/openHealthHub-code/runs/152885728051)
omitted all eight original annotations and raised four warnings about
exception assertions in `test_run.py`. At `592036b` a new local check
failed at each of the four locations and one inherited assertion. The
[revised tests](https://github.com/opensoft/openHealthHub-code/commit/c29fecf1abccd2d6427d3ad14e2eec2c859e982d)
now separate fixture setup and check the intended failure message.
All 19 launcher, observer and input checks and 10 quality checks passed.
Local review found no outstanding issues in these corrections.

The [SonarCloud check on c29fecf](https://github.com/opensoft/openHealthHub-code/runs/152886873482)
returned zero annotations. GitHub still reports a cancelled analysis. There
is no passing SonarCloud quality gate. Sourcery skipped private review.
The external service limitations were outstanding at the end of review.

The incoming head and final code `c29fecf` each passed all 349 local runtime
cases. The two inherited launcher cases and the 29 current 007 checks are
separate from that total. See the [quickstart](quickstart.md) for commands.

| Local suite | Passed |
| --- | ---: |
| Isolated runner, profile and private comparisons | 1 + 45 + 8 |
| Rust authorization | 4 + 31 + 4 |
| Durable delivery | 44 |
| Exchange, native peers and administration | 19 + 11 + 34 |
| Installed assessment | 132 |
| Installed Frappe sessions | 16 |

All 16 named scenarios passed with paired teardown. The independent 006
assessment again counted 12 provenance refusals, 36 rejected bindings and
zero targets. OpenEMR 8.6.0 remains ineligible.

The [code workflow](https://github.com/opensoft/openHealthHub-code/actions/runs/49640723639)
exercises the repository fixtures in isolation. Installed Frappe,
installed OpenEMR, private peer comparisons and local structural checks
remain separate from that hosted coverage.

## T017 admission

On 2026-12-15 Brett Heap [admitted the reviewed 007 revisions](../../openspec/changes/verify-frappe-sessions/decision.md#t017-admission)
and accepted the cancelled SonarCloud analyses and skipped Sourcery reviews
for 007 only. The decision covers the qualification of the installed
administration client under the disposable synthetic conditions above.
OpenEMR 8.6.0 remains ineligible on the assessed interface. There is no
change to QA, live access, routing or deployment. Merge, archive and
feature 008 remain outside this decision.

### Admission rerun

The [entry procedure](quickstart.md) on 2026-12-15 verified the reviewed
assembly pins, all 10 Spec Kit core hashes, 11 protected files, six private
peer heads, the contract copies, both dependency archives and installed
inventories. The rebuilt exchange image matched the reviewed runtime layers
and configuration. Both the normal and abandoned paired preflights passed
with independent removal checks.

On unchanged code `c29fecf`, all 333 inherited runtime cases and all 16
installed Frappe scenarios passed. Both runtime containers were removed.
The two inherited launcher checks, 19 launcher and observer checks and 10
structural checks passed separately. The independent 006 CLI reproduced
12 provenance refusals, 36 rejected bindings and zero targets. The
installed assessment suite passed all 132 cases without a skip.

The [fresh hosted code run](https://github.com/opensoft/openHealthHub-code/actions/runs/49640723639/attempts/2)
passed preflight, Rust, delivery and exchange. The hosted offline assessment
reported one skip. The installed suites and private peer comparisons ran
locally. Strict OpenSpec validation passed for all four changes, along with
11 traceability checks and two feature-path checks.
