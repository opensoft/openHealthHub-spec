# 015 · Persistent deployment profile

**Ratified as written · 17 December 2026.** The [decision record](decision.md) identifies the exact revision and remaining holds. The [014 admission](../../verify-exchange-operations/decision.md) covers the completed disposable rehearsal.

## Why

The signed 0.14.0 package proves that operators can install, observe, recover and remove a synthetic exchange. Its service retires after 240 seconds or 64 decisions, so it cannot establish that an attended site can operate for eight hours, recover safely or preserve consent across changes of authority.

## What Changes

- Define a separately identified, initially disabled profile for one dedicated Opensoft-managed private Linux amd64 VM in a site-approved region. Qualify it with synthetic identities and isolated peers only. Preserve the original package, limits, pins and direct path.
- Separate the lifetime of durable state from the authority to act. Keep short, bounded grants, explicit publication and independent resume. Require a fresh decision at each operation and effect, including after a restart or key rotation.
- Carry reference notifications from one synthetic openChart to openPractice pair. Verify native receipts and exercise a separately authorized fresh facts read for practice review. Compare with a disjoint direct control and prove foreign-scope denial.
- Model Opensoft vault and issuer custody, independent signing and participant-controlled grants. Map each data class to approved site schedules. Keep unknowns visible and block site use until resolved.
- Demonstrate the [ratified automated 015 simulation](../2026-12-19-amend-015-synthetic-qualification/decision.md) with three 480-second windows in 1,440 real seconds. Exercise automated response separately and require independently verified pause within 60 real minutes. Preserve the lifetime limits on each disposable ledger, key and backup.
- Deliver an evidence packet separating synthetic acceptance, open site prerequisites, installation and route activation. Seek verified SonarCloud results. An unavailable optional check requires separate approval of equivalent evidence.

## Capabilities

### New Capabilities

- `persistent-deployment-profile` — [operating limits and acceptance scenarios](specs/persistent-deployment-profile/spec.md) for a durable, single-sender exchange with expiring authority.

### Modified Capabilities

None. This is an additive profile. Keep existing contracts and 001–014 behavior unchanged. A conflict requiring changes to an admitted requirement must return for an explicit scope decision.

## Impact

Future work would affect Rust supervision, a dedicated PostgreSQL store, private transport, trust provisioning, the operator package and qualification records. Frappe administration stays separate. No new public endpoint, upstream change, clinical source, billing action or public distribution is proposed. OpenEMR 8.6.0 remains [ineligible](../../assess-openemr-read-only/006-admission.md).

The [design](design.md) and [handoff](tasks.md) cover [one Spec Kit feature](../../../../specs/015-persistent-deployment-profile/spec.md). The [subsequent decisions](decision.md) authorize isolated local work. Q8 conditions private publication on local qualification and Q11 conditions admission on verified results for the exact reviewed revisions. QA changes, real access, merge, archive, deployment and live routing remain on hold.
