# Distribution decision · 16 December 2026

Brett Heap's [ratification](../verify-installed-peer-exchange/decision.md) at
`02478ded835257c09a38bc538a3daed4b964f216` covers this [proposal](proposal.md),
[design](design.md), [PK1–PK4 and all 11 scenarios](specs/exchange-package/spec.md),
[handoff](tasks.md) and [gates](../verify-installed-peer-exchange/gates.md).
Verified those inputs and [011 admission](../recover-exchange-service/decision.md)
before selecting [012](../../../specs/012-exchange-package/spec.md).

The deployment-ready package is qualified only in disposable synthetic
environments. Q2 A permits reuse with exact 002 restoration. Q3 A permits
private publication after local validation, with local reviews only.
[Q4 B and Q5 A](../verify-installed-peer-exchange/standing-directions.md)
require evidence against actual reviewed heads before conditional admission
and ordered merge. They preserve all required checks and independent approvals.
Q6 remains limited to 010 receipt confirmation. Keep QA, live sites, public
distribution, peer repositories, deployment and archive untouched.

## T017 · 012 offline distribution

[Q4 B](../verify-installed-peer-exchange/standing-directions.md) applies
to these reviewed revisions under the recorded conditions. This entry
records the existing owner decision without creating a new signature.

| Component | Reviewed revision |
|---|---|
| [Specification 13](https://github.com/opensoft/openHealthHub-spec/pull/13) | `b37701eecbf2b6f4c0cc0596c8201a4d3025e092` |
| [Code 11](https://github.com/opensoft/openHealthHub-code/pull/11) | `e484df1a202ad7ab2b8f1acee78af8686518f116` |
| [Assembly 13](https://github.com/opensoft/openHealthHub/pull/13) | `84abe8a291eed16d68e164108c270c78507eab43` |

**Admitted for the isolated synthetic profile only.** The
[qualification record](../../../specs/012-exchange-package/evidence.md)
accounts for all 835 checks, a clean local review and all required
hosted checks. Q5 A covers only the documented optional limitations on
the identified revisions. Public distribution, upstream peers, QA,
deployment, clinical eligibility and archive remain outside this decision.

Recheck each subsequent evidence or pin revision on its actual head.
Merge specification then code. Verify and pin both component merges
together before the assembly merge. Verify all three mains and restore
the exact checkout of 002 before advancing to 013.
