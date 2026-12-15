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
