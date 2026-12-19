# Feature specification · Persistent deployment profile

**Feature branch** `015-persistent-deployment-profile` · **Created** 2026-12-17 · **Status** [Archived after synthetic admission](admission.md)

**Input** [Ratified 015 scope](../../openspec/changes/archive/2026-12-19-add-persistent-deployment-profile/proposal.md), [owner decisions](../../openspec/changes/archive/2026-12-19-add-persistent-deployment-profile/decision.md) and [37 acceptance scenarios](../../openspec/changes/archive/2026-12-19-add-persistent-deployment-profile/specs/persistent-deployment-profile/spec.md). Only isolated synthetic qualification is in scope.

## Clarifications

### 18 December 2026 · Automated qualification

The [ratified amendment](../../openspec/changes/archive/2026-12-19-amend-015-synthetic-qualification/decision.md) governs US3 and related response evidence. Use one real minute per modeled hour for display only. Five-second sampling, 30-second stalls, expiry, 240-second and 64-decision writer bounds, 3,600-second recovery and all disposal limits retain real units. Authority expires at the earliest applicable cutoff. Use no enrollment, human interaction, scheduling or live signature. The following original clarification is historical where superseded.


### Session 2026-12-17

The [ratified design](../../openspec/changes/archive/2026-12-19-add-persistent-deployment-profile/design.md) supplies the distinctions needed for planning. Turnover can preserve a continuously measured installation. It cannot reset an instance or extend an expired grant. A service restart in a recovery drill is separate from endurance. The timed endpoint is verified pause. A receipt authorizes no read. Only a separately approved site could authorize live use. No new owner choice was needed.

## User Scenarios & Testing

### User Story 1 - Establish a trusted, disabled installation (Priority: P1)

A custodian and installer need to recognize the intended release, keep each party separate and refuse an unsafe target before granting access. This is the first boundary an operator can verify independently.

**Independent test** Compare an approved private inventory with a substituted release, a shared control and a changed role assignment.

1. **Given** a clean target and independent approvals, **when** the installation is verified, **then** no traffic is admitted and the direct control is separate.
2. **Given** invalid provenance, an unsafe destination or shared resources, **when** verification is attempted, **then** no installation or grant occurs.
3. **Given** rotation or conflicting duties, **when** a credential is presented, **then** only the current identity can act within its role and no authority is extended.

### User Story 2 - Continue exchange without extending permission (Priority: P1)

Both participants need one authorized effect and a separate fresh review even as a sender retires. Continued service cannot depend on reusing a past decision.

**Independent test** Use a scoped chart notification, an independent practice and a direct comparison. Retire a sender, lose a reply and revoke a grant during a pending action.

1. **Given** an approved path, **when** the active instance reaches either limit, **then** it retires permanently and only a freshly authorized, exclusive successor can act.
2. **Given** a lost reply, **when** original committed evidence is uncertain, **then** hold without resend or fallback. A separate read requires fresh permission even after confirmed receipt.
3. **Given** a changed link or revocation, **when** work arrives, **then** refuse rebinding. Only separately approved historical withdrawal for an exact previously published identity can proceed while unpaused.

### User Story 3 - Verify automated operation through shift changes (Priority: P2)

Operators need repeatable evidence that a synthetic installation preserves authority, native outcomes and disposal through automated handoffs. Site attendance is a separate decision.

**Independent test** Require a zero-credit feasibility trial, then inspect the independently timed simulation and reject shortened, missing, overlapping or held outcomes and any substitution for site evidence.

1. **Given** one installation, **when** three consecutive 480-second synthetic windows complete, **then** each of 288 real five-second intervals proves distinct authorized native work, receipt, fresh read and disjoint comparison.
2. **Given** lost control, a gap or expired trust, **when** the path is evaluated, **then** deny, fence and invalidate the run.
3. **Given** turnover or an abandoned run, **when** the earliest deadline arrives, **then** independently confirm disposal. Missing obligations remain qualification failures.

### User Story 4 - Stop and recover safely (Priority: P2)

An operator and backup responder need trustworthy alerts and an independently observed safe stopping point even when administration is unavailable.

**Independent test** Remove observation, interrupt storage, lose a receipt and recover onto a clean target. Compare elapsed time and original authority and effect histories.

1. **Given** a missing observation or stalled eligible work, **when** the threshold is reached, **then** raise a bounded incident without inferring zero work or permission.
2. **Given** loss of the primary responder, **when** a stop is needed, **then** confirm pause independently or fence externally and escalate.
3. **Given** a failed upgrade or outage, **when** recovery finishes, **then** prove the correct generation is paused, exactly reconciled and unable to resume without distinct approval.

