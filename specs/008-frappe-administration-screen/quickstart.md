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
