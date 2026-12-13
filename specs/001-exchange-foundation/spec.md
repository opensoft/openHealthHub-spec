# Feature specification for the exchange foundation

**Feature branch** `001-exchange-foundation` · **Created** 2026-12-13
**Status** Accepted retrospectively on 2026-12-13 under the [one-time exception](../../openspec/changes/define-exchange-baseline/owner-ratification.md).
**Input** [OpenSpec baseline proposal](../../openspec/changes/define-exchange-baseline/proposal.md)
and [qualification scope](../../openspec/changes/define-exchange-baseline/specs/ehr2-compatibility/spec.md).

Phase 1 determines whether the billing profile can describe the results
of an existing exchange. Two independent synthetic pairs exercise the native
adapters. Only the second pair also supplies projected evidence to a checker.

## User Scenarios & Testing

### User Story 1 - Reproduce the reference exchange (Priority P1)

An integration engineer needs to know exactly which versions produced the
reference behavior. A passing result on unrelated versions would be misleading.

**Independent test** Verify both assemblies against the lock, extract only
committed sources and compare both packaged schema copies with their authority.

1. Given the pinned pair, when the baseline runs, then the full reference suite passes.
2. Given a different component or schema, when inputs are verified, then the driver refuses to run the comparison.

### User Story 2 - Preserve the billing decision (Priority P1)

A practice reviewer needs the same revision held after correction and withdrawal.
An incorrect decision could leave a stale review usable.

**Independent test** Send a synthetic final, correction and withdrawal twice
each with the same source event identity. Inspect review state on both pairs.

1. Given confirmed evidence, when final delivery is acknowledged, then a fresh read returns the original diagnosis and an unchanged review.
2. Given the correction, when acknowledged, then the prior review is held, submitted work requires human review and only a new authorized read can produce a usable revision.
3. Given withdrawal, when the read repeats, then it is refused and the replacement review is held.

### User Story 3 - Reject misleading evidence (Priority P2)

A reviewer needs to distinguish a usable receipt from inconsistent or unresolved
evidence before relying on the comparison.

**Independent test** Alter bindings, lineage, receipt correlation and forbidden
fields in valid synthetic examples. Exercise historical and paused scopes.

1. Given a conflicting subject, purpose or recipient, when inspected, then the bundle fails.
2. Given a retry or unresolved withdrawal, when inspected, then the result explicitly remains nonterminal.
3. Given an extra clinical field in a notice, when validated, then both structural and semantic checks refuse it.

### Edge Cases

A revoked link with separate historical permission can carry a withdrawal.
A paused route blocks even that. A pending read cannot restore a withdrawn fact.
An identical replay must reuse its receipt. Missing correction ancestry cannot
be treated as settled. An unsigned encounter cannot become billable.

## Requirements

### Functional Requirements

- **FR-001** The engineer must verify both assembly commits, all four component pins and the two independently versioned schema digests before comparison.
- **FR-002** The comparison must use generated peer identities, synthetic encounters, temporary ledgers and local transport only.
- **FR-003** The reviewer must be able to confirm signed finality and reject unsigned or unconfirmed facts before use.
- **FR-004** Each correction must identify its exact predecessor, hold that review, preserve submitted work for review and require a fresh read.
- **FR-005** A withdrawal must identify its targets, block stale use and hold the affected revision.
- **FR-006** Replaying the same source event must yield the same message and receipt without a second effect. Conflicting replay must be refused.
- **FR-007** Notifications must carry references only. Clinical content and unrecognized fields must be rejected.
- **FR-008** The checker must reject a mismatch in tenant, source, destination, link, purpose, profile, schema, mapping or receipt binding.
- **FR-009** Reviewers must distinguish accepted, retry and reconcile. Neither unresolved outcome can authorize release.
- **FR-010** Patient-link revocation must remain on its separate 1.0 schema. A historical grant may describe a withdrawal only. Pause overrides that grant.

### Key Entities

A route and verified patient link scope each exchange. A source event identifies
a change to versioned facts. A delivery identifies a recipient obligation.
A receipt records its disposition. A review revision records the practice decision.

## Success Criteria

### Measurable Outcomes

- **SC-001** Both pinned application pairs reproduce the signed visit, correction and withdrawal, with matching actions and diagnoses, three receipts each and zero pending deliveries after replay.
- **SC-002** All defined invalid evidence cases are refused and neither of the two unresolved states is reported as accepted.
- **SC-003** The reference, comparison and checker suites pass all 57 tests without skips or writes to any shared site.

## Assumptions

The reference data is entirely synthetic. Evidence snapshots are trusted test
inputs. They confer no runtime permissions. A running hub, durable hub recovery,
administration, performance, additional sources and live routing are outside 001.
See [clarifications](clarifications.md) and [the readiness checklist](checklists/requirements.md).
