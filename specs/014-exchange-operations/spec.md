# Feature specification for monitoring and operator acceptance

**Feature** `014-exchange-operations` · **Created** 2026-12-17 · **Status** Specified
under the [owner decision](../../openspec/changes/verify-exchange-operations/decision.md).
The [proposal](../../openspec/changes/verify-exchange-operations/proposal.md)
and [OP1–OP4](../../openspec/changes/verify-exchange-operations/specs/exchange-operations/spec.md)
define the following acceptance cases.

## User scenarios and testing

### User Story 1 - Tell what is working (Priority P1)

An on-call operator needs to see whether a service is alive, able to
process work, deliberately inactive or no longer observed.

**Independent test** · Compare an operator view with a separate observation
of the process, dependencies, route and elapsed time. Interrupt observation.

1. Given an idle, disabled or intentionally paused route, when its state is sampled, then it is distinct from a blocked dependency and no stall is raised.
2. Given a running process, when authority or storage becomes unavailable, then readiness is impaired and the affected work stops. The observer cannot restore permission or issue work.
3. Given two missing five-second samples, when the independent receiver checks the time, then the view is stale, work is unknown and loss of observation is reported.

### User Story 2 - Act on reliable, private alerts (Priority P1)

An incident responder needs a single actionable warning for each cause
and proof of recovery before it clears.

**Independent test** · Compare receiver observations with a separately
controlled clock, introduce faults, recover and inspect all outputs.

1. Given an authority, storage, cleanup or receipt fault, when the next sample arrives, then one incident opens per cause and repeat reports do not duplicate it.
2. Given eligible queued work without progress, when 30 seconds elapse, then the first sample at or after the boundary reports a stall. Earlier samples stay clear.
3. Given a verified recovery, when two consecutive healthy samples arrive, then only the second may clear the incident.
4. Given sensitive, foreign or malformed input, when an error occurs, then all operator outputs remain bounded and disclose no private marker, arbitrary text or foreign state.

### User Story 3 - Run the package without source access (Priority P1)

A separate release operator needs instructions that work on clean
installations and explain when to stop and whom to notify.

**Independent test** · Supply only the verified release, guide and declared
prerequisites. Have an independent party introduce an undisclosed fault
and compare native outcomes, release identities and disposal.

1. Given a clean target, when the operator follows the guide, then installation, configuration, participant opt-in, publication, ordinary exchange and separate authorized review succeed.
2. Given an unknown receipt, service or authority fault, when the operator inspects symptoms, then the diagnosis matches the cause, the operator pauses where necessary and reconciles or escalates. A separate observation confirms the effect count.
3. Given an approved change, when the operator upgrades, restores, reverses, resumes and disposes, then only the approved generation can serve and independent inventory confirms removal.
4. Given an instruction that needs undeclared files, clinical privilege or an unverified override, when the runner checks the procedure, then it records the gap without executing the unsafe action.

### User Story 4 - Decide what the evidence supports (Priority P1)

An owner needs to review what was actually demonstrated on the exact
release and distinguish that evidence from outstanding decisions.

**Independent test** · Verify the evidence against the rehearsed bytes,
repositories and results. Remove a required observation or change the guide.

1. Given a matching candidate, when the owner opens the decision packet, then each requirement traces to results with local, installed, hosted and controlled-fault scope, limitations and pending decisions identified.
2. Given different bytes, a skipped step or an unverified effect, when the record is checked, then the affected claim remains open. A passing fixture, earlier waiver or merge cannot close it.

### Edge cases

A recent process heartbeat cannot establish dependency availability.
Out-of-order, duplicate or missing samples cannot advance recovery.
Lost observations cannot disable emergency pause. Independent tenants
may have similar counts without sharing any evidence or authority.
An ambiguous receipt cannot cause another delivery. Missing cleanup
proof is a fault even if processing has stopped.

## Requirements

### Functional requirements

- **FR-001** Separate liveness, authority, storage, route state and observation age in a local read-only view.
- **FR-002** Preserve fresh authorization, separate roles and fail-closed behavior. Emergency pause remains independent of observation.
- **FR-003** Use a separate receiver and clock. Sample every five seconds and mark information stale on the second consecutive miss.
- **FR-004** Report bounded aggregate counts for authorized, held and uncertain work, rejected operations, expired leases and disposal. Exclude private values, unbounded labels, foreign scope and raw errors from every output.
- **FR-005** Open authority, storage, cleanup and receipt incidents at the next observation. Count only continuous eligible inactivity toward the 30-second stall.
- **FR-006** Maintain one open incident per cause. Require two consecutive verified healthy observations to close it.
- **FR-007** Include procedures for the full lifecycle. Each states role, prerequisites, command, expected state, stop condition, reversal and escalation. Reject unsafe or incomplete instructions before action.
- **FR-008** Rehearse from a verified bundle on clean targets. Use independent participant and review authority, hidden fault injection, independent diagnosis checks, native effect counts, change, recovery, reversal and verified disposal.
- **FR-009** Bind the candidate, guide, input versions, repositories and requirement-level observations to one readiness record. Distinguish local, hosted and installed evidence, external limitations, open decisions and absent proof.
- **FR-010** Requalify changed inputs and withhold affected claims on gaps. Preserve all prior contract, privacy, eligibility, retention and deployment limits.

### Key entities

A sample reports one installation's bounded observations. A receiver
tracks freshness and incident state. A procedure names a permitted
action and its verified outcome. A rehearsal ties the procedure and
candidate to independent observations. A readiness record relates
those observations to the owner's requirements and remaining decisions.

## Success criteria

- **SC-001** The view agrees with independent observation for every supported route and dependency state. After ten seconds without samples it reports unknown work. Zero monitoring operations can alter access or block pause.
- **SC-002** All immediate faults appear by the next sample. Stalls never precede 30 seconds. Each cause opens once and only the second consecutive verified healthy sample clears it.
- **SC-003** Across both tenants and all fault paths, zero sensitive markers, unauthorized effects, clinical rewrites, duplicate deliveries or billing changes occur.
- **SC-004** One independent clean rehearsal completes all required procedures with no source-tree access. Every injected cause matches the diagnosis, and final inventory shows zero surviving resources. All unsafe instructions stop before effect.
- **SC-005** All thirteen scenarios and all prior requirements have identifiable evidence. Every missing observation or mismatched input keeps its claim open. No status implies site acceptance or deployment.

## Assumptions and limits

Use the approved private synthetic installations and controlled clocks.
Real credentials, QA access, external telemetry, upstream edits, production
routing, public release and clinical eligibility changes are excluded.

## Clarifications

### Session 2026-12-17

The [design](../../openspec/changes/verify-exchange-operations/design.md)
explicitly permits a clean automation runner as the independent operator.
Exercise the fault categories separately without disclosing the cause to
that runner. A stale view cannot establish health or zero work. The
readiness record supports an owner decision only. No unresolved owner
choice changes scope or authority.
