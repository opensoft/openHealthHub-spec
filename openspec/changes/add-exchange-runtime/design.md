# Phase 2 design for review

## Context

The [owner record](../define-exchange-baseline/owner-ratification.md) accepts
an offline baseline. Its [routing rules](../define-exchange-baseline/specs/exchange-routing/spec.md)
and [peer outcomes](../define-exchange-baseline/specs/ehr2-compatibility/spec.md)
apply throughout this change. Use the assembly's pins, including clinical-facts
2.0, patient-link 1.0 and the exact [mapping](../../../contracts/v1/openchart-mapping.json).
Keep the legacy clinical admission checkpoint closed.

## Goals / Non-Goals

- Prove a final, correction and withdrawal through a real Rust process and
  independent pilot receiver with the same decisions as a direct control.
- Demonstrate recovery after interrupted commits, revocation, a lost response
  and a stale restore. Verify denial as well as successful access.
- Exclude live sites, shared infrastructure, real data, OpenEMR, generic FHIR
  translation, automatic billing and performance or availability promises.

## Decisions

### 002 · Route authority before connectivity

Use distinct, short-lived test identities for each tenant and role, mutual
TLS on loopback and independently verified native messages. Validate issuer,
subject, audience, expiry, key generation and operation grants against a
dedicated test authority. Bind the authenticated service to the full route
and the verified link. The caller cannot supply an authority snapshot.
The authority and pause store run independently of Frappe. Recheck both at
ingress, dispatch, receipt, retry, read and immediately before release.
An unavailable, superseded, expired or unverifiable decision denies access
immediately. A cached allow decision could otherwise outlive a revocation.

Before the Frappe interface exists, use an isolated test authority with
distinct synthetic actors to exercise the same grant and pause rules.
Apply the data limits and teardown controls below from the first run.

Keep policy revision, key generation and recovery generation as internal
metadata. Changes invalidate outstanding decisions. Fence queued work until
it is revalidated against its original binding. A changed destination, link
or pin requires explicit reconciliation. Never reinterpret an old event.
Require both sides to opt in. A historical grant covers only a verified
withdrawal of previously published versions. Pause overrides every grant.

### 003 · Commit references and recover conservatively

Use PostgreSQL for one transaction across ingestion, delivery records and
outbox. The test source writes its reference and source event identity in its
own change transaction. Its after-commit worker and restart sweep reuse
those IDs. No network call holds a signing transaction open. An in-memory
queue would lose acknowledged work on restart.

Use one immutable source-event binding per tenant and source, with a unique
delivery per route and destination for that event. Record the distinct
message and delivery IDs, canonical event digest and complete route binding.
Enforce uniqueness in storage. Compare the immutable source portion across
destinations and the full v1 event within a delivery. Allow another destination
only under a separately verified route. Serialize per relationship and encounter.
Keep independent encounters moving while a gap is held.

Use bounded workers and expiring leases with monotonically increasing fencing
tokens. Only the current lease and recovery generation can commit progress.
Persist a receiver inbox, resulting hold or review instruction and receipt
atomically before replying. A timeout after possible receiver commit triggers
a scoped receipt lookup against that inbox. Replay only after verified absence,
using the original identity. Hold unknown or contradictory results. Apply
bounded backoff with a finite attempt budget, then operator review. A durable
receipt may resolve a hold only after verified reconciliation. Terminal success
cannot regress. This permits repeated transport without duplicate effects.

Restore into a paused instance with a fresh generation from outside the backup.
Invalidate outstanding leases and old credentials. Compare the source outbox,
hub ledger, receiver inbox and independent high-water records, including
revocations and consumed read IDs. Reconstruct missing rows only from matching
authenticated evidence. Block every route affected by incomplete or conflicting evidence.
An independent approval can reopen a reconciled route under current authority.
Never replay from a restored database alone.

### 004 · Preserve the peer decisions

Use the [profile endpoints](../../../contracts/v1/README.md) over HTTPS.
The adapter authenticates native input before projecting opaque references.
The receiver acknowledges a handling action independently of a successful
facts read. This avoids a circular dependency between receipt and read.
The sender remains the authority for signed finality. A fresh one-use request
fetches the exact authorized versions from the source. Recheck authorization,
lineage, withdrawal and recipient review revision before use. Stream the
minimum permitted response without disk caching or logging.

Compare separate direct and hub pairs by expected state transitions and
lineage, never by matching random IDs between runs. openPractice controls
review and holds. Submitted work only enters correction or void review. A
receipt, restart or restored review never grants clinical or billing authority.

### 005 · Limit administration and data

Use a small Frappe app calling a versioned Rust management API. Direct database
access would bypass the Rust authorization and audit boundary. A tenant editor
submits a digest-bound draft. A distinct tenant approver publishes or resumes
only the exact reviewed revision with both participant grants. Use atomic
expected-revision checks and append an audit event with each change. A scoped
operator can pause via Rust even during a Frappe outage and request a retry
of an eligible delivery. An auditor can read redacted outcomes only.
No administrative role confers clinical credentials.

Keep synthetic pointers, inboxes, one-use IDs and recovery evidence encrypted
within a single disposable run. Keep generated keys separate from backups.
Expire the entire run, including backups and credentials, at teardown or
24 hours from creation, whichever comes first. Enforce expiry independently
of the test process. Stop admission before expiry and retire its authority
so purged IDs cannot be reused. Use a new trust domain for each run.

Restrict retained audit output to time, run alias, role alias, policy revision,
operation, outcome and counts. No payloads, patient or business identifiers,
credentials, sensitive URLs or raw request bodies in logs, UI or exports.
Delete runtime audit and evidence exports within 30 days of creation.
Versioned project documents may record aggregate pass counts and commands
without runtime records. These limits apply only to synthetic tests.

## Risks / Trade-offs

| Risk | Response and proof |
| --- | --- |
| Authority outage stops work | Fail closed, test recovery and allow valid work during a Frappe-only outage. |
| A stale worker or restore repeats an effect | Fence commits, compare peer evidence and inject failures around transaction boundaries. |
| An incomplete predecessor chain hides a change | Hold the affected reviews and test a valid unrelated encounter concurrently. |
| Retention expires during investigation | Terminate the run, purge on schedule and reproduce with new synthetic fixtures. |

## Migration Plan

No site migration. Start with fresh namespaces for the control and pilot,
loopback-only listeners, blocked external egress and disabled routes. Verify
isolation before provisioning synthetic grants. Exercise faults and compare
results. On any mismatch, pause, stop the pilot, record redacted outcomes
and destroy disposable state. The existing pair needs no rollback action.
Any future site trial requires a separate proposal and decision.

## Open Questions

The owner must resolve [P2-1 through P2-4](proposal.md#decisions-requested)
against the review revision. Feature planning must specify the lease duration,
retry budget, injected failure points and clock controls before coding.
Real-site trust, retention, recovery targets and rollout remain out of scope.
