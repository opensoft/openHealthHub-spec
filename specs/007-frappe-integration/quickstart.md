# Reproduce 007

1. Select the three matching branches from the recorded main commits. Set
   `SPECIFY_FEATURE=007-frappe-integration` and
   `SPECIFY_FEATURE_DIRECTORY=spec/specs/007-frappe-integration`. Check
   [authority](../../openspec/changes/verify-frappe-sessions/decision.md),
   constitution, all core hashes and
   `bash .specify/scripts/bash/check-prerequisites.sh --json --require-tasks --include-tasks`.
   Require complete read-only analysis and strict OpenSpec validation for this change and all changes.
2. Verify the assembly base with `python3 -B scripts/validate-pins.py`.
   Recompute the [006 inputs](../006-openemr-read-assessment/quickstart.md)
   and [Frappe inputs](research.md). Verify isolated installed versions and
   independent runtime preflights before any test suite. Stop on drift.
3. Follow [006](../006-openemr-read-assessment/quickstart.md) including
   [005 private comparisons](../005-exchange-administration/private-check.md)
   with the selection above. Require 333 runtime cases and two launcher
   checks. Keep private sources out of hosted fixtures.
4. Capture expected failures before implementing each behavior. Exercise
   `python3 -IB code/frappe_qualification/run.py` with no site arguments.
   Require the independent installed results in addition to simulated
   coverage. Verify cleanup before accepting a run.
5. Repeat all suites. From spec run `python3 -IB ci/trace.py` and
   `python3 -IB ci/test_trace.py`. Validate OpenSpec strictly. Check assembly
   naming, manifest, feature paths and component pins. Record local review
   and hosted coverage separately. Leave publication and admission to
   explicit decisions. Restore 002 exactly.
