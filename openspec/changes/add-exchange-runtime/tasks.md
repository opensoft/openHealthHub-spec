## 1. Ratification and entry gates

- [x] 1.1 Record the owner's P2-1, P2-2, P2-3 and P2-4 decisions, conditions, date and exact revision. Stop on unresolved choices or scope changes.
- [x] 1.2 Verify both assembly pins, the upstream lock and the original 57 checks. Record isolated test boundaries and preserve direct delivery. Before the first run, verify egress restrictions, disposable trust and ADM3 expiry controls with a clock test. [Owner exception for 002 only, 2026-12-13](002-gate-1.2-exception.md) covers the missed first-run timing.
- [x] 1.3 For each feature below, select its named directory under spec/specs in a separate assembly worktree. Check the constitution before and after design. Specify, clarify, plan, map tasks and run read-only Spec Kit analysis before coding. Resolve conflicts first.
- [x] 1.4 Require recorded failing acceptance tests before implementation, then passing results, local review, hosted checks and separate admission for each feature before the next begins.

## 2. Feature 002 · route-authorization

- [x] 2.1 Specify scoped test identities, route policy, key generation and revocation with the feature entry gates.
- [x] 2.2 Write failing binding and cross-tenant tests for RA1, outage and mid-operation revocation tests for RA2 and historical withdrawal tests for RA3.
- [x] 2.3 Implement the isolated authority, authenticated checks and pause boundary. Exercise all permission denials and verify independent consumers.

Brett Heap [admitted feature 002 under T013](002-admission.md) on 2026-12-14.
The decision covers the reviewed heads and accepted check limitations for 002 only.
The owner kept merges and the start of 003 on hold.

## 3. Feature 003 · durable-delivery

- [x] 3.1 Complete feature gates with transaction boundaries, numeric lease and retry limits, independent recovery generation and controlled clocks.
- [x] 3.2 Write failing concurrent commit and crash tests for DD1, ordering and stale lease tests for DD2, lost receipt tests for DD3 and stale backup tests for DD4.
- [x] 3.3 Implement source recovery, PostgreSQL ingestion and bounded workers. Prove one original delivery per binding through retries.
- [x] 3.4 Implement receiver inbox and reconciliation. Restore a deliberately stale backup and prove both matched recovery and blocked divergence.

[003 plan](../../../specs/003-durable-delivery/plan.md) and [entry and test evidence](../../../specs/003-durable-delivery/evidence.md). The owner directed the start of 003 on 2026-12-14 after the 002 merges. Keep QA unchanged and leave 003 unmerged.

Brett Heap [admitted feature 003 under T017](003-admission.md) on 2026-12-14.
The decision covers the reviewed heads and accepts the SonarCloud and
Sourcery limitations for 003 only. Merging and starting 004 remain on hold.

## 4. Feature 004 · exchange-api

- [x] 4.1 Complete feature gates with the five pinned operations, separate control and pilot ledgers, native adapters and exact expected review transitions.
- [x] 4.2 Write failing request and receipt tests for API1, finality and version tests for API2 and real-process parity and isolation tests for API3.
- [x] 4.3 Implement authenticated loopback endpoints, fresh reads and the pilot receiver. Verify no cached or withdrawn data is released and no submitted work changes.
- [x] 4.4 Compare final, correction and withdrawal across both paths, including three terminal receipts per path, no pending deliveries and no duplicate effects.

The owner directed 004 after all three 003 merges on 2026-12-14 and authorized publication for hosted checks. See the [004 plan](../../../specs/004-exchange-api/plan.md) and [gate, test and review evidence](../../../specs/004-exchange-api/evidence.md). Leave the three PRs unmerged.

Brett Heap [admitted feature 004 under T017](004-admission.md) on 2026-12-14.
He accepted the SonarCloud and Sourcery limitations for the reviewed 004
heads only. Merging and starting 005 remain on hold.

## 5. Feature 005 · exchange-administration

- [x] 5.1 Complete feature gates with an actor permission matrix, management contracts, redaction allowlist and expiry controls.
- [x] 5.2 Write failing independent approval and revision tests for ADM1, outage and least-privilege tests for ADM2 and purge and audit tests for ADM3.
- [x] 5.3 Implement the Rust controls and minimal Frappe client. Test two tenants, operator pause during a Frappe outage and refusal of unauthorized resume or retry.
- [x] 5.4 Verify teardown, abandoned-run cleanup, backup expiry and 30-day audit deletion with controlled clocks.

The owner directed 005 after all three 004 merges on 2026-12-14. See the [plan](../../../specs/005-exchange-administration/plan.md), [read-only analysis](../../../specs/005-exchange-administration/analysis.md) and [entry and qualification record](../../../specs/005-exchange-administration/evidence.md). Publication for hosted checks is authorized. Keep QA unchanged and leave all three PRs unmerged.

Brett Heap [admitted feature 005 under T017](005-admission.md) on 2026-12-14 for the reviewed heads. He accepted the SonarCloud and Sourcery limitations for 005 only. Merging and feature 006 require separate direction.

## 6. Evidence and disposition

- [x] 6.1 Run all 57 existing tests and the new permission, recovery, parity and expiry suites. Record redacted counts, failures, commands and limits separately from hosted results.
- [x] 6.2 Revalidate OpenSpec strictly, trace every requirement, review implementation and verify both component pins in the assembly.
- [x] 6.3 Record the disposition of baseline tasks 4.1 and 4.2 with evidence. Leave 4.3 and any site pilot for separate owner decisions. Do not archive incomplete scope.
