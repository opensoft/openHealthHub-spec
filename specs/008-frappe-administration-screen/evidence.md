# Feature 008 · Qualification record

## Entry · 2026-12-15

1. Verified the [owner decision](../../openspec/changes/add-frappe-administration-screen/decision.md)
   on `373cc42275b28cf3efd3a2b675b0a1c0d43ffb10`. The starting assembly
   `b2a962061872abed582068a57e9f499a0bc9972a` and both mounted
   component main commits matched GitHub. Verified the pre-run 002
   inventory and restored it exactly after the proposal run.
2. Created matching 008 branches with explicit feature and directory.
   Spec Kit specify, clarify, plan and tasks completed in order.
   Read-only [analysis](analysis.md) verified 15 identifiers, 17 tasks
   and four stories with no conflicts. Prerequisites including tasks
   and 16 checklist items passed. No suite ran during planning.

3. On the exact base heads strict OpenSpec 1.12.0 on Node 22 passed
   the screen change and all five changes. Verified 11 protected files,
   10 core files, gitlinks and both tree digests with the assembly validators
   and an independent sorted-tree check. The unchanged contract lock
   `e53c186c` and mapping `b29b3169` matched. Six independent bare
   upstream heads, four gitlinks, both canonical schemas and four copies
   matched. The 008 spec commit is local. Base pins still name merged 007.

4. Recomputed the [007 inputs](../007-frappe-integration/research.md)
   and [006 inputs](../006-openemr-read-assessment/research.md). Verified
   the two archives, installed package inventories, 187 locked dependencies,
   40 platform requirements, Frappe 15.128.0, MariaDB 10.11.19 and Redis
   7.0.15. The exchange rebuild matched the reviewed layers and configuration
   including all seven committed app files. Verified [browser inputs](research.md)
   by exact digest, image identity, package inventory and driver manifest.
   No shared service, real identity or remote runtime endpoint selected.

5. Before the first suite, the independent delivery, assessment and
   paired Frappe preflights verified volatile storage, unprivileged
   read-only roots, loopback only, IPv4 and IPv6 egress refusal,
   fresh trust, rollback and retention boundaries. Each normal path
   returned 0. Each abandoned watchdog returned 137 and the external
   observer verified removal.
