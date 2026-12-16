## 1. Authority and Spec Kit handoff

- [x] 1.1 Record the owner's decision on the exact proposed revision in [decision.md](decision.md). Verify scope, constitution status, Phase 2 decisions and the continuing 006–008 limits.
- [x] 1.2 Verify the three starting commits, matching branches and original 002 snapshot. Explicitly set `SPECIFY_FEATURE=009-participant-opt-in` and `SPECIFY_FEATURE_DIRECTORY=spec/specs/009-participant-opt-in`. Verify exact 002 restoration after every run under the 009-only exception.
- [x] 1.3 Complete Spec Kit specify, clarify, plan and tasks in order. Verify both constitution checks, the requirements checklist, prerequisites including tasks and coverage of every scenario. Record read-only analysis separately and resolve conflicts before implementation.

## 2. Before any test suite

- [x] 2.1 Record strict OpenSpec validation for this change and all changes. Verify both base gitlinks and tree digests, 11 protected files, 10 Spec Kit hashes, contract lock, mapping, six independent peer heads, four peer gitlinks, two canonical schemas and four peer copies.
- [x] 2.2 Verify immutable inputs, dependency archives, installed inventories, tool and image identities for the [inherited suites](../../../specs/008-frappe-administration-screen/quickstart.md) and participant qualification. Block on drift, unverified inputs or shared state.
- [x] 2.3 Independently verify each intended runtime configuration, private loopback, blocked external IPv4 and IPv6, process and credential separation, sandbox, volatile storage, fresh trust, least privilege, deadlines and normal and abandoned cleanup. Record the ordered results. Stop on any failed or missing gate.

## 3. Qualification and disposition

- [x] 3.1 Reproduce the 008 baseline of 349 inherited cases, 18 boundary checks, 24 review regressions, 30 controlled browser cases and 11 installed browser scenarios. Verify the separate 31 launcher, observer and structural checks, 14 traceability and two feature-path checks. Investigate discrepancies first.
- [x] 3.2 For every new behavior or fix, including validation changes, run an executable failing case before implementing it. Record the intended failure reason and the unchanged passing assertion. Keep the detailed sequence in Spec Kit.
- [x] 3.3 Verify PI1–PI3 across both sides and two tenants. Correlate client results with independent Rust review and audit, including denied privileges, single-use confirmation, competing grants and redraft.
- [x] 3.4 Verify PI4–PI6 through independent observations of pause, regrant, approval races, release boundaries, receiver counts, stale and unknown outcomes, expiry, redaction and removal. Separate controlled fault cases from real service evidence.
- [x] 3.5 Repeat inherited and new suites, traceability, strict validation, assembly checks and local reviews on the final revisions. Address findings with failing regressions first and retain the results.
- [x] 3.6 On separate publication authority, publish both components, update both assembly pins together in one commit and verify hosted checks, private fetches, digests and assembly review. Record external limitations afresh.
- [x] 3.7 Obtain explicit admission on the reviewed revisions and record the decision, outstanding limitations and remaining holds. Verify no QA, live, merge or archive authority is implied.
