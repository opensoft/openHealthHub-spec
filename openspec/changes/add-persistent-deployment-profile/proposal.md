# 015 · Persistent deployment profile

**Proposed for ratification · 17 December 2026.** Brett selected all nine A options for planning. The [decision record](decision.md) distinguishes that direction from approval of this revision. The [014 admission](../verify-exchange-operations/decision.md) covers the completed disposable rehearsal.

## Why

The signed 0.14.0 package proves that operators can install, observe, recover and remove a synthetic exchange. Its service retires after 240 seconds or 64 decisions, so it cannot establish that an attended site can operate for eight hours, recover safely or preserve consent across changes of authority.

## What Changes

- Define a separately identified, initially disabled profile for one dedicated Opensoft-managed private Linux amd64 VM in a site-approved region. Qualify it with synthetic identities and isolated peers only. Preserve the original package, limits, pins and direct path.
- Separate the lifetime of durable state from the authority to act. Keep short, bounded grants, explicit publication and independent resume. Require a fresh decision at each operation and effect, including after a restart or key rotation.
- Carry reference notifications from one synthetic openChart to openPractice pair. Verify native receipts and exercise a separately authorized fresh facts read for practice review. Compare with a disjoint direct control and prove foreign-scope denial.
- Model Opensoft vault and issuer custody, independent signing and participant-controlled grants. Map each data class to approved site schedules. Keep unknowns visible and block site use until resolved.
- Demonstrate an attended eight-hour window, a continuous 24-hour synthetic endurance run and recovery to independently verified pause within 60 minutes. Preserve the lifetime limits on each disposable ledger, key and backup.
- Deliver an evidence packet separating synthetic acceptance, open site prerequisites, installation and route activation. Seek verified SonarCloud results. An unavailable optional check requires separate approval of equivalent evidence.

## Capabilities

### New Capabilities

- `persistent-deployment-profile` — [operating limits and acceptance scenarios](specs/persistent-deployment-profile/spec.md) for a durable, single-sender exchange with expiring authority.

### Modified Capabilities

None. This is an additive profile. Keep existing contracts and 001–014 behavior unchanged. A conflict requiring changes to an admitted requirement must return for an explicit scope decision.

## Impact

Future work would affect Rust supervision, a dedicated PostgreSQL store, private transport, trust provisioning, the operator package and qualification records. Frappe administration stays separate. No new public endpoint, upstream change, clinical source, billing action or public distribution is proposed. OpenEMR 8.6.0 remains [ineligible](../assess-openemr-read-only/006-admission.md).

The [design](design.md) and [handoff](tasks.md) propose exactly one future Spec Kit feature at `spec/specs/015-persistent-deployment-profile`. Ratification would settle this scope only. Implementation, access, infrastructure provisioning, QA changes, publication, admission, merge, archive, deployment and live routing remain on hold.
