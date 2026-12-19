# Owner review · Persistent deployment profile

**Ratified as written · 17 December 2026 · Implementation and deployment on hold**

Brett selected **All A** in the deployment readiness conversation and requested a proposal only. He explicitly held implementation and deployment, required unchanged QA and exact restoration of 002. This table records the meaning of those planning choices.

| Decision | Direction for the proposal | Ratified acceptance coverage |
|---|---|---|
| Q1 A | Prepare a local OpenSpec change for persistent operation. Qualify with synthetic inputs first. | PD1, PD9 |
| Q2 A | Target a dedicated Opensoft-managed private Linux amd64 VM in a site-approved region. | PD1 |
| Q3 A | Use one synthetic openChart and openPractice pair with a separate direct control. Nominate a real site later. | PD1, PD4 |
| Q4 A | Reference notifications, confirmed receipts and a separately authorized fresh facts read for practice review. | PD3, PD4 |
| Q5 A | Opensoft manages the vault and issuer. Use independent release signing. Each participant controls its grant. | PD2, PD3 |
| Q6 A | Eight-hour attended pilot target, 24-hour synthetic endurance and recovery to verified pause within 60 minutes. | PD5, PD6, PD7 |
| Q7 A | Map each class of data to approved participant schedules and flag gaps. | PD8 |
| Q8 A | Seek verified SonarCloud results. Only an unavailable optional check can be considered for independently assessed equivalent evidence with separate approval. | PD9 |
| Q9 A | Brett sponsors the effort. Opensoft coordinates operations. Each participant nominates its own decision makers. | PD9 |

## Owner ratification · 17 December 2026

Brett Heap ratified feature 015 as written at local openHealthHub-spec commit `2e8695839521ebf339e2dd815c9d4b54a6fbfaa3`, effective 17 December 2026. The following is a transcription of his decision in the project conversation.

> A. I ratify feature 015 as written at 2e8695839521ebf339e2dd815c9d4b54a6fbfaa3. Record my decision and rerun strict OpenSpec validation. Restore 002 exactly. Keep QA unchanged. Do not implement or deploy yet.

The decision covers the [proposal](proposal.md), [design](design.md), [PD1–PD9 and all 31 acceptance scenarios](specs/persistent-deployment-profile/spec.md), [governance handoff](tasks.md) and planning record at that exact revision. It approves the separate persistent profile and its acceptance criteria. It closes gate 1.1 only.

The scope includes a dedicated private Linux amd64 VM, a persistent supervisor with independently authorized service instances bounded by 240 seconds or 64 decisions, and synthetic qualification with verified turnover. The target is 24 continuous hours across three eight-hour windows, at least one attended, with a verified exchange and separate fresh read in each of 288 five-minute intervals. Recovery must reach independently verified pause within 60 minutes of the first independent failure observation. These are requirements for future qualification. No execution or passing result is recorded here.

**Separate holds** remain on Spec Kit execution, implementation, runtime tests, infrastructure or accounts, credentials, site contact, QA, access to real data, deployment, live routes, external publication, PRs, admission, merge and archive. No provider exception, existing worktree exception or receipt adapter approval is extended by this ratification. A future site decision must independently name the candidate, target, authorized parties, window and reversal conditions.

## Frozen reference

