# Installed peer exchange

**Feature branch** `010-installed-peer-exchange` · **Created** 2026-12-15
**Status** Ratified scope, qualification pending
**Input** [Owner decision](../../openspec/changes/verify-installed-peer-exchange/decision.md)
and [17 scenarios](../../openspec/changes/verify-installed-peer-exchange/specs/installed-peer-exchange/spec.md)
at `02478ded835257c09a38bc538a3daed4b964f216`.

## Clarifications

### Session 2026-12-15

- **Q4** How does advancement work? The owner granted conditional admission and ordered merges for 010–014 subject to exact reviewed heads, complete required evidence, no open findings and verification of every main before advancing.
- **Q5** Which third-party limits can be recorded? Only a public-only Sourcery skip or zero-finding SonarCloud cancellation under the investigation, retry and clean review conditions in the [owner directions](../../openspec/changes/verify-installed-peer-exchange/standing-directions.md). Required checks cannot be waived.
- **Q6** What confirms a lost acknowledgement? A scoped, site-local read-only confirmation of the practice's exact committed outcome is permitted. Missing, contradictory or unproven evidence stays held.

## User Scenarios & Testing

### User Story 1 · Establish a relationship (P1)

An editor needs to connect an installed chart and practice without giving
either party control over the other. A practice must be able to decline.

**Why first** A working demonstration is meaningful only if it exercises
the intended parties and cannot use a pre-existing path.

**Independent test** Set up two synthetic relationships and an independent
direct comparison. Compare their decisions before any chart change.

1. **Given** verified independent installations, **when** the editor drafts a route and either participant declines, **then** neither delivery nor read is enabled.
2. **Given** both grants for the same revision, **when** the editor attempts to publish, **then** the route stays disabled until a different authorized approver publishes.
3. **Given** an incorrect contract, missing installation or shared ledger, **when** setup is checked, **then** qualification stops before either grant.

### User Story 2 · Account for one signed visit (P1)

The chart owner needs to distinguish accepted delivery from a queued change.
A practice reviewer needs exactly one record to consider even if an answer
is lost.

**Why now** An ambiguous response must not cause duplicate work.

**Independent test** Compare committed and rolled-back changes against
independent observations from both parties and the exchange.

1. **Given** a proposed final, **when** signing rolls back, **then** no notification or practice action follows.
2. **Given** a committed visit, **when** the exchange first acknowledges it, **then** delivery stays pending until practice acceptance is confirmed.
3. **Given** an interrupted response after practice acceptance, **when** the original identity is checked, **then** only the matching durable decision settles the event. A conflicting or unknown result stays held.
4. **Given** separate direct and exchange paths, **when** the exchange is unavailable, **then** only the independent direct example succeeds.

### User Story 3 · Review the current version (P1)

The practice reviewer needs the latest signed facts and an accurate history
of corrections before deciding whether a visit is ready for review.

**Why now** An earlier version or wrong relationship could mislead a reviewer.

**Independent test** Compare signed final and correction decisions using
separate identities and the same synthetic visit history on both paths.

1. **Given** a final and a valid correction, **when** the reviewer requests each version, **then** only the current authorized facts can be used. No automatic charge or submission occurs.
2. **Given** a missing predecessor, **when** the correction arrives, **then** review stays held for that encounter while another eligible encounter progresses.
3. **Given** an in-flight read, **when** authority or the verified link changes, **then** no late or previously used answer can be released.

### User Story 4 · Stop access and account for withdrawals (P1)

A participant must be able to stop use even when management is unavailable.
A practice must retain its earlier decisions when a chart is withdrawn.

**Why now** Withdrawal of permission and withdrawal of a clinical version
have different effects.

**Independent test** Race each side's revocation against work and independently
check pause, exact historical scope and unchanged prior submissions.

1. **Given** an active relationship, **when** either side revokes, **then** the route pauses in the same revision. Regrant alone cannot resume it.
2. **Given** lost ordinary link access, **when** a separately authorized historical withdrawal names only published versions on an enabled route, **then** only the pointer withdrawal is eligible. A pause also blocks this operation.
3. **Given** management is unavailable, **when** current authority remains independently verifiable, **then** eligible work can continue and an operator can pause directly. Loss of verification stops work.

### Edge Cases

A repeated identifier with different content, tenant, destination, purpose
or link cannot replace prior evidence. A successful display does not excuse
a missing receipt or extra effect. Loss of the observer, interrupted setup
and abandoned runs invalidate incomplete evidence and require disposal.

## Requirements

### Functional requirements

- **FR-001** Require installed, migrated, independently bound chart, practice and administration sites, two tenant relationships, distinct trust and stores and a separate direct comparison. Reject shared, simulated or unverified inputs before grants.
- **FR-002** Require the current draft, both independent participant decisions and publication by an authorized person other than the editor. Use the existing screen and separate participant clients.
- **FR-003** Refuse cross-binding access and prove that a disabled exchange cannot silently use direct delivery.
- **FR-004** Carry only committed references and preserve event, message, delivery and content identity through practice handling. Keep ingestion, delivery and review separate.
- **FR-005** Accept only exact verified practice acceptance. After a lost reply, allow scoped read-only confirmation at the practice. Never fabricate a receipt or retry automatically. Keep pending corrections, unresolved withdrawals and ambiguous or conflicting responses held.
- **FR-006** Require fresh authorized reads, exact versions, complete correction history and review by the practice. Keep facts at their owner and out of exchange storage.
- **FR-007** Recheck each operation at its effect. Deny release after any relevant change, loss of authority or pause. Preserve independent emergency pause during administration outages.
- **FR-008** Distinguish either participant's revocation from an exact, separately authorized historical withdrawal. Preserve prior submissions and require explicit approved resume.
- **FR-009** Independently verify source, exchange and practice state, including receipts and review decisions. Fail on substituted evidence, missing effects, disagreement or extra work.
- **FR-010** Confine synthetic work, redact evidence and remove all disposable material on success, failure, expiry or abandonment.

### Key entities

- A relationship binds one tenant, chart, practice, purpose, link and contract set to a reviewed route revision.
- A signed event identifies a final, correction or withdrawal and the exact version history it addresses.
- A delivery links one committed event to one destination. Receipt and review are independent decisions.
- A comparison uses distinct identities to observe equivalent outcomes without sharing state.

## Success Criteria

### Measurable outcomes

- **SC-001** Two tenant bindings and a separate control pass independent installation checks. Zero foreign effects, shared identities, grants on failed setup or direct fallbacks.
- **SC-002** Each accepted final produces one practice effect and one settled receipt even after response loss. A rolled-back signature produces zero. Unknown or conflicting outcomes settle none.
- **SC-003** Both paths agree on current and corrected outcomes. Zero unauthorized or stale disclosures, automatic releases, charges or changes to submitted work.
- **SC-004** Both participants can stop access. Zero effects after pause, unintended historical withdrawals or automatic resumes. An unrelated eligible encounter progresses.
- **SC-005** All 17 scenarios have independent results. Zero retained sensitive markers or orphaned resources. Destroy temporary state at teardown or by 24 hours, whichever is earlier. Expire redacted exports by day 30.

## Assumptions

Use generated data and independent disposable environments. Preserve all
earlier clinical restrictions and management bounds. No shared QA, live
access, enrollment, upstream edits or deployment. Restart recovery and
package operations remain subsequent features.
