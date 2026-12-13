# Retrospective evidence for 001

Rerun on 2026-12-13 with Python 3.14.0 and Rust 1.93.0. All results below are
local. The comparison used generated test data, loopback listeners and fresh
temporary ledgers. No shared QA traffic or deployment formed part of this run.

| Input or suite | Verified outcome |
| --- | --- |
| [Starting assembly](https://github.com/opensoft/openHealthHub/commit/dcb8b93efd9e27f24f757d64778fe838879429b6) | Source of original pin pair |
| [Starting spec](https://github.com/opensoft/openHealthHub-spec/commit/119447ae075237089aa54b261917e940a632d4e7) | Existing OpenSpec proposal and profile definitions |
| [Original implementation diff](https://github.com/opensoft/openHealthHub-code/commit/e6c68528abd8e6371f6c588c86e3baa928c9d0c8) | Unchanged checker and harness |
| [Locked inputs](../../contracts/upstreams.lock.json) | Both assemblies, their four components and both native schemas verified |
| Rust unit tests | 4 passed, 0 failed, 0 ignored |
| Native interoperability tests | 45 passed, 0 failed, 0 skipped |
| Comparison tests | 8 passed, 0 failed, 0 skipped |

## Outcome trace

- FR-001, FR-002 and SC-003 use the qualification driver and the full upstream suite.
- FR-003 through FR-006 and SC-001 use test_two_independent_pairs_same_outcomes.
  Both pairs returned E11.9 then Z23. Each finished with three receipts and zero
  pending deliveries. The prior revision was held and a stale read refused.
- FR-007, FR-008 and SC-002 use test_no_content_in_notice, test_fail_closed,
  test_reject_mixed_peer_or_receipt and the Rust shape and lineage tests.
- FR-009 and FR-010 use test_historical_scope_and_unresolved_status and
  test_patient_link_revocation_is_a_distinct_contract. The latter checks schema
  compatibility only. No live revocation was performed.

[Reproduction](quickstart.md) · [Owner ratification](../../openspec/changes/define-exchange-baseline/owner-ratification.md)

There is no historical record establishing a prior constitution, approval,
test-first sequence, pre-implementation analysis or independent admission.
The new analysis is retrospective. The first Rust service, Frappe app,
operational recovery and live performance remain untested.
