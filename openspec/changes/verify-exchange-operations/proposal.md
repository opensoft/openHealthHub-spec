# 014 · Monitoring and operator acceptance

**Proposed for ratification.** Follows [013](../rehearse-exchange-upgrades/proposal.md). The [shared gates](../verify-installed-peer-exchange/gates.md) apply.

## Why

Operators need to distinguish a healthy idle route from a stuck delivery,
lost authority or an unavailable observer. The assembled release needs an
independent rehearsal with evidence an owner can review.

## What Changes

- Provide bounded health indicators, aggregate metrics and local alerts with explicit thresholds and an independent observation path.
- Deliver operator runbooks for installation, routine checks, incident response, reconciliation, recovery, upgrades, reversal and disposal.
- Qualify the exact candidate from its bundle on clean hosts. Repeat all predecessor suites and record a release decision packet tied to the tested inputs and limitations.

## Capabilities

### New Capabilities

- `exchange-operations` — privacy-preserving monitoring and operator acceptance of a deployment-ready package.

### Modified Capabilities

None. Existing clinical, delivery, management and participant contracts remain in force.

## Impact

Add operational tooling and runbooks, a release evidence index and an
independent acceptance procedure. Include the [009 qualification limits](../add-participant-opt-in/decision.md)
and the [negative OpenEMR assessment](../assess-openemr-read-only/006-admission.md).
A successful rehearsal supports an owner readiness decision only.

One Spec Kit handoff to `spec/specs/014-exchange-operations` after approval and its predecessor gate.
Qualification stays inside disposable synthetic environments. No QA change, live access,
deployment, admission, merge or archive is authorized by this proposal.