| Repository | Merged revision | Evidence |
|---|---|---|
| Assembly | [`c6abfae00ff7b2dd02d192498c7df4a2bb533a54`](https://github.com/opensoft/openHealthHub/blob/c6abfae00ff7b2dd02d192498c7df4a2bb533a54/README.md) | [Private pins and both digests](https://github.com/opensoft/openHealthHub/actions/runs/50172838095) |
| Specification | [`b5a253cdce06b813fb6ff5f4081872a52af9790e`](https://github.com/opensoft/openHealthHub-spec/blob/b5a253cdce06b813fb6ff5f4081872a52af9790e/openspec/changes/verify-exchange-operations/decision.md) | [Identical PR tree](https://github.com/opensoft/openHealthHub-spec/actions/runs/50170124288) |
| Code | [`8cd3c3b700ad2bc496fe96891e50054d26d25513`](https://github.com/opensoft/openHealthHub-code/blob/8cd3c3b700ad2bc496fe96891e50054d26d25513/README.md) | [Eight hosted jobs](https://github.com/opensoft/openHealthHub-code/actions/runs/50170892325) |

The [0.14.0 record](../../../../specs/014-exchange-operations/evidence.md) and [post-merge readback](https://github.com/opensoft/openHealthHub/pull/15) bind the original approval to source `3232efc38559f6f63b06a54c36aa118a6d11ffc2`, archive SHA-256 `5d4e4ffdd8ec0dab3b91dc242ab5b1ca6714ce043a1d6d0ed16591b67bae83a2` and guide SHA-256 `11852e6191c52d469284d33b3d391ad9b1844b8bc256c7653139cb9bf10d0c7d`. Preserve the signed 0.12.0 and 0.13.0 inputs and detached verification material. No rebuilding or re-signing under the previous approval.

The inherited record reports 1,075 distinct local checks without skips, 64 scenarios for 010–014 and [204 evidence references](../../../../specs/014-exchange-operations/matrix.md). The 001 mapping is retrospective. The installed negative assessment ran locally, outside the hosted offline subset. The 010 advisory exercise used no previously submitted claim. These results establish a regression baseline only.

## Remaining evidence

- [Code](https://github.com/opensoft/openHealthHub-code/runs/154718658781) and [assembly](https://github.com/opensoft/openHealthHub/runs/154725562582) main analyses cancelled with zero annotations. Both retry mechanisms returned HTTP 404. The [specification check](https://github.com/opensoft/openHealthHub-spec/runs/154718026610) passed with one aggregate issue, also counted on [009](https://github.com/opensoft/openHealthHub-spec/runs/153150810151). Identify the actual rule and file before disposition. No common cause is assumed. Sourcery's private-repository skips supplied no substantive review. Track inherited Node 20 warnings separately.
- Site selection, region, jurisdiction, host inventory, actual trust services, approved schedules, responders, release custodian, independent assessors, participant nominees and installation and route decisions are outstanding. Record gaps explicitly. An unknown site fact cannot be inferred from synthetic success.

## Local start authorized · 17 December 2026

Brett Heap subsequently gave the following instruction in the project conversation.

> Start 015 under the ratified OpenSpec and Spec Kit workflow. I approve Linux checkout reuse for 015 only. Verify all entry gates before testing and write failing tests first. Restore 002 exactly. Keep QA unchanged. Do not merge or deploy.

This releases the holds on the local Spec Kit handoff, gated tests and implementation for 015 only. The checkout exception covers only the existing Linux triad, with exact restoration of 002 after each run. All other holds in the ratification continue. Use synthetic substitutes only. No approval is inferred for a site, live credentials, external publication, PRs, merge, deployment or archive.

## Standing decisions for 015 only · 18 December 2026

Brett answered all thirteen questions with A in the linked project conversation. The original reply and choices were checked before recording them.

> All A. Send my decisions to the main chat and continue 015 through completion. Restore 002 exactly. Keep QA unchanged. Do not merge or deploy yet.

These instructions supersede the earlier holds only as specified below. The ratified capability and safety constraints remain unchanged.

| Decision | Authority and boundary |
|---|---|
| Q1 | Continue T007–T017 autonomously under the existing Linux checkout exception. Verify entry before suites. Observe failing assertions before every change, correct findings and repeat checks. Restore and verify the exact 002 state even on a blocked exit. |
| Q2 | Choose and document engineering details within the ratified design. Preserve prior releases, peer contracts and direct delivery. Material changes to scope or safety need a new owner decision. |
| Q3 | When supported receipt lookup is insufficient, a dedicated openHealthHub read-only adapter may inspect only the disposable synthetic practice's independent committed evidence. No upstream changes, database writes, invented receipts or automatic retries. Hold any unproven or contradictory outcome. |
| Q4 | Create, operate, rebuild and remove isolated synthetic resources, identities and observers. Diagnose problems within isolation. No shared service, workstation-wide, QA or cloud changes. |
| Q5 | Prepare and run a continuously measured synthetic day. Brett volunteered for one complete eight-hour window. Coordinate availability and start with him. Independently controlled synthetic roles may staff the other two. Require fresh actual approvals, attendance, verified turnover, 86,400 real seconds and every one of 288 intervals. No scheduling or attendance credit from this decision. |
| Q6 | Exercise controlled failures, termination, simulated host loss, storage interruption, observer loss, revocation, restore, failed upgrades, rollback and stale attempts only in disposable synthetic isolation. Keep disruptions outside endurance. |
| Q7 | Conduct comprehensive local specialist reviews and a separately executed independent security assessment using qualified reviewers and approved tools. No self-certification. Track gaps and correct findings test first. |
| Q8 | Only after local qualification, publish three private branches and ready-for-review PRs, coordinate both assembly pins in one commit, verify private access with existing approved read-only credentials, run hosted checks and repeat after changes. |
| Q9 | Use local review skills. Preserve the opt-out of automatic GitHub Codex requests. Do not post a hosted review request. |
| Q10 | Standing exception to approval timing only for unavailable optional analysis. Investigate and retry where possible, obtain independent equivalent assessment, record scope, coverage, results and gaps separately for each provider and revision, and require zero unresolved findings. Never count cancellation or skip as a pass. Hold on unproven equivalence. All mandatory checks, protections, scenarios and review threads still apply. |
| Q11 | Standing conditional admission replaces the wait for a later T017 decision only when all mandatory scenarios, checks, reviews, independent assessment and applicable hosted requirements pass and findings are resolved. Bind admission to exact final reviewed commits after verification and revalidation. Keep local, hosted, synthetic and site decisions separate. This entry does not admit any head. |
| Q12 | Preserve evidence, retry recoverable infrastructure failures, resume verified checkpoints and continue independent work. No machine or shared-service restart, WSL shutdown, added spend or uncertain clinical retries. A broken endurance run starts again from zero. |
| Q13 | The owner authorized communicating these decisions to the main project chat for execution. |

No merge, archive, real installation, activation, live participant access or deployment is authorized. QA stays unchanged.

## Synthetic qualification amendment · 18 December 2026

The [owner decision](../2026-12-19-amend-015-synthetic-qualification/decision.md) on `09949cb2ee0f32c92348c8d60dfc76ba7dcee091` governs the synthetic exercise and replaces the earlier synthetic duration and attendance provisions. The preceding entries preserve the historical decisions. Continue T010 only within the approved boundaries.
