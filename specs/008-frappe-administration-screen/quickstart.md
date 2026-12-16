# Reproduce 008

1. Follow the [decision](../../openspec/changes/add-frappe-administration-screen/decision.md)
   and select matching branches with `SPECIFY_FEATURE=008-frappe-administration-screen`
   and `SPECIFY_FEATURE_DIRECTORY=spec/specs/008-frappe-administration-screen`.
   Run Spec Kit prerequisites with tasks and inspect the separate analysis.
2. Apply the [007 gates](../007-frappe-integration/quickstart.md) with
   this selection. Validate the 007 base pins before changing a component
   pin. Require strict OpenSpec for this change and all changes and the
   exact locks, private peers, archives and installed packages.
3. Acquire the exact [browser inputs](research.md) before isolation. Store
   the verified tarball and profile as `playwright-core-1.62.0.tgz` and
   `seccomp_profile.json` under `$HOME/.cache/openhealthhub-008`.
   Require nonroot sandboxed renderer evidence, private storage, blocked
   egress, lifetime, teardown and independent removal on normal and lost
   launcher paths for the intended configurations. Do not run suites if
   any gate fails.
4. Reproduce the 349 runtime cases and separate checks from 007. Run
   both launcher and structural checks before installed qualification.
   Retain installed evidence separately from offline checks. Capture each
   new intended failure before implementation and rerun unchanged.
5. Run the screen checks from `code/frappe_qualification/` on synthetic
   inputs only. Verify every named case and all removals. Repeat the
   complete baseline, traceability, strict validation, assembly checks and
   local review. Record commands and disposition separately. Restore the
   exact 002 snapshot after each run. No site, QA or external traffic.

## Screen commands

From the assembly root, after the gates and the inherited suite above,
use the fixed verified cache and the local driver. No site URL, session,
account, or service configuration is accepted.

```sh
python3 -IB code/frappe_qualification/test_screen.py
python3 -IB code/frappe_qualification/test_screen_quality.py
python3 -IB code/frappe_qualification/screen_run.py --interactions
python3 -IB code/frappe_qualification/screen_run.py
python3 -IB spec/ci/test_trace.py
python3 -IB spec/ci/trace.py
```

Expect 18 boundary and launcher checks, 24 review regression checks,
30 isolated Chromium interactions and 11 installed scenarios.
The interaction command uses controlled replies for error and keyboard
coverage. Only the final screen command starts the actual synthetic site
and independent Rust observer. It must report all 11 names once and
confirm removal of the three runtimes.
A missing result, disabled sandbox, leaked marker or leftover runtime
blocks qualification. Run the [007 checks](../007-frappe-integration/quickstart.md)
again on the final sources. Report direct HTTP and browser counts separately.

Run `openspec validate add-frappe-administration-screen --strict --no-interactive`
and `openspec validate --all --strict --no-interactive` from `spec/` with
the locked CLI. Run `python3 -B scripts/validate-pins.py` at the assembly.
Until publication, the recorded gitlinks refer to merged 007. Select
the two local 008 branches explicitly for this work. After separate
publication approval, push both legs before advancing the assembly
gitlinks and pin files together and verifying private fetches.
