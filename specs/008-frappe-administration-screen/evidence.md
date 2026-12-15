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

## Remaining gates

Assembly plan commit `cf469327337f96cb23a15cd4fb6cba88c35f720b`
keeps the two published 007 pins. All three main branches still matched
the entry commits on GitHub. The 008 heads are local. T016 requires
separate publication authorization, component publication, a single
assembly pin commit, private fetch verification, hosted checks and review
of the resulting assembly. Earlier exceptions have no effect on 008.
T017 requires explicit admission on reviewed revisions. No authorization
for QA changes, deployment, real accounts, merge or archive.
