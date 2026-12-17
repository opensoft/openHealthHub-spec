## 1. Decision and Spec Kit handoff

- [x] 1.1 Record the owner's exact revision decision for 013. Verify it covers the [proposal](proposal.md), [design](design.md), [scenarios](specs/exchange-upgrades/spec.md) and [shared gates](../verify-installed-peer-exchange/gates.md).
- [x] 1.2 Verify 012 admission and all three merged bases. Record the checked commits, pin digests, protected files and 002 preservation inventory.
- [x] 1.3 Select `013-exchange-upgrades` explicitly. Complete the Spec Kit lifecycle through read-only analysis in `spec/specs/013-exchange-upgrades`. Verify the checklist, both constitution reviews, task mapping and separate resolution record.

## 2. Entry before any suite

- [x] 2.1 Record strict validation of this change and all changes, the verified CLI and core, predecessor inputs and immutable peer contracts. Stop on any mismatch.
- [x] 2.2 Verify the preceding package, candidate build inputs, migration design, compatibility ranges, population fixtures and recovery inputs. Record the independent baseline counts for every work state.
- [x] 2.3 Independently verify all intended isolation, authority, retention and cleanup configurations. Record normal and abandoned removal before the first test and stop on missing evidence.

## 3. Test-first qualification

- [x] 3.1 After all gates pass, reproduce the cumulative baseline through 012. Reconcile reported groups, skipped cases and independent inventories.
- [x] 3.2 For each new behavior and finding, record a failing executable assertion and its intended failure before implementing the change. Keep the passing run of the same assertion in Spec Kit evidence.
- [x] 3.3 UP1 · Verify both distinct packages and the actual migration before rehearsal. Compare the accepted transition plan with refused combinations and verify zero changes on failed preflight.
- [x] 3.4 UP2 · Verify exact versions and preserved commitments after migration. Confirm mixed versions and competing plans cannot serve.
- [x] 3.5 UP3 · Interrupt each durable boundary. Confirm replay never repeats a migration and contradictory evidence stops progress.
- [x] 3.6 UP4 · Verify compatible reversal, coordinated recovery and refusal when no safe checkpoint exists. Reconcile the late receipt and sender counts.

## 4. Review and disposition

- [x] 4.1 Repeat inherited and new suites, strict validation, traceability and assembly gates. Complete local reviews and verify all fixes with test-first evidence on the final heads.
- [ ] 4.2 After local validation, publish both component PRs and the assembly PR with one coordinated pin update. Record exact revisions, hosted results, private fetches, recomputed digests and any gaps.
- [ ] 4.3 Obtain explicit owner admission on reviewed revisions. Record remaining limits, verify exact 002 restoration after each run and leave QA, deployment, merge and archive untouched.