6. The initial stock browser policy stopped Chromium. The scoped
   [browser policy](research.md#container-policy-selected-at-preflight)
   kept all outer capabilities dropped. An initial process observer
   missed Chromium's flattened argument list and rejected the run.
   After correcting observation, the actual Chromium 151.0.7922.34
   reported namespace, PID, network and seccomp sandboxing. Independent
   process status showed UID 1000, zero effective capabilities, no new
   privileges, two filters on the parent, three on each renderer and
   nested PID namespaces in both runs. Private tmpfs, no mounts from
   the host, no published ports, blocked egress and retention passed.
   Normal shutdown returned 0, forced expiry 137 after 19.1 seconds
   on the 18-second watchdog. Verified both removals and zero leftovers.
   No suite ran before these gates.

7. Before implementation the [007 quickstart](../007-frappe-integration/quickstart.md)
   passed with the 008 selection. Private comparisons 1 + 45 + 8, Rust
   4 + 31 + 4, delivery 44, exchange 19, native 11, administration 34,
   installed assessment 132 without skips, then 16 installed Frappe cases.
   All 349 passed. Both inherited launcher cases, 19 observer and launcher
   checks, 10 structural checks, 11 trace tests, two feature-path checks and
   the assembly baseline passed. No runtime remained. The 006 CLI again
   reported 12 refusals, 36 rejected bindings, zero targets and ineligibility.

## First failures

Code `ddea0b7` adds the installed browser cases and local regressions
before the launcher or screen. `python3 -IB code/frappe_qualification/test_screen.py`
failed 11 assertions on missing screen launcher and app modules.
Spec `8ed0255` made `python3 -IB spec/ci/test_trace.py` fail three cases
because missing mappings, unknown references and invalid story numbers in
008 passed silently. Adding the screen check made all 14 pass, with 15
identifiers, 17 mapped tasks and four stories.

The 008 launcher passed seven local checks and the four boundary
checks still failed before the screen module existed. The installed
screen suite failed ten cases at navigation. A status-only diagnostic
confirmed HTTP 403 for the missing document on all ten. The final observer
also stopped on an empty process command. A separate regression reproduced
that failure on a retired process. The observer now skips only confirmed
zombies and rejects unreadable live commands. All eight launcher checks passed,
and the external inventory showed no leftover qualification containers.

## Local review and regression evidence

After implementation in code `f9e36fe`, nine of the original ten
installed browser cases passed. The independent audit comparison failed.
Rust appends the decision for a read *after* the snapshot it returns.
We now compare every displayed row with the next independent snapshot
and require exactly one extra allowed auditor read at its end.

Local review covered the authority boundary, correctness, concurrency,
privacy, containment, test integrity, maintainability, established
patterns and keyboard use. The following failures were observed before
the fixes. The test additions and first corrections are recorded in
`447a204` and `5a2478a`.

- The launcher lacked a bounded handshake and failed to guard all
  local sources. Added split, coalesced, stalled and truncated pipe
  checks, symlink refusal and bounded input reads. Reproduced the
  relay complexity failure and missing interaction command before
  extracting the helpers and providing the isolated runner.
- Browser checks exposed false success on 202, 206, a wrong content
  type and a draft with retained grants. These now require reconciliation.
  A pending review blocked emergency pause while inactive routes still
  offered it. Pause can supersede review or retry, and late results
  cannot replace the pause result.
- An overlong paste silently selected its valid prefix and keyboard
  focus fell back to the page. Check the entire retry input and retain
  visible focus on completion. Verify sign-in, cancellation, confirmation,
  recovery and the late retry warning at the appropriate viewport sizes.
- Missing exact label and revision checks and a reset that discarded
  disclosure evidence failed the observer tests. Require the exact
  values and retain failure through the final browser inspection.
  A second account in another tab of the same context must clear the
  prior view. Compare missing CSRF and injected role refusals separately
  from valid-session, wrong-role attempts that reach Rust.
- A driver-side request in the strengthened delayed-reply check failed
  before it established a valid result. Delay parsing the original
  same-origin success, sign out, then verify delivery and a cleared view.
  Repeated site inspection initially collided with its own temporary
  table. Dropping the table during an active transaction then failed
  in both installed profiles and a focused transaction regression.
  Reuse the connection-local temporary table and remove its control
  row before inspecting real data. No session commit was added.

## Final local qualification · 2026-12-15

The remaining observer regressions and fixes are in code `f5d60ae`
and `abf91c1e1fe60f2be3d3d78d54ac9e40808335cf`. Local follow-up
review checked the final changes against UI1–UI6 and the existing HTTP
contract. No unresolved local blocking finding remained. No hosted
review or owner admission is represented by this record.

Reproduced the [quickstart](quickstart.md) on the final inputs. An
unchanged-image check against 007 correctly detected new source. All
12 earlier exchange layers and image configuration matched. Hashes of all
11 installed app files matched the code commit. The Frappe installation
remained the same verified image.

| Check | Passed | Observed result |
| --- | ---: | --- |
| Inherited runtime cases | 349 | 54 private comparisons, 39 Rust, 44 delivery, 19 exchange, 11 native, 34 administration, 132 assessment and 16 installed Frappe HTTP cases |
| Installed browser scenarios | 11 | All names exactly once, real logins, both tenants, separate Rust and receiver checks, three runtimes removed |
| Isolated Chromium interactions | 18 | Faults, keyboard, exact presentation, late responses and observer controls |
| New boundary and launcher checks | 18 | Containment, input, session, completeness, inspection and teardown |
| Inherited checks outside the runtime count | 31 | Two launchers, 19 observer and launcher checks and 10 structural checks |
| Specification and assembly | 14 + 2 | Trace and feature-path checks passed, all 15 identifiers and 17 tasks mapped across four stories |

- **UI1 and UI2** Verified assigned roles, absent authority, expired
  sessions, tab changes and history. Malformed requests stopped before
  forwarding. Valid-session forbidden writes reached Rust without a
  change. The exact reviewed grants and revision matched, cancellation
  sent no request, stale approval failed and one concurrent publication won.
- **UI3 and UI4** Checked the original delivery and receiver, missing
  and foreign identifiers, duplicate and held work, real retry limits,
  independent outage pause and explicit resume. No automatic repeat or
  delayed replacement of a newer result. Checked all seven operations
  at 360 and 1280 CSS pixels in the pinned browser.
- **UI5 and UI6** Compared the seven redacted audit fields, checked
  inert output, storage, diagnostics, site logs, cache and database
  controls. Verified overlapping sessions and independent removal.
  No qualification container remained. No shared site or live data.
- The assessment continued to report zero targets and an ineligible
  OpenEMR 8.6.0 source. All five strict OpenSpec validations passed.
  Prerequisites, core checks, manifest, naming, baseline gitlinks, both
  tree digests and 11 protected shape files matched. No whitespace errors.

## Status before publication

Assembly plan commit `cf469327337f96cb23a15cd4fb6cba88c35f720b`
keeps the two published 007 pins. All three main branches still matched
the entry commits on GitHub. The 008 heads are local. T016 requires
separate publication authorization, component publication, a single
assembly pin commit, private fetch verification, hosted checks and review
of the resulting assembly. Earlier exceptions have no effect on 008.
T017 requires explicit admission on reviewed revisions. No authorization
for QA changes, deployment, real accounts, merge or archive.

## T016 publication and hosted checks

On 2026-12-15 the owner [authorized publication](../../openspec/changes/add-frappe-administration-screen/decision.md#t016-publication).
The following results identify the first published revisions. This
evidence update follows those runs. Its own specification and assembly
checks are tracked on the respective PRs.

| Pull request | First published head | Hosted verification |
| --- | --- | --- |
| [Spec #9](https://github.com/opensoft/openHealthHub-spec/pull/9) | `634eb90565b5d300a7161ef71218e8bf7bf92efe` | [Specification contracts](https://github.com/opensoft/openHealthHub-spec/actions/runs/49659467750) passed all 14 trace tests and all five strict OpenSpec changes |
| [Code #7](https://github.com/opensoft/openHealthHub-code/pull/7) | `abf91c1e1fe60f2be3d3d78d54ac9e40808335cf` | [Rust acceptance](https://github.com/opensoft/openHealthHub-code/actions/runs/49659471289) passed preflight, Rust, delivery and exchange |
| [Assembly #9](https://github.com/opensoft/openHealthHub/pull/9) | `27ef0d26c99df4321767c8ae0922f7fbe84360a3` | [Validation](https://github.com/opensoft/openHealthHub/actions/runs/49659725229/job/152954714593) passed naming, manifest and lockstep pins |

The component PRs were open on the exact locally qualified commits
before assembly publication. Both gitlinks, commit fields and tree
digests moved in one commit. There were no workflow references to move.
Local assembly review verified the plan link and the four pin changes
against main with no actionable finding. All 280 published file and
gitlink entries matched the local trees, including path, mode, type and
object ID.

The hosted job used the App with read-only contents permission and
reported the App as credential source. Its two submodule checkouts
matched the full component IDs above. The validator recomputed the
specification tree beginning `62c824e110ba` and the code tree beginning
`0c73cad95ed3`, verified both gitlinks and all 11 protected shape files.
The unavailable-components fallback was skipped and the pin check ran.

The hosted code jobs passed isolation and expiry preflight, the timeout
and launcher checks, 39 Rust tests, 44 delivery cases, 19 exchange cases
and 34 administration cases. The offline assessment reported 126 tests
and one skip. The installed source class requires the separately verified
OpenEMR archive. No installed OpenEMR or private peer coverage is inferred
from that job. The 16 installed Frappe HTTP scenarios and 11 installed
browser scenarios also remain local evidence on the same code commit.

### Findings on the first published code revision

On these heads the assembly and specification passed SonarCloud.
The [code analysis](https://github.com/opensoft/openHealthHub-code/runs/152954224737)
ended cancelled. The provider reported a failed analysis without
establishing its cause. It returned 36 annotations on code `abf91c1`.
The annotations alone do not explain the cancellation.

| File in the code repository | Failure annotations | Warning annotations | Review focus |
| --- | ---: | ---: | --- |
| `frappe_qualification/browser.js` | 2 | 6 | Absolute driver import and temporary path, collection checks, regular expressions, helper placement and async startup |
| `frappe_qualification/test_interaction.js` | 3 | 3 | Absolute import and two temporary paths, redirect fixture and startup |
| `frappe_qualification/screen_run.py` | 1 | 0 | Handshake complexity 16 against a limit of 15 |
| `exchange_admin/exchange_admin/screen.py` | 1 | 2 | Header name flagged as a potential secret, loopback HTTP and cookie transport |
| `exchange_admin/exchange_admin/screen.js` | 0 | 14 | Membership checks, pending operation comparisons, error messages and promise handling |
| `exchange_admin/exchange_admin/screen.html` | 0 | 2 | Status element and dialog heading |
| `frappe_qualification/test_screen.py` | 0 | 2 | Mock return value and exception assertion |

The line 18 `TOKEN` literal names the CSRF header. The actual token
comes from the current session. Browser driver paths refer to isolated
volatile storage. HTTP is confined to the disposable environment.
These observations do not dismiss findings or approve exceptions.
Sourcery skipped all three private repositories under its public-only
plan. GitHub Actions also warned about actions targeting Node 20 being
run on Node 24. No exception from a previous feature applies.
T017 was on hold at initial publication. QA, merge and 009 were outside scope.

## T016 review follow-up

On 2026-12-15, the entry checks passed again before testing. They covered the 007
bases and published 008 pins, the ratified scope, Spec Kit selection and
analysis, protected files, peers, strict OpenSpec, verified inputs and
isolation. Normal and abandoned launches both removed their runtimes.

### Failures before changes

| Code test revision | Observed failure | Correction |
| --- | --- | --- |
| `a9a21b6` | 42 failed assertions including subtests for the original 36 annotations. Two browser scenarios failed on staging and accessible feedback. The installed check rejected the session cookie flags. | `2837b5a` |
| `6bf1506` | Keyboard entry bypassed focus. Browser controls exposed malformed login acceptance, outage handling, a leaked context, two audit comparison gaps and two retry races. | `84eea13` |
| `a4a7df8`, refined in `1ea8d95` | Three [follow-up annotations](https://github.com/opensoft/openHealthHub-code/runs/152976420496) concerned dispatcher complexity and two array constructions. A branch budget and both construction checks failed locally. | `d2db103` |

Drivers import the pinned package relative to private staging and await
startup. The launcher bounds the greeting separately. The screen uses
native feedback, exact membership, one type for pending operations and
fixed error messages. The CSRF constant identifies a header. Session
cookies require Secure, HttpOnly and SameSite Strict. The synthetic site
still uses HTTP on its fixed loopback origin. The adapter also checks the
peer and scheme. This provides no qualification for a network deployment.

Local review covered security, reliability, compatibility, performance,
maintainability and the independent browser evidence. After a failed
pause and a new review, the screen blocks a second retry until the first
settles. A refused pause preserves the reconciliation warning. Audit comparison
rejects blank numbers and duplicate fields. A same-origin 307 test failed
when redirect protection was removed in a disposable copy. Follow-up
review found no unresolved local blocker.

### Results on code `d2db10362d46ca4e924e50c9857adfd3c8f51a34`

All 349 inherited runtime cases passed, including 16 installed Frappe HTTP
scenarios. The 18 boundary and launcher checks, 24 review checks and 30
controlled Chromium scenarios passed. All 11 installed browser cases
passed exactly once with independent observation and removal of all three
runtimes. The 12 earlier image layers and configuration matched, and all
11 installed app files matched this revision.

[Hosted code validation](https://github.com/opensoft/openHealthHub-code/actions/runs/49666377815)
passed all four jobs with the same offline assessment limitation described
above. The [latest SonarCloud check](https://github.com/opensoft/openHealthHub-code/runs/152978781532)
returned zero annotations. GitHub recorded cancellation and SonarCloud
reported analysis failure without a cause. A passing quality gate remains
unverified. No rules were suppressed. Sourcery skipped private review.
At the end of review, both limitations still required a decision for 008.

## T017 admission

On 2026-12-15 Brett Heap [admitted the reviewed 008 revisions](../../openspec/changes/add-frappe-administration-screen/decision.md#t017-admission)
and accepted the cancelled code SonarCloud analysis and the three skipped
Sourcery reviews for 008 only. The specification and assembly passed their
SonarCloud checks. The code analysis returned zero annotations but did
not pass. The decision covers synthetic qualification only. QA, clinical
eligibility, routing and deployment remain unchanged. Merge, archival and
feature 009 require separate authorization.

### Admission rerun

The [entry checks](quickstart.md) on 2026-12-15 verified the reviewed pins,
10 Spec Kit core hashes, 11 protected files, private peers, schema copies,
contract lock and mapping. All 281 published file and gitlink entries on
the reviewed heads matched the local Git trees. The read-only GitHub App
[fetched both private revisions](https://github.com/opensoft/openHealthHub/actions/runs/49667618262/job/152982821404)
and the assembly verified both tree digests.

The first delivery preflight stopped before testing because private
checkout permissions prevented the unprivileged runtime from reading
its retention probe. Restoring normal tracked file modes left the Git
contents unchanged. The rebuilt exchange image ID differed. All 13
filesystem layers, runtime configuration, platform and the 11 app files
matched the reviewed build. The dependency archives, installed inventories,
browser inputs and renderer sandbox passed verification. Normal and
abandoned preflights passed with independent cleanup before the suites ran.

On unchanged code `d2db103`, the rerun passed all 349 inherited cases,
including 16 installed Frappe HTTP scenarios. All 11 installed browser
scenarios passed exactly once, as did the 30 controlled browser scenarios,
18 boundary and launcher checks and 24 review regressions. The two inherited
launcher checks, 19 launcher and observer checks and 10 structural checks
also passed. The assessment ran 132 cases without skips and returned zero
targets. No qualification container remained.

[Hosted code attempt 2](https://github.com/opensoft/openHealthHub-code/actions/runs/49666377815/attempts/2)
passed all four jobs. The hosted offline assessment retained its one skip.
Strict OpenSpec validated the change and all five active changes.
All 14 traceability tests and two feature-path tests passed. The admission
and pin commits have separate hosted checks on their respective PRs.
