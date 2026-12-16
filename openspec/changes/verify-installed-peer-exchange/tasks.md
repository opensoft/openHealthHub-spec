## 1. Decision and Spec Kit handoff

- [x] 1.1 Record the owner's exact revision decision for 010. Verify it covers the [proposal](proposal.md), [design](design.md), [scenarios](specs/installed-peer-exchange/spec.md) and [shared gates](gates.md).
- [x] 1.2 Verify 009 admission and all three merged bases. Record the checked commits, pin digests, protected files and 002 preservation inventory.
- [x] 1.3 Select `010-installed-peer-exchange` explicitly. Complete the Spec Kit lifecycle through read-only analysis in `spec/specs/010-installed-peer-exchange`. Verify the checklist, both constitution reviews, task mapping and separate resolution record.

## 2. Entry before any suite

- [x] 2.1 Record strict validation of this change and all changes, the verified CLI and core, predecessor inputs and immutable peer contracts. Stop on any mismatch.
- [x] 2.2 Verify the installation plan for both pinned peers and the administration site, including build inputs, dependency closure, migration hooks, independent stores, native adapter boundaries and observer access. Record the supported interfaces or stop on a missing contract.
- [x] 2.3 Independently verify all intended isolation, authority, retention and cleanup configurations. Record normal and abandoned removal before the first test and stop on missing evidence.

## 3. Test-first qualification

- [x] 3.1 After all gates pass, reproduce all 535 distinct 009 checks. Reconcile reported groups, skipped cases and independent inventories.
- [ ] 3.2 For each new behavior and finding, record a failing executable assertion and its intended failure before implementing the change. Keep the passing run of the same assertion in Spec Kit evidence.
- [x] 3.3 IP1 · Verify separate installed sites, two tenants and independent control ledgers. Require refusals for shared or substituted inputs.
- [x] 3.4 IP2 · Compare screen and terminal decisions against Rust state. Prove that stopping Rust interrupts only the hub path.
- [x] 3.5 IP3 · Correlate committed notifications, ingestion, effects and receipts. Require zero effects for rollback and one for a lost response.
- [ ] 3.6 IP4 · Compare fresh final and corrected reads across both pairs. Confirm stale versions and changed authority cannot release facts.
- [ ] 3.7 IP5 · Verify withdrawal scope, participant revocation, independent pause and administration outage against site history.
- [ ] 3.8 IP6 · Reject false success, compare sanitized counts and verify interrupted installation and runtime disposal.

## 4. Review and disposition

- [ ] 4.1 Repeat inherited and new suites, strict validation, traceability and assembly gates. Complete local reviews and verify all fixes with test-first evidence on the final heads.
- [ ] 4.2 After local validation, publish both component PRs and the assembly PR with one coordinated pin update. Record exact revisions, hosted results, private fetches, recomputed digests and any gaps.
- [ ] 4.3 Obtain explicit owner admission on reviewed revisions. Record remaining limits, verify exact 002 restoration after each run and leave QA, deployment, merge and archive untouched.
