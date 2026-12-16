# Service recovery decision · 16 December 2026

[Owner ratification](../verify-installed-peer-exchange/decision.md) at
`02478ded835257c09a38bc538a3daed4b964f216` includes [the proposal](proposal.md),
[design](design.md), [all 13 scenarios](specs/exchange-recovery/spec.md),
[handoff](tasks.md) and [shared gates](../verify-installed-peer-exchange/gates.md).
Verified the packet ancestry and that these files were unchanged at 010 merge.

The [subsequent instructions](../verify-installed-peer-exchange/standing-directions.md)
apply after [010 admission](../verify-installed-peer-exchange/decision.md).
Q2 covers checkout reuse with exact restoration of 002. Q3 permits private
PRs following local validation and local review. Q4 B conditions admission
and sequential merge on the actual reviewed heads and all evidence. Q5 A
is limited to individually verified optional checks. Q6 covers the existing
010 adapter only. No changes to peer installations outside disposable tests,
QA, deployment or archive are authorized. See [011 evidence](../../../specs/011-exchange-recovery/evidence.md).

## T017 · 011 service recovery

The [standing Q4 B decision](../verify-installed-peer-exchange/standing-directions.md)
applies to the following reviewed heads on 16 December 2026. This record
applies the owner's previously granted conditional authority. It does
not represent a new owner signature or independent GitHub review.

| Repository | Reviewed head |
|---|---|
| [Specification 12](https://github.com/opensoft/openHealthHub-spec/pull/12) | `d661111d0f77f00297f16d27d3319e9bfc18a959` |
| [Code 10](https://github.com/opensoft/openHealthHub-code/pull/10) | `97eac77cc5a444122563cc2847138a3cba9c97db` |
| [Assembly 12](https://github.com/opensoft/openHealthHub/pull/12) | `dc0d905a8917671ffd7fc0e55e6c2d1d01218a59` |

**Admitted for isolated synthetic qualification.** The [Spec Kit evidence](../../../specs/011-exchange-recovery/evidence.md)
records 721 local checks, coverage of 13 scenarios, private installation
and removal, local reviews, passing required jobs, read-only component
access and matching digests. No findings or review threads remained
unresolved. Q5 covers each public-only Sourcery skip and the cancelled
code analysis with zero reported findings after investigation. The
code quality gate remains unverified. Specification and assembly
SonarCloud checks passed.

Only the synthetic route and its disposable lifetime were qualified.
Keep unproven outcomes held, existing clinical restrictions in force and
OpenEMR 8.6.0 ineligible. No QA, external site, upstream peer, billing,
deployment or archive action is authorized by this record.

Recheck admission and pin revisions against their actual heads before
using the separate merge authority. Merge specification then code.
Pin their verified merge commits together, revalidate and merge the
assembly. Check all three mains before 012 and restore the original
002 state exactly at the run boundary.
