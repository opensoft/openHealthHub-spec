# Design · Monitoring and operator acceptance

## Context

The [proposal](proposal.md) joins the [installation](../package-exchange-runtime/design.md),
[upgrade](../rehearse-exchange-upgrades/design.md) and [recovery](../recover-exchange-service/design.md)
evidence for one identifiable distribution. Process liveness alone cannot
show that a route is authorized, a receipt is settled or an alert was seen.

## Goals / Non-Goals

Demonstrate that an operator can install, observe, diagnose, hold, recover
and remove the release using its own documentation. Exclude a production
SLA, external telemetry service, live credentials, routing decisions and
any claim of clinical suitability from a green dashboard.

## Decisions

### Separate process, readiness and route state

Provide a local read-only operator view with separate liveness, dependency
readiness, disabled or paused state and last observation age. Report bounded
counters for authorized work, held work, receipt uncertainty, rejected
operations, expired leases and disposal status. Use finite labels and
numeric buckets. No payloads, route or patient identifiers, user-supplied
labels or unbounded error text. Keep the management audit allowlist intact.
Loss of telemetry cannot supply authority or prevent emergency pause.

### Exercise alerts with a controlled clock

For the rehearsal sample every five seconds. Signal unavailable authority,
missing storage, an unresolved receipt or a failed cleanup at the next
sample. Mark data stale after two missed samples. Signal a queued authorized
item with no progress for 30 seconds. Separate a legitimate idle or paused
route from a stall. Group repeated observations into one incident per cause.
Clear only after verified recovery and two consecutive healthy samples.
Use an independent local receiver and clock so the monitoring process cannot
certify its own failure or successful notification.

### Rehearse the delivered instructions

An independent operator or clean automation runner follows only the packaged
instructions and published interfaces. Use an independent observer to compare
reported health with the actual service, site and receiver state. The
operator must diagnose an undisclosed failure from observable symptoms.
A source-tree shortcut cannot qualify the release. Every procedure states
the required role, preconditions, command, expected state, stop condition,
reversal and escalation route. Keep examples synthetic.

Reconcile the assembly, specification and code README instructions with the
tested release. Link the pinned feature procedures and state the differences
between the offline checker, installed qualification and site acceptance.
Check the final links and commands against the release contents. Earlier
local documentation drafts are review inputs only.

## Risks / Trade-offs

- An observer can see stale success after a crash. Verify the missing-sample
  case and distinguish an unknown outcome from zero traffic.
- Documentation can drift after packaging. Bind the guide and rehearsal
  evidence to hashes. Rebuild and requalify the final artifact after a change.
- One green suite may hide absent installed tests. Report local, hosted,
  controlled fault and installed observations separately, including skips.

## Migration Plan

Start with clean disposable environments. Exercise the [operator cases](specs/exchange-operations/spec.md)
on the final candidate, including reversal to an earlier verified package.
Remove all scoped resources and record outstanding risks. Hand the evidence
to the owner for a readiness decision. No deployment follows automatically.
