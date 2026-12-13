# Owner ratification of the exchange baseline

**Decision** A, B and C approved by project owner Brett Heap on 2026-12-13.
Effective that day. This record transcribes the owner's instruction in the
project conversation. It is separate from GitHub review and site authorization.

> i approve A, B and C. go ahead and record my ratification, merge the openHealthHub governance backfill, verify the assembly pins, and prepare the Phase 2 OpenSpec proposal for review. keep QA unchanged.

## Reviewed revisions

| Scope | Immutable revision |
| --- | --- |
| Governance assembly and constitution | [f170a45047b6a90049ad4ea54c5c368df7f63ba0](https://github.com/opensoft/openHealthHub/commit/f170a45047b6a90049ad4ea54c5c368df7f63ba0) |
| [Decision request](https://github.com/opensoft/openHealthHub-spec/blob/0b25448bd4e776a7b1b5a9b6bbd7336ce16f0797/openspec/changes/define-exchange-baseline/owner-ratification.md), specification and contracts | [0b25448bd4e776a7b1b5a9b6bbd7336ce16f0797](https://github.com/opensoft/openHealthHub-spec/commit/0b25448bd4e776a7b1b5a9b6bbd7336ce16f0797) |
| Existing offline checker and tests | [e6c68528abd8e6371f6c588c86e3baa928c9d0c8](https://github.com/opensoft/openHealthHub-code/commit/e6c68528abd8e6371f6c588c86e3baa928c9d0c8) |

## A. Constitution adopted

Brett Heap adopted [constitution 1.0.0](https://github.com/opensoft/openHealthHub/blob/f170a45047b6a90049ad4ea54c5c368df7f63ba0/.specify/memory/constitution.md)
including all five principles, technical boundaries and governance procedure.

## B. Exchange boundary ratified

The owner ratified the [proposal](proposal.md), [design](design.md),
[routing requirements](specs/exchange-routing/spec.md),
[compatibility requirements](specs/ehr2-compatibility/spec.md) and
[billing profile](../../../contracts/v1/README.md). This covers the standalone
Rust service, Frappe administration, PostgreSQL durability, source and practice
ownership, independent channel pins, versioned notifications, receipts and
fail-closed authorization. The [001 handoff](../../../specs/001-exchange-foundation/spec.md)
qualifies the offline subset only.

## C. One-time retrospective exception accepted

Brett Heap accepts the existing implementation and its recorded 57 passing
tests as the Phase 1 offline baseline. The exception covers only the missing
original governance sequence for the revisions above. It makes no claim that
prior ratification, test-first development, analysis or independent admission
occurred. All future features must satisfy the normal workflow.

## Disposition

Merge the governance backfill while retaining the code and native contract pins.
Keep the baseline open because the [deferred tasks](tasks.md) include unbuilt
runtime behavior. Prepare Phase 2 for review. This decision does not authorize
implementation of Phase 2, site access, real data, deployments, new grants,
OpenEMR connectivity or changes to the existing QA exchange.
