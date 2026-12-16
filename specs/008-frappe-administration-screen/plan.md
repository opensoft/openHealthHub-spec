# Implementation plan for the administration screen

**Branch** `008-frappe-administration-screen` · **Date** 2026-12-15 · [Specification](spec.md) · [Ratified revision](../../openspec/changes/add-frappe-administration-screen/decision.md)

## Summary

Operate one assigned synthetic route from the installed app. Keep direct
HTTP clients, independent Rust authority and existing contracts. Bound the
work to one disposable installation profile and the seven approved actions.

## Technical Context

Use the pinned [browser and driver](research.md), installed Frappe 15.128.0,
Python, HTML, CSS and local JavaScript, the existing Rust/PostgreSQL fixture
and two synthetic tenants. Use temporary, isolated browser contexts.
Preserve the [005 limits](../005-exchange-administration/contracts/management.md)
including four control workers, one delivery channel, 64 decisions, three
attempts and bounded run authority. No production throughput claim.
Use the existing hard process deadlines and a finite browser action deadline.
Cover 360 and 1280 CSS pixels. Observe browser, site and recipient separately.

## Constitution Check

| Principle | Before design | After design and required proof |
| --- | --- | --- |
| I | Owner approved only synthetic work | Pin dependencies, isolate browser, prove containment and independent retirement before suites |
| II | Source and recipient responsibilities fixed | No facts or clinical controls, verify receiver counts separately |
| III | Preserve pinned facts 2.0 and links 1.0 | Recompute both peers and rerun direct comparisons, retain the 006 disposition |
| IV | Every action depends on current authority | Check actual logins, assignment, exact revision, grants, pause, retry and uncertainty |
| V | No implementation before gates and failures | Trace every requirement, preserve red and green receipts, review locally and gate admission |

Both design reviews found no constitutional conflict. Runtime proof remains
an entry condition. The 008 checkout exception applies only to placement.

## Project Structure

The assembly selects `spec/specs/008-frappe-administration-screen`.
[State](data-model.md), [interface](contracts/screen.md) and
[reproduction](quickstart.md) belong there. Install the UI and browser
adapter in `code/exchange_admin/exchange_admin/`. Extend the independent
fixture under `code/frappe_qualification/`. Use `spec/ci/` for traceability.
Keep generated accounts, browser dependencies and selection outside Git.

## Delivery and validation

Verify entry, reproduce the full inherited baseline, then prove sign-in
and role isolation first. Add independent approval, pause and retry, then
audit and negative coverage. For each behavior capture an intended failure
before the change. Keep the real browser path and independent observations
mandatory. Repeat all suites and verify cleanup, strict OpenSpec, traceability,
local review and pin checks. Publication and admission require separate
authority. Rollback destroys the run and returns to the verified 007 commits.

## Complexity Tracking

One additional disposable browser process is necessary to observe actual
interaction, history and rendering. Direct HTTP cannot cover them. A general
framework desktop and public routes are unnecessary. Stop if the selected
sandbox cannot be independently verified.
