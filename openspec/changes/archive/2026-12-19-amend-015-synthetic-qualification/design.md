## Context

This is a proposed amendment to feature 015, not a new feature. [The proposal](proposal.md) describes the requested change. The reference is the [ratified profile](../2026-12-19-add-persistent-deployment-profile/specs/persistent-deployment-profile/spec.md) at `2e8695839521ebf339e2dd815c9d4b54a6fbfaa3`. The working specification baseline is `621d011b5ee97b9dec56b787362886f5c945dc42`. The original capability exists under an open change. This companion delta is conditional on that base and must never be applied to a missing or different PD5.

### Record of the hold

On 18 December 2026 Brett stopped the attended attempts and requested a proposal. The later instruction for full automation supersedes the suggested 30–60 minute human exercise. The hold is effective even if the amendment is declined. No new assignments, witness prompts or shift bookings are pending.

The following bounded local observations preserve the disposition of the attempts. Each used assembly `2b5c552` and spec `621d011`. No secrets, human identities, signatures or reusable inputs are retained here.

| Local code revision | Proposed opening on 18 Dec UTC | Last verified result |
|---|---|---|
| `08facb5` | None | Isolated import stopped before enrollment |
| `fffa5f3` | 17:05:11 | Three enrollment signatures and 22 channels ready. Incomplete opening response after channel closure. Specific cause unknown. |
| `8eb1afb` | 17:13:17 | Same readiness. Bridge disconnected. Witness reported the page’s visibility or focus denial. |
| `86b73e1` | 17:20:19 | Same readiness after removal of keyboard focus checks. Opening timed out. The witness reported no visible prompt. Which response was missing remains unproven. |

No complete opening or first pulse, no admitted work and zero elapsed credit. No active authority was established that needed a writer handback. Each exit found no scoped targets. Subsequent inventory found no scoped workload, holder process, guardian, supervisor or active listener on the assigned ports. These observations provide no proof of fencing a running sender. Keep actual fencing drills separate. Apply the existing export lifetime to retained test evidence.

## Goals / Non-Goals

Demonstrate three independent changes of operating authority, including initial opening and two handoffs, with continuous native work on one synthetic installation. Measure actual elapsed costs. Exercise failure handling independently. Preserve a reproducible negative result when the candidate cannot meet the load. Exclude simulation of clinical success, waiver of review, production access and claims about human behavior or a full day of resource use.

## Decisions

### Exact scope of the requested substitution

| Existing commitment | Proposed effect on synthetic 015 only |
|---|---|
| [Planning Q6 A and standing Q5](../2026-12-19-add-persistent-deployment-profile/decision.md), [proposal](../2026-12-19-add-persistent-deployment-profile/proposal.md) and [design PD5](../2026-12-19-add-persistent-deployment-profile/design.md) | Supersede 24 real hours, three 28,800-second synthetic windows, named availability, one witnessed human shift and two simulated operators. Use 1,440 measured seconds and three separately authorized simulated operators. Preserve the future eight-hour attended site limit and real 60-minute recovery limit. |
| PD5 **Full day of measured work** and [OpenSpec 4.3](../2026-12-19-add-persistent-deployment-profile/tasks.md) | Keep 288 non-overlapping intervals and the native proof in each. Change 300 seconds to five real seconds. The 17,280 receiver samples in the current [runbook](../../../../specs/015-persistent-deployment-profile/quickstart.md) become 288 real samples with distinct terminal closure checks. |
| PD5 **No artificial endurance credit** | Permit exactly one declared 60× schedule mapping. Continue to reject fabricated measurements, accelerated service clocks, retries of uncertain effects, gaps, splicing and restarts. Only simulation credit is possible. |
| PD5 **Shift change or loss of attendance** | Independently verify simulated holder continuity, withdrawal, stop, expiry, retirement and fresh approvals. Remove the human presence channel, manual challenge, human key and operator browser from synthetic execution. Preserve immediate denial and fencing on control loss. |
| [Spec Kit US3, FR-007, SC-003 and assumptions](../../../../specs/015-persistent-deployment-profile/spec.md), [Window](../../../../specs/015-persistent-deployment-profile/data-model.md), [Close and qualify and Evidence boundaries](../../../../specs/015-persistent-deployment-profile/contracts/persistent.md) | After approval, replace real-day and human proofs for the simulation only. Distinguish the two clock domains throughout the plan, trace, checklists, quickstart, evidence, implementation and reports. Keep proof of every interval, capacity, disposal and authority change. |
| [T009–T012 and T013–T017](../../../../specs/015-persistent-deployment-profile/tasks.md), OpenSpec 4.4 and 4.5 | Reopen affected coverage and evidence, including negative eligibility and substitution checks. Add automated operator cases to the installed response drills. Prior PD6–PD8 evidence remains historical. Recheck on the new candidate. Do not mark any task complete from this amendment. |

PD1–PD4 and PD6–PD9, FR-008, FR-009, SC-002, SC-004, inherited 001–014 contracts and existing releases retain their meaning. No simulation decision authorizes a real grant or relaxes a real-site attendance rule.

### Schedule and measurement

An independent monotonic observer fixes origin after verified, disabled setup. Use integer elapsed offsets. For elapsed seconds `t` in the measured body, modeled seconds are `60 × t`. Each real minute represents one simulated hour. The model supplies labels and schedule boundaries only.

