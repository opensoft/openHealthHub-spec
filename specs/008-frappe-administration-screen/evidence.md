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
