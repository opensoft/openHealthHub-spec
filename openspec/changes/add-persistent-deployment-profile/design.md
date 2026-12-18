# Design · A persistent exchange with bounded authority

## Context

See [why this change is proposed](proposal.md) and [the nine planning directions](decision.md). The [existing policy](https://github.com/opensoft/openHealthHub-code/blob/8cd3c3b700ad2bc496fe96891e50054d26d25513/distribution/configuration.py#L12-L18) and [runtime](https://github.com/opensoft/openHealthHub-code/blob/8cd3c3b700ad2bc496fe96891e50054d26d25513/durable-delivery/src/bin/recovery/state.rs#L213-L265) retire an instance after 240 seconds or 64 decisions. The [014 guide](https://github.com/opensoft/openHealthHub-code/blob/8cd3c3b700ad2bc496fe96891e50054d26d25513/operations/operator.md) ends in disposal. Removing the timers, recycling the process to reset its allowance or keeping its signing identity would invalidate the evidence.

The [constitution 1.0.0](https://github.com/opensoft/openHealthHub/blob/c6abfae00ff7b2dd02d192498c7df4a2bb533a54/.specify/memory/constitution.md) requires explicit authority and isolation, independent clinical ownership, exact version checks, safe delivery and evidence before advancement. This design keeps those principles. The proposed distinction between a persistent supervisor and its short-lived service instances applies only to 015. The original [Phase 2 decisions](../add-exchange-runtime/owner-ratification.md), [common gates](../verify-installed-peer-exchange/gates.md) and all earlier qualifications keep their original meaning. If an admitted contract must change, stop for a new decision.

## Goals / Non-Goals

**Goals.** Qualify continuity of service across turnover, verifiable recovery and an operator's ability to stop delivery without the administration site. Give each future site a decision record that identifies missing evidence.

**Non-goals.** Provisioning a VM, enrolling a real party, issuing production trust, access to live records, shared QA, migration of a site, public listeners, AKS, multi-region failover, round-the-clock production service, performance guarantees, automatic billing and new source admission. No production data or secrets may enter qualification.

## Decisions

### PD1 · Separate target and qualification environment

Design for one dedicated Opensoft-managed private Linux amd64 VM in a region the site later approves. Run one active Rust sender under independent supervision. Keep dedicated PostgreSQL 15 state separate from the Frappe administration site and from each peer's own databases, caches, native outbox or inbox, credentials and lifecycle. Separate the pause authority, recovery witness and observation channel from the replaceable hub and its backup set. A shared site database could obscure a duplicate effect. A cluster would add election and cross-node recovery obligations outside this first target.

Use a new profile identifier, closed configuration and distinct signed inventory. Reject cross-loading between profiles. Qualification models the private connections using loopback, mutually authenticated endpoints, fixed origins and isolated private channels. Deny external IPv4 and IPv6, live destinations, shared storage, host mounts, published ports and arbitrary callbacks. Use generated identities, resource limits, isolated browsers and independent watchdogs. No production vault calls. Record target-specific networking, segmentation, patching, capacity, identity and placement evidence as missing until separately assessed.

Install one synthetic openChart and openPractice pair. Use separate peers, keys and ledgers as a direct comparison. Include foreign-scope attempts and repeat the inherited two-tenant isolation coverage. A control never receives a copy of the mediated workload for the same binding.

### PD2–PD3 · Separate installation, service and participant lifetimes

Model Opensoft's vault and issuer with isolated substitutes. Give the release signer an independent trust path and supply the expected digest and signer outside the package. Pin service, role, scope, audience, generation and expiry. Rotate by revoking the old identity and proving its rejection. Separate enrollment, release custody, operation and approval. A vault failure must never turn a prior decision into continuing authority.

A durable supervisor owns no right to send. A newly provisioned deployment starts disabled. A bounded service instance receives at most 240 seconds and 64 decisions. Keep its original start and count across restarts. For planned turnover, stop new work on the outgoing instance, checkpoint or hold in-flight items, fence its writer generation, and admit a successor only after the independent authority issues a new decision for the exact current binding. Retire on the first bound. Persist the chain of generations, revocations, consumed requests, budgets and outstanding effects independently of the instance. Reject simultaneous writers. A restart, timeout or restored snapshot cannot create a successor or reset a counter.

A successor can serve an uninterrupted, still-published route only inside a currently authorized window and after verifying every dependency again. It cannot publish, grant, renew consent or resume a pause. A lapse, uncertain handback, changed binding, missing witness or failed verification requires a hold. Use the [management roles](../../../specs/005-exchange-administration/contracts/management.md) and [participant separation](../../../specs/009-participant-opt-in/contracts/participant.md). Only the source and destination grant their own participation. Only an independent approver publishes or resumes. The operator can always request pause directly. Expired delivery authority cannot prevent fencing. No offline grace.

### PD4 · One real effect for one authorized notification

Retain the [installed contract](../../../specs/010-installed-peer-exchange/contracts/installed.md), [pinned inputs](../../../contracts/upstreams.lock.json) and [mapping](../../../contracts/v1/openchart-mapping.json). Validate clinical facts 2.0 and patient link 1.0 independently. Clinical 1.0 stays retired. Check current tenant, issuer, source, destination, purpose, link, permission, versions, nonce, approvals and generation at the relevant operation and immediately before an effect or release.

Commit opaque references and immutable event, message and delivery identities. Count attempts, native effects and settled receipts separately. A lost reply requires an authorized read-only lookup of the original committed result and authenticated native proof. The 010 exception is confined to its approved exercise. With no approved lookup, remain held. Never invent evidence, modify peer records or resend on uncertainty. Respect the [delivery budget](../../../specs/003-durable-delivery/contracts/delivery.md) and original identity on an explicitly authorized retry after independently established absence.

A receipt cannot authorize a facts read. Require a new scoped request and current patient consent, confirm exact lineage and finality and recheck before releasing facts transiently to the practice. The chart owns assertions. The practice owns review, holds, release and submitted history. The hub creates no diagnosis, charge or claim. Refuse rebinding and retain irreversible retirement. Historical withdrawal requires a distinct grant for the exact previously published identity. Pause overrides it.

### PD5 · Measure a day without retaining a day of disposable state

The proposed minimum workload uses one uninterrupted 86,400-second run measured by an independent monotonic clock. Use three consecutive eight-hour synthetic windows, each with fresh authorization and an independently recorded end. Staff at least one full attended window. The other two may use independently controlled synthetic role holders. They confer no unattended site rights. The service remains observable across handoffs. The control path uses separate events.

Require at least one new mediated commitment, verified receipt and distinct authorized practice read per five-minute interval throughout the run. This gives 288 independently verified sequences. Track maximum latency, backlog, resource use, saturation and capacity refusals. A faster clock, idle-only run, combined shorter runs, a monitoring gap that hides an interval or an unexplained restart invalidates the result. Measure deliberate interruptions in separate drills. No site throughput promise follows.

Use fresh synthetic data sets within the same running installation. Before the earliest expiry, close the outgoing set, settle and compare every effect, verify the handoff, destroy its data, credentials and backups and prove old inputs are unusable. Start the next set under a distinct trust domain. Keep only sanitized aggregate counts and timing across sets. Keep durable fencing and reconciliation evidence for each active set until verified closure. Never rely on reusing expired records. Test durable reopen and stale recovery within a set. Independently verify the lifetime of every copy, including setup time. A single day-long ledger would exceed the existing limit once setup and removal are counted.

### PD6–PD7 · Observe independently and recover paused

Keep the [014 monitoring contract](../../../specs/014-exchange-operations/contracts/operations.md). The read-only receiver checks process, dependent services, route, progress, age and disposal on its own clock. Test an isolated alert destination, acknowledgement, deduplication and escalation to a backup responder. Do not give the monitor control authority. Verify pause independently of Frappe. Lack of pause acknowledgement calls for external fencing.

Start the recovery clock at the first independent observation of failure. Include detection handoff, operator response, restoration, reconciliation and verification. Stop only when an independent observer proves the restored service is paused, the previous writer is fenced, state and authority checks are usable and all effects match. A running process or an empty queue proves neither safety nor recovery. End-to-end time must be at most 3,600 seconds. Contradictory evidence must remain held even after a missed target.

Follow [recovery](../recover-exchange-service/design.md) and [coordinated return](../../../specs/013-exchange-upgrades/contracts/upgrade.md). Preserve a sealed checkpoint and external monotonic witness. Reconcile the source outbox, hub ledger, practice inbox, receipts, consumed reads and later revocations. Invalidate stale workers. Never restore one database as a routing decision. Require separate resume approval. A proposed return to direct delivery requires the same drain, fence, comparison and explicit single-sender handback. No automatic fallback. Exclude the 0.14.0 rehearsal from persistent rollback targets.

### PD8–PD9 · Separate qualification from site acceptance

Map data classes to the participating sites' approved policies. For each, record purpose, owner, allowed storage, policy reference and version, applicable scope, clock start, deletion and verification including backups and exceptions. Include in-flight facts, operational references, receipt and replay records, peer-owned history, audit, trust material, recovery records and exports. Record prohibited storage explicitly. Test with synthetic policy examples. Do not assume a real schedule. An absent, incompatible or expired policy blocks the affected site. The hub never stores clinical facts. Delete every disposable item at teardown or within 24 hours of creation, whichever comes first. Limit redacted aggregate exports to 30 days.

Use a fresh review against the exact candidate. Verify hosted results, disclose skipped classes and pursue SonarCloud diagnostics. Require an independently executed assessment with documented scope, equivalent coverage, results, gaps and separate explicit approval for an unavailable optional check. A provider cancellation with zero annotations is inconclusive. Resolve reported issues and independent security findings before advancement. No inherited waiver.

## Risks / Trade-offs

- **Turnover could disguise authority extension.** Audit issuance and expiry independently and deny a successor after loss of authority. Exercise the time and count boundaries separately.
- **A single VM can fail completely.** Keep witness and trust outside its restore set. Demonstrate recovery on a clean equivalent synthetic target. Multi-host availability is unproven.
- **A test could hide discarded obligations.** Fail qualification on unresolved turnover. Preserve a sanitized incident marker, enforce disposal deadlines even on failure and never count disposal as settlement.
- **A site could mistake a rehearsal result for permission.** Separate synthetic evidence, site gaps, installation approval and route authority in every record.

## Migration Plan

Preserve the original approvals and existing direct route. After separate authorization, qualify the new candidate only in a clean isolated environment. Verify cold start, failed and successful upgrades, rollback to a compatible verified generation or safe shutdown, stale-state rejection and independent removal. No in-place conversion of 0.14.0 is proposed.

Future installation needs the approved artifact, named target, region, change window, parties, custodians, independent review, policies and reversal plan. It begins disabled. Activation needs a separate site decision, verified grants, current link and consent, independent publication, monitored window and a proven stop path. The window closes to a fenced state. A change in target, scope, keys, binary or guide reopens the affected evidence. No site selection or cutover is requested here.