| Operator | Real seconds from origin | Modeled hours | One-based intervals |
|---|---|---|---|
| First synthetic holder | [0, 480) | [0, 8) | 1–96 |
| Second synthetic holder | [480, 960) | [8, 16) | 97–192 |
| Third synthetic holder | [960, 1440) | [16, 24) | 193–288 |

For zero-based index i, use the half-open real interval [5i, 5i + 5). Sample once per deadline on the independent five-second clock. Require the newly identified work to begin and complete within that same interval. The receiver sample and the verified business outcome are separate evidence. At the right boundary refuse late effects and never assign them to the next interval. Pre-stage only inert resources. Close, fence and verify outgoing work before activating any successor. Budget transitions inside the continuous schedule, with no stopped clock or overlap. Final authority ends at exactly 1,440 real seconds. Verify terminal closure and destruction before accepting any result. Report setup, measured body, final verification, disposal and separately timed drills individually and give actual total runtime. A longer overall validation job is expected.

Use independent UTC and suspend checks alongside the unchanged real clock. Keep all service limits, deadlines, validity, revocation, leases, retry budgets, backoff, monitoring, recovery and retention on their production clock domains. Never multiply those clocks or feed modeled timestamps into a verifier. Use the earliest applicable real deadline, including the 480-second shift cutoff. Clock reversal, suspension, observer loss, timing disagreement outside existing bounds or a missed deadline fails the run. Never infer 24 hours of aging.

### Feasibility and the cost of compression

The [measured preflights](../../../../specs/015-persistent-deployment-profile/evidence.md) recorded 71,443 and 66,138 ms for complete disposable sets in the latest pair. Another pair took 73,844 and 71,170 ms with 1,228 and 1,048 ms from admission to native confirmation. None establishes five-second end-to-end completion. Reinstalling a full set per interval would need over 13 times the available budget even at 66,138 ms. The offered load increases from one exchange every 300 seconds to one every five seconds.

Propose keeping the isolated peer services prepared and disabled until authorized, with fresh per-event identities and independent controls for every interval. Keep one reconciled ledger through planned bounded writer successions within a data set. Do not reinstall an entire peer stack for every event. Interval acceptance still needs independent native evidence. Account for copies from their earliest creation. At a set change require original reconciliation, destruction, stale rejection, isolated successor trust and independent removal evidence before any new set can act. Run normal, abandoned and oldest-copy turnover drills separately even if no lifetime expires in 24 minutes.

The prior path used six accepted decisions per exchange. At that rate a 64-decision writer fits at most ten whole exchanges absent additional costs. Each 96-interval shift would require at least ten writer generations if retired at shift end. Count actual usage including transition costs. Withhold work if remaining time or decisions cannot cover it. Independent successor authorization, checkpoint, old-generation rejection and one active writer remain mandatory.

**Feasibility gate.** Before any credited run, require a zero-credit installed timing trial on the exact candidate, topology and trust controls. For a short feasibility test, measure 12 consecutive five-second intervals in 60 real seconds. Exercise one bounded writer succession within a window and planned early handoffs at real seconds 20 and 40 under load. Give each test holder only a 20-second authorization from the outset. This tests transition cost, not full-window expiry. The credited run must still prove the exact 480- and 960-second boundaries. Do not move a deadline, force a clock, borrow a precomputed outcome or count a probe toward qualification. Report worst end-to-end latency and least margin including transitions. Require positive margin in every interval. If unachievable, hold and report the measured limiting stage for a new decision. No silent reduction of work or pooling with QA.

### Authority, drills and evidence

Three independent role holders decide anew at their assigned boundary. Bind single-use synthetic decisions to candidate, installation, run, role, window, subject, scope, challenge and real expiry. Separate participant keys, publication, operator, read-only receiver, backup, external stop and custody. The orchestrator cannot answer on behalf of a role. Refusing or losing a decision must change the outcome. Reject shared keys, replay, cross-window authority and substitution into real or historical evidence. Keep automated test signers incapable of independent acceptance. Use the [014 monitoring contract](../../../../specs/014-exchange-operations/contracts/operations.md) and the existing private channels. Do not mint a human presence assertion.

Exercise disruption scenarios outside the uninterrupted body against the same candidate. Measure incident, delivery, acknowledgement, escalation, pause, fence verification, reconciliation, verified recovery and closure separately. Distinguish the alert receiver from the stop authority. A recovery endpoint is verified usable pause. An alert acknowledgement, process restart or healthy sample supplies no authority to resume. The [delta](specs/persistent-deployment-profile/spec.md) defines the pass and fail criteria.

## Risks / Trade-offs

- Shorter execution loses long-duration drift, leak, expiry, fatigue and human response evidence. Report those gaps individually. A separate site decision would have to specify any real-duration or staffed exercise.
- Warm services reduce installation repetition. Retain separate full cold-start, rotation, restore, abandonment and teardown drills. Reject carryover of authority, identity or unresolved work.
- Burst load and frequent turnover may expose a hard throughput limit. A failed timing trial blocks the gate. Report measured synthetic throughput only.
- Simulation evidence could be mistaken for operational acceptance. Require distinct evidence types, explicit negative claims and an independent assessment of the same inputs.

## Migration Plan

Preserve the original decision and unresolved work. Record ratification only against the exact reviewed proposal. With separate implementation direction, reconcile the original unarchived PD5 and 015 Spec Kit artifacts before any test or implementation. Keep the predecessor and amendment traceable in order and do not archive partial work. If rejected or withdrawn, leave the prior criteria recorded and the hold in place. No system migration, automatic fallback to attended runs or live change follows.