### User Story 5 - Decide from complete evidence (Priority: P3)

A sponsor and independent reviewers need to distinguish the qualified release from site readiness. Any missing proof must stay visible.

**Independent test** Substitute a guide, skip a provider result and omit one site's retention approval. Inspect the resulting disposition.

1. **Given** an exact candidate, **when** reviewing evidence, **then** show tested inputs, failures, coverage, risks and residual site prerequisites separately.
2. **Given** successful synthetic qualification, **when** installation or activation authority is missing, **then** neither follows from that success.

### Edge Cases

Expired or stale identities, parallel writers, withdrawal during pause, foreign consent, retired sources, delayed acknowledgements, clipped intervals, missed observations, interrupted handback, restored expired backups and provider cancellations must all fail safely. A blocked binding must not disturb unrelated direct work.

## Requirements

### Functional Requirements

- **FR-001** Verify the independent release and guide, dedicated private target, closed profile, approved trust and disjoint control before mutation. Start disabled and preserve 0.14.0.
- **FR-002** Separate custody, signing, installation, participant, publication, operational and observation rights. Reject stale, foreign, rotated and self-approved authority immediately.
- **FR-003** Enforce 240 seconds and 64 decisions per instance across restarts. Require a fresh independent successor grant, original obligations and exclusive ownership. Never reopen a retired instance.
- **FR-004** Recheck both opt-ins, binding, current link and scope before every effect. Require an independent publisher and resume decision. Pause overrides every grant.
- **FR-005** Preserve reference identity and order. Settle only against exact native evidence. Permit bounded explicit retry only after proven absence. Keep contradictory outcomes held.
- **FR-006** Require separate fresh review authority, consent, lineage, finality and versions. Reject retired sources, reuse and rebinding. The chart owns assertions. Only the practice reviews, holds and releases work.
- **FR-007** Require the installed timing trial and one uninterrupted automated simulation with three independent synthetic operators, fresh decisions and distinct turnover. Detect every missed sample or native outcome. Report actual timing, load, capacity and disposal separately from modeled time.
- **FR-008** Alert on lost dependencies, stale observation, stalled work and failed cleanup. Verify independent acknowledgement, backup escalation and emergency stop.
- **FR-009** Require a timed return to a usable, reconciled paused state, verified previous-sender exclusion and separately authorized single-path handback.
- **FR-010** Track every data class against approved schedules. Prove original destruction deadlines despite restore or abandonment. Exclude facts from hub storage and private content from reports.
- **FR-011** Bind all reviews, exact inputs, actual effects and evidence gaps to the candidate. Require separate approval of equivalent independent assessment only for unavailable optional checks.
- **FR-012** Distinguish qualification, site acceptance, disabled installation and route authority. Preserve QA and exclude all live access, billing actions, submission changes and automatic release.

### Key Entities

- **Installation and window** identify the release, permitted binding, current roles, real deadlines, synthetic window and observed authority. Site attendance remains separate.
- **Instance and handoff** tie each bounded authority to the latest generation, outstanding work and retirement evidence.
- **Delivery and review** bind a notification to a committed effect and a distinct, single-use read.
- **Evidence and policy** tie independent observations, retention obligations and decisions to the exact candidate.

## Success Criteria

### Measurable Outcomes

- **SC-001** Zero admissions on startup and zero grants or durable changes on invalid setup. Reject every untrusted, substituted or conflicting identity in the approved scenarios.
- **SC-002** At most one active sender and one committed effect per delivery. Zero lost acknowledged effects after reconciliation, foreign effects, duplicate commitments or unauthorized disclosures.
- **SC-003** Require a 60-second zero-credit trial with 12 complete intervals, writer succession and handoffs at 20 and 40 seconds. Require 288 complete intervals and samples over 1,440 continuous real seconds, three independent automated windows, separate response scenarios and zero missed disposal deadlines.
- **SC-004** Detect loss on five-second sampling, unknown work after two misses and stalls at 30 seconds. Clear only after two healthy samples. Complete every qualifying recovery within 3,600 seconds of the first independent failure observation.
- **SC-005** All 37 scenarios have independent evidence or an explicit open status. Any open mandatory scenario, missing decision or unresolved finding blocks the corresponding acceptance. No live authorization follows.

## Assumptions

Use generated parties and synthetic substitutes only. No synthetic schedule, role or simulation can establish real retention policy, 24-hour endurance, human attendance, operator competence or site readiness. Require distinct review and site evidence.
