## 1. Decision and Spec Kit handoff

- [x] 1.1 Record the owner's exact revision decision for 011. Verify it covers the [proposal](proposal.md), [design](design.md), [scenarios](specs/exchange-recovery/spec.md) and [shared gates](../verify-installed-peer-exchange/gates.md).
- [x] 1.2 Verify 010 admission and all three merged bases. Record the checked commits, pin digests, protected files and 002 preservation inventory.
- [x] 1.3 Select `011-exchange-recovery` explicitly. Complete the Spec Kit lifecycle through read-only analysis in `spec/specs/011-exchange-recovery`. Verify the checklist, both constitution reviews, task mapping and separate resolution record.

## 2. Entry before any suite

- [x] 2.1 Record strict validation of this change and all changes, the verified CLI and core, predecessor inputs and immutable peer contracts. Stop on any mismatch.
- [x] 2.2 Pin storage, witness, checkpoint and supervisor inputs. Verify the independent commit observation plan and process boundaries for ordinary restart and coordinated restore.
- [x] 2.3 Independently verify all intended isolation, authority, retention and cleanup configurations. Record normal and abandoned removal before the first test and stop on missing evidence.

## 3. Test-first qualification

- [x] 3.1 After all gates pass, reproduce the cumulative baseline through 010. Reconcile reported groups, skipped cases and independent inventories.
- [ ] 3.2 For each new behavior and finding, record a failing executable assertion and its intended failure before implementing the change. Keep the passing run of the same assertion in Spec Kit evidence.
- [x] 3.3 RC1 · Compare durable state before and after each source, worker, database and service stop. Require one recovery per eligible commitment.
- [x] 3.4 RC2 · Check attempts, lease ownership, backoff and receipt reconciliation under late and competing completions.
- [x] 3.5 RC3 · Restore behind a revocation and consumed read. Prove stale authority stays invalid and a discrepancy blocks resume.
- [x] 3.6 RC4 · Exercise both sender transitions and interruption between them. Observe at most one active sender and one effect.
- [x] 3.7 RC5 · Check original expiry, exhausted decision counts and independent removal of abandoned recovery material.

## 4. Review and disposition

- [ ] 4.1 Repeat inherited and new suites, strict validation, traceability and assembly gates. Complete local reviews and verify all fixes with test-first evidence on the final heads.
- [ ] 4.2 After local validation, publish both component PRs and the assembly PR with one coordinated pin update. Record exact revisions, hosted results, private fetches, recomputed digests and any gaps.
- [ ] 4.3 Obtain explicit owner admission on reviewed revisions. Record remaining limits, verify exact 002 restoration after each run and leave QA, deployment, merge and archive untouched.
