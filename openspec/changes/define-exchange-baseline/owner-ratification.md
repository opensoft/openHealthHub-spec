# Owner decision requested before Phase 2

**Status** Proposed on 2026-12-13. No adoption, exception or deployment approval
is recorded. Attach an owner decision to immutable assembly and spec revisions.

## Decision A. Adopt the project constitution

Review the assembly's `.specify/memory/constitution.md` at the proposed commit.
Adopt, amend or decline proposed version 1.0.0. Its five principles cover scope
and isolation, clinical and financial ownership, versioned contracts, delivery
authority and evidence before advancement. Record the owner and effective date.

## Decision B. Ratify the exchange boundary

Review the [proposal](proposal.md), [design](design.md), [routing requirements](specs/exchange-routing/spec.md),
[compatibility requirements](specs/ehr2-compatibility/spec.md) and [billing profile](../../../contracts/v1/README.md)
together. Decide whether to adopt the Rust and Frappe separation, the event
and receipt contract, independent schema pins, source ownership and fail-closed
review behavior. Routing requirements govern future runtime work. The present
tests cover only the subset in the [001 handoff](../../../specs/001-exchange-foundation/spec.md).

## Decision C. Accept or reject the retrospective

The Phase 1 implementation preceded the constitution, feature decomposition
and analysis. Decide whether to accept the existing evidence as the offline
baseline and expressly record this one-time process exception or require
rework. No record here asserts that strict test-first sequencing, prior approval,
independent review or a pre-implementation analysis occurred. Acceptance applies
only to the pinned offline implementation and cannot waive future checks.

## Next scope

The first three decisions do not authorize implementation or deployment of the
server. Agree on a separate bounded Phase 2 OpenSpec change and its feature
decomposition before implementation. Decide which identities can publish or
pause routes, when authority becomes stale, how the durable queue handles
conflicts and restores, and which data and audit periods are permitted. Require
an executable recovery test and permission tests. Carry the accepted routing
requirements forward explicitly. OpenEMR and any real site change remain later
decisions.

Record the decision, conditions, owner, date and reviewed commit IDs. If scope
changes after review, obtain a decision on that revision. Keep this proposal
open until the disposition of deferred requirements and the implementation
evidence are recorded. Do not archive on the strength of offline tests alone.
