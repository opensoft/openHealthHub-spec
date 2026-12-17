# Monitoring and operator acceptance · 17 December 2026

Brett Heap [ratified 010–014](../verify-installed-peer-exchange/decision.md)
at `02478ded835257c09a38bc538a3daed4b964f216`. The [proposal](proposal.md),
[design](design.md), [OP1–OP4 and thirteen scenarios](specs/exchange-operations/spec.md),
[handoff](tasks.md) and [shared gates](../verify-installed-peer-exchange/gates.md)
matched that revision before feature selection. [013 admission](../rehearse-exchange-upgrades/decision.md)
and [all three predecessor merges](https://github.com/opensoft/openHealthHub/pull/14)
were verified before selection of [014](../../../specs/014-exchange-operations/spec.md).

The isolated synthetic package is the limit of Q1 B. Q2 A covers reuse
of the existing Linux checkout with exact restoration of 002 after each
run. Q3 A covers local reviews and private PRs after local validation.
[Q4 B and Q5 A](../verify-installed-peer-exchange/standing-directions.md)
require evidence for each reviewed head, conditional admission and ordered
verification. These decisions confer no independent site readiness, clinical
eligibility, deployment, public release, QA access or archive permission.

## T017 · 014 monitoring and operator acceptance

The [standing owner decision Q4 B](../verify-installed-peer-exchange/standing-directions.md) applies to the reviewed revisions below. This records conditional admission for the isolated synthetic profile.

| Component | Reviewed revision |
|---|---|
| [Specification 15](https://github.com/opensoft/openHealthHub-spec/pull/15) | `78c3d55a43d9579ad7b321724281640f56dab060` |
| [Code 13](https://github.com/opensoft/openHealthHub-code/pull/13) | `3232efc38559f6f63b06a54c36aa118a6d11ffc2` |
| [Assembly 15](https://github.com/opensoft/openHealthHub/pull/15) | `ddc37c65b3c253aa2c44d9385079ff5897cf5b7b` |

The [evidence](../../../specs/014-exchange-operations/evidence.md) and [coverage matrix](../../../specs/014-exchange-operations/matrix.md) identify the signed 0.14.0 package, its independently checked inputs, the 1,075 passing local checks, OP1–OP4 and all four installed fault rehearsals. Archive SHA-256 `5d4e4ffdd8ec0dab3b91dc242ab5b1ca6714ce043a1d6d0ed16591b67bae83a2` binds this decision to the tested bytes. All required hosted checks passed. No reported finding or open review thread remains on these changes. Q5 A covers only the documented optional limitations per revision.

Check all later records and pins on their exact revisions. Verify the specification merge, then the code merge. Pin both merges together and verify the private reads before merging the assembly. Recheck all three mains, the same signed candidate, the cumulative suites and exact restoration of 002.

This completes the ratified feature scope subject to those checks. The owner retains the separate readiness decision. There is no permission for a real site, clinical exchange, billing, QA changes, public release, deployment or OpenSpec archive. The 009 limits and the ineligibility of OpenEMR 8.6.0 remain in force.
