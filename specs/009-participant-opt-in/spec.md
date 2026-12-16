# Feature specification · Independent participant opt-in

**Feature branch** `009-participant-opt-in` · **Created** 2026-12-15 · **Status** [Synthetic qualification admitted](../../openspec/changes/add-participant-opt-in/decision.md#t017-admission)
**Input** [Owner decision](../../openspec/changes/add-participant-opt-in/decision.md)
on `0541cc0549bfbcc6c694eea64fd5dd61be0b8fa7` and [PI1–PI6](../../openspec/changes/add-participant-opt-in/specs/participant-opt-in/spec.md).

## User Scenarios & Testing

### User Story 1 - Review one assigned route (P1)

A source or destination participant needs to recognize the assigned side
and understand what a decision will do. This is the minimum safe interaction.

**Independent test** Start both sides in each of two tenants. Review, cancel
and try an action for a different participant. Compare all four assignments.

1. Given a disabled route, review shows both grants absent and no available decision.
2. Given a draft, the participant sees both decisions and the exact version. A different role or tenant cannot be selected.
3. Given a pending prompt, cancellation, session replacement, invalid input or exit leaves permission unchanged.

### User Story 2 - Agree to the reviewed draft (P1)

The two sides need to decide independently before a separate approver
can publish. One party must never commit the other's decision.

**Independent test** Grant in both orders, race two decisions, replace
a draft and compare the actual revision and both grants after each step.

1. Given one grant, the second side reviews again and grants. Nothing flows until approval of that revision.
2. Given simultaneous grants, one wins. The other must review and confirm again even when the digest matches.
3. Given a replacement draft, both prior grants disappear and an old decision cannot be applied.

### User Story 3 - Withdraw permission (P1)

Either side needs to stop future releases without waiting for the other
side or for the administration screen to recover.

**Independent test** Withdraw on a draft, during active delivery and
during pause. Observe release decisions, receiver effects and fresh approval.

1. Given active work, withdrawal immediately pauses the route. The next check blocks old authority. Earlier committed effects remain unique.
2. Given a draft or pause, withdrawal keeps that state. Regrant cannot resume a paused route.
3. Given concurrent approval and withdrawal, only one wins. A participant whose request lost sees no assurance of a stop.

### User Story 4 - Resolve uncertainty and end a session (P2)

Participants need accurate feedback after a disruption. An assessor needs
independent evidence without keeping sensitive session material.

**Independent test** Drop a reply after commit, obtain a fresh review,
expire authority, inspect redacted outcomes and interrupt a run.

1. Given a missing or inconsistent confirmation, show uncertainty, explain emergency pause and do not retry. A new review describes current state only.
2. Given a definitive denial, show refusal. Untrusted or late results cannot enable a decision.
3. Given expiry or exhaustion, no further changes succeed. Cleanup works even if the launcher is lost.

### Edge Cases

Exercise repeat input during dispatch, reused confirmation, invalid response
shape, conflicting versions, redraft, obsolete sessions and the last available
audit slot. A participant decision never substitutes for patient consent.

## Requirements

### Functional Requirements

- **FR-001** Bind each client exclusively to one run, side, tenant, service and route. Reject missing, swapped or expired assignments before disclosing state (PI1).
- **FR-002** Limit participants to review and changing their own grant. Deny alternate targets, credentials, clinical actions and administrative privileges. Preserve all seven administration actions without participant control (PI1).
- **FR-003** Show trusted aliases, side, state, both grants, full revision and digest or absence. Offer only a valid change with its consequence (PI2).
- **FR-004** Require a fresh, explicit, single-use confirmation for the exact reviewed action. Invalidate on interruption or replacement and prevent overlapping submissions (PI2).
- **FR-005** Require both grants and separate approval. Advance the revision once per accepted change with its audit event. Preserve the other grant and digest. Refuse stale changes and clear both grants on redraft (PI3).
- **FR-006** Pause atomically on active withdrawal. Preserve draft or pause otherwise. Require fresh independent approval to resume after regrant (PI4).
- **FR-007** Recheck permission before effects and release, including retry, withdrawal history and late reads. Preserve holds, identity, committed effects, reconciliation, patient links and consent checks (PI4).
- **FR-008** Distinguish confirmation, refusal, expiry and uncertainty. Discard unsafe results, require fresh review, prohibit automatic replay or redirection and explain urgent independent pause after unsuccessful withdrawal (PI5).
- **FR-009** Verify both tenants against independent policy, audit and receiver observations without exposing raw data or retaining transcripts (PI6).
- **FR-010** Enforce authority and recording limits. Remove session access on exit and prove cleanup and evidence expiry on normal and abandoned runs (PI6).

### Key Entities

A participant assignment fixes one side and route for the run. A review
is the current version and both sides' choices. One confirmation authorizes
one attempted transition. An audit outcome records a service decision.

## Success Criteria

### Measurable Outcomes

- **SC-001** Four assignments see exactly their own context. Zero foreign operations, credential disclosures or changes on cancellation.
- **SC-002** Both orders require two independent grants and publication. Exactly one same-revision grant wins. No stale decision survives replacement.
- **SC-003** Every active withdrawal pauses in the same revision. Zero subsequent old-authority releases, duplicate effects or automatic resumes.
- **SC-004** Zero false confirmations, unrequested replays or unsafe reviews across all refusal, expiry, malformed and lost-reply cases.
- **SC-005** Cover all sixteen scenarios. No service exceeds 240 seconds of authority or 64 decisions. No leaked marker or residual runtime. Remove runtime material at teardown or within 24 hours of creation, whichever comes first, and redacted exports within 30 days.

## Assumptions

Use only disposable synthetic assignments and existing authorities. Exclude
enrollment, clinical admission, live identity, site deployment and shared QA.
The [existing management contract](../005-exchange-administration/contracts/management.md)
and independent operator pause remain available.
