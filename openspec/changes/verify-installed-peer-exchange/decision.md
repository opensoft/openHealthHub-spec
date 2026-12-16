# Scope and authorizations · 15 December 2026

**Ratified for 010–014 on 2026-12-15.** This record transcribes the
owner's decisions in the project conversation. Feature admission is separate.

The [later owner directions](standing-directions.md) supersede the historical
merge hold below and specify the conditions for admission, optional checks
and scoped receipt confirmation. All other limits continue to apply.

## Owner ratification

Brett Heap ratified all five changes at local specification revision
`02478ded835257c09a38bc538a3daed4b964f216`. This covers the proposals,
designs, capability deltas, handoff tasks and [common gates](gates.md)
at that exact revision, including all 64 acceptance scenarios.

> A. I ratify 010–014 at 02478ded835257c09a38bc538a3daed4b964f216. Continue 010 under Q2 A and Q3 A. Follow Spec Kit, verify all entry gates before testing and write failing tests first. Restore 002 exactly. Keep QA unchanged. Do not merge.

Begin with [010](proposal.md). The other four handoffs await their
predecessor gates. The original draft labels describe the point at which
the packet was prepared. This entry records the subsequent determination.

## Decisions already given

> for Q3 = A

> Q1 = B, Q2 = A. Continue 010 and prepare the remaining OpenSpec proposals for my ratification. Restore 002 exactly after every run. Keep QA unchanged. Do not merge.

- **Q1 B.** The requested outcome is a deployment-ready package. Include
  installed synthetic peers, restart, reconciliation, rollback, reproducible
  setup, configuration, upgrades, monitoring and operator runbooks. Exercise
  them only in disposable environments. No deployment.
- **Q2 A.** For 010 and the follow-on work the owner ratifies, reuse the
  existing Linux checkout through the approved PowerShell launcher. This
  exception covers the separate-worktree rule only. Verify and restore 002
  exactly after every run. Keep local selections and credentials out of Git.
- **Q3 A.** After ratification, build and test locally, conduct local reviews,
  publish the three private PRs after local validation, update pins, check the
  hosted results and correct findings with failing tests first. No hosted
  Codex request. Admission, merge and archive remain separate. No earlier
  SonarCloud or Sourcery exception carries forward.

## Ratified scope

All five directories were ratified together. Each row hands off to one Spec Kit
feature. The [common gates](gates.md) apply to every row. Choosing the
package outcome does not by itself approve this decomposition.

| Order | Proposed change | Deliverable for review |
| --- | --- | --- |
| 010 | [Installed peer exchange](proposal.md) | Installed native control and hub paths with independent observations |
| 011 | [Restart and recovery](../recover-exchange-service/proposal.md) | Durable service restart, coordinated restore and single-sender reversal |
| 012 | [Distribution](../package-exchange-runtime/proposal.md) | Versioned package, offline installation and configuration |
| 013 | [Upgrade](../rehearse-exchange-upgrades/proposal.md) | Populated upgrade, interruption and rollback rehearsal |
| 014 | [Operations](../verify-exchange-operations/proposal.md) | Monitoring, operator runbooks and final independent rehearsal |

For each row review the proposal, design, capability delta and handoff gates.
Record the owner's actual disposition and exact revision separately after
the decision. Ratification permits starting with 010. Later work requires
its preceding feature's admission and verified merged bases. A material
change to a ratified boundary returns to the owner. No decision here
authorizes changing QA, modifying upstream repositories, live routing,
real patient information, billing effects, credential provisioning for a
site, a production release or deployment.

## Verified proposal bases after 009

| Repository | Main revision |
| --- | --- |
| [Assembly](https://github.com/opensoft/openHealthHub/commit/2a624f9e20f98ff1db9cba7479a0c410796a97aa) | `2a624f9e20f98ff1db9cba7479a0c410796a97aa` |
| [Specification](https://github.com/opensoft/openHealthHub-spec/commit/b9a187a7785e15a8e33c56b1a3ac0e47b5d7745d) | `b9a187a7785e15a8e33c56b1a3ac0e47b5d7745d` |
| [Code](https://github.com/opensoft/openHealthHub-code/commit/c7360ea2f78372cfdd7302b5afd83f277f16ec49) | `c7360ea2f78372cfdd7302b5afd83f277f16ec49` |

These bases identify the proposal inputs. Record actual entry and final
revisions per feature. The [009 admission](../add-participant-opt-in/decision.md)
is historical evidence for the predecessor only.

## T017 · 010 installed peer exchange

On 16 December 2026 the [standing decision Q4 B](standing-directions.md)
applies to the following reviewed 010 revisions. This records application
of the owner's conditional decision from the conversation. It does not
assign the owner a new signature or an independent GitHub review.

| Repository | Reviewed head |
|---|---|
| [Specification 11](https://github.com/opensoft/openHealthHub-spec/pull/11) | `fa0b3d5fc408410058a0cddf73d8bd239f7bf6f6` |
| [Code 9](https://github.com/opensoft/openHealthHub-code/pull/9) | `d73e5e3d8fbbfa47108338624bcc65bb7695b1a4` |
| [Assembly 11](https://github.com/opensoft/openHealthHub/pull/11) | `093f07798e595ee15b4e41fd49fe1097b72c08ff` |

**Disposition · admitted for isolated synthetic qualification.** The
[Spec Kit evidence](../../../specs/010-installed-peer-exchange/evidence.md)
records entry, red and passing assertions, 628 local checks, all 17
scenarios, independent removal, local panel review, passing hosted jobs
and private pin verification. No unresolved findings or review threads
remained on these heads. Q5 applies to their public-only Sourcery skips
and to the cancelled code analysis with zero reported findings. Both
retry requests returned HTTP 404. The code SonarCloud quality gate
remains unverified. Specification and assembly analysis passed.

The saved review and advisory check did not create a submitted billing
record. OpenEMR remains ineligible. Q6 is limited to read-only
confirmation of exact evidence on the installed synthetic practice.
A missing, contradictory or unproven result remains held. No site
deployment, real clinical exchange, billing action, QA change, archive
or change to an upstream peer follows from this decision.

Apply the separate Q4 merge authority only after rechecking the
evidence record and pins. Verify each merge against its reviewed tree.
Pin the verified component merges together and recheck the assembly
before its merge. Revalidate all three mains before starting 011.
Preserve and verify the original 002 state at each run boundary.
