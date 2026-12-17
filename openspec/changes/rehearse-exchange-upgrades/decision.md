# Upgrade and rollback decision · 16 December 2026

Brett Heap [ratified](../verify-installed-peer-exchange/decision.md) the
[proposal](proposal.md), [design](design.md), [UP1–UP4 and ten scenarios](specs/exchange-upgrades/spec.md),
[handoff](tasks.md) and [gates](../verify-installed-peer-exchange/gates.md)
at `02478ded835257c09a38bc538a3daed4b964f216`. Those inputs matched the
verified merged baseline before work began. [012 admission](../package-exchange-runtime/decision.md)
and [the three merge verifications](https://github.com/opensoft/openHealthHub/pull/13)
precede selection of [013](../../../specs/013-exchange-upgrades/spec.md).

Use Q2 A for checkout reuse and exact restoration, Q3 A for local review
and subsequent private PRs. Apply [Q4 B and Q5 A](../verify-installed-peer-exchange/standing-directions.md)
only after checking the actual revisions. Keep approvals for release,
recovery and resumption separate. No deployment, QA change, live inputs,
public release, peer edits, clinical eligibility change or archive.

## T017 · 013 upgrade and rollback

Under [Q4 B](../verify-installed-peer-exchange/standing-directions.md), the standing owner decision applies to the reviewed revisions below. This records conditional admission for the isolated synthetic profile only.

| Component | Reviewed revision |
|---|---|
| [Specification 14](https://github.com/opensoft/openHealthHub-spec/pull/14) | `63513f95332d37e4a4f52fee9f60692aeabc13d1` |
| [Code 12](https://github.com/opensoft/openHealthHub-code/pull/12) | `b946b8b5b9eacdf263d016069416a1805511f821` |
| [Assembly 14](https://github.com/opensoft/openHealthHub/pull/14) | `74881f96a65c867d0f77dd8b7c53cca93af36aea` |

[Local and hosted evidence](../../../specs/013-exchange-upgrades/evidence.md) covers 975 checks, UP1–UP4, both populated installations, interruption and both return paths. All required checks passed. Q5 A applies only to the documented optional limitations for each identified head. No reported finding or open review thread remains on these changes.

Verify subsequent evidence and pin revisions before merging. Merge specification, then code. Check both merged components and update the assembly to both in a single commit. Verify the assembly, all three mains, cumulative suites and exact restoration of 002 before selecting 014. All prior boundaries remain in force.
