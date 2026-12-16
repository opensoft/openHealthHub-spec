## 1. Decision and Spec Kit handoff

- [ ] 1.1 Record the owner's exact revision decision for 012. Verify it covers the [proposal](proposal.md), [design](design.md), [scenarios](specs/exchange-package/spec.md) and [shared gates](../verify-installed-peer-exchange/gates.md).
- [ ] 1.2 Verify 011 admission and all three merged bases. Record the checked commits, pin digests, protected files and 002 preservation inventory.
- [ ] 1.3 Select `012-exchange-package` explicitly. Complete the Spec Kit lifecycle through read-only analysis in `spec/specs/012-exchange-package`. Verify the checklist, both constitution reviews, task mapping and separate resolution record.

## 2. Entry before any suite

- [ ] 2.1 Record strict validation of this change and all changes, the verified CLI and core, predecessor inputs and immutable peer contracts. Stop on any mismatch.
- [ ] 2.2 Verify the declared platform, pinned builders and offline dependencies, restricted inputs, disposable trust root and empty installation targets. Record inventories and ownership boundaries.
- [ ] 2.3 Independently verify all intended isolation, authority, retention and cleanup configurations. Record normal and abandoned removal before the first test and stop on missing evidence.

## 3. Test-first qualification

- [ ] 3.1 After all gates pass, reproduce the cumulative baseline through 011. Reconcile reported groups, skipped cases and independent inventories.
- [ ] 3.2 For each new behavior and finding, record a failing executable assertion and its intended failure before implementing the change. Keep the passing run of the same assertion in Spec Kit evidence.
- [ ] 3.3 PK1 · Compare two package builds, manifests, licenses and independent attestations. Require rejection of each altered input.
- [ ] 3.4 PK2 · Prove invalid configurations leave targets unchanged and valid setup creates no active grant.
- [ ] 3.5 PK3 · Install on two clean targets. Verify versions and a real packaged round trip without a checkout or network download.
- [ ] 3.6 PK4 · Exercise repeated and interrupted installation, restart and scoped removal. Compare unrelated sentinel state before and after.

## 4. Review and disposition

- [ ] 4.1 Repeat inherited and new suites, strict validation, traceability and assembly gates. Complete local reviews and verify all fixes with test-first evidence on the final heads.
- [ ] 4.2 After local validation, publish both component PRs and the assembly PR with one coordinated pin update. Record exact revisions, hosted results, private fetches, recomputed digests and any gaps.
- [ ] 4.3 Obtain explicit owner admission on reviewed revisions. Record remaining limits, verify exact 002 restoration after each run and leave QA, deployment, merge and archive untouched.
