# Feature specification for the offline exchange package

**Feature** `012-exchange-package` · **Created** 2026-12-16 · **Status** Specified
under the [owner decision](../../openspec/changes/package-exchange-runtime/decision.md).
[Proposal](../../openspec/changes/package-exchange-runtime/proposal.md) and
[PK1–PK4](../../openspec/changes/package-exchange-runtime/specs/exchange-package/spec.md)
govern all four stories.

## User scenarios and testing

### User Story 1 - Verify the release independently (Priority P1)

A release reviewer needs to reproduce the approved distribution and establish
who signed it before passing it to a separate installer.

**Independent test** · Compare two clean builds and inventory every member.
Change one artifact or verification input at a time. Record the reason
for rejection and compare the untouched target.

1. Given the same pinned inputs, when two builders work independently,
   then both the archive bytes and the release inventories match.
2. Given a substituted file, signature, signer, platform or dependency,
   when verification runs, then it rejects the affected category before
   installation without disclosing private material.
3. Given the release and its input list, when inspected without checkout
   access, then a reviewer can distinguish supplied components from required
   private inputs, identify license restrictions and confirm that no private
   source, credentials, patient records or test controls shipped.

### User Story 2 - Review an inert installation plan (Priority P1)

An operator needs to detect configuration errors without contacting any
destination or creating access.

**Independent test** · Inspect plans for separately provisioned operators,
replace each class of reference or value and compare durable inventories.

1. Given a supported configuration and distinct identities, when preflight
   succeeds, then it identifies the release and planned scope without
   exposing secrets. A new route has no grants or activation.
2. Given unknown, duplicated, missing, incompatible or excessive values,
   a shared role or a missing input, when the plan is submitted, then
   the entire operation fails before any change or destination contact.
3. Given a live address, shared store or external service, when preflight
   runs, then it refuses the unsafe target without connecting.

### User Story 3 - Operate two fresh installations (Priority P1)

An installation engineer needs to use the same verified distribution in
two empty environments with separate provisioned identities and storage.

**Independent test** · Install offline twice. Have the chart and practice
confirm the result independently for each approved synthetic exchange.

1. Given two empty targets, when installation completes, then both show
   the expected versions and migrations. Each requires its own current
   bilateral authorization and separate publication before delivery.
   Each approved notification reaches only the intended recipient once.
2. Given a missing or incompatible prerequisite, when setup is attempted,
   then the unmet dependency is reported without an alternate download,
   a fallback checkout or a running partial service.

### User Story 4 - Recover and remove an installation safely (Priority P1)

An operator needs predictable behavior after a repeated invocation, a
process interruption or a deliberate stop.

**Independent test** · Interrupt each durable stage separately and resume
or undo it. On a populated target compare ownership, receipt, original
authority limits and an independent sentinel across restart and removal.

1. Given an identical populated installation, when repeated, then existing
   state and authority remain unchanged. A different owner or release stops.
2. Given interrupted setup, when recovered or reversed, then partial state
   never serves traffic. Exactly one verified installation or clean target
   remains.
3. Given a committed delivery, when stopped and restarted, then the same
   evidence and original limits survive. Removal accounts for owned state
   and credentials and preserves unrelated data.

### Edge cases

Reject ambiguous archive members and references, stale or untrusted
evidence, damaged ownership records, missing state and expired authority.
An interrupted change cannot stand in for a successful completion.
A new configuration never unpauses a route or authorizes an historical read.

## Requirements

### Functional requirements

- **FR-001** Build a versioned release from explicit source, contract, platform, toolchain and dependency revisions with a complete component and license inventory.
- **FR-002** Require deterministic builds, detached signed evidence and an independent expected signer before trusting any content or acting on it.
- **FR-003** Supply the service, supervision, migrations, administration app, participant tools, scoped adapters, configuration and guide. Separate private prerequisites, sites, secrets, test controllers and clinical material.
- **FR-004** Validate the entire versioned configuration and role-specific references. Reject unrecognized, repeated, unresolved, invalid, incompatible or ambiguous inputs without side effects.
- **FR-005** Restrict installation to verified isolated targets. Preserve disabled initial state, participant grants, independent publication, pause, revocation and clinical boundaries.
- **FR-006** Install on clean offline targets using only verified components and declared prerequisites. Refuse missing inputs and report exact versions and schema.
- **FR-007** Prove independent installation state, distinct trust and an authorized end-to-end committed peer transaction on each target through the packaged service.
- **FR-008** Bind installation ownership to release, target and approved plan. Repeat identically without mutation and reject conflicting installations.
- **FR-009** Guard each durable transition against interruption. Permit safe resumption or reversal without allowing traffic during partial setup.
- **FR-010** Support inspection, stop, restart and scoped removal while preserving original safety bounds, prior commitments and unrelated resources.

### Key entities

A release inventory identifies every component and separately supplied input.
A signed attestation names the approved distribution. A plan binds one target
to identities and limits. An ownership record tracks installation progress.
The service ledger and independent witness retain committed work.

## Success criteria

- **SC-001** Two builds produce identical bytes and manifest digests. Every required component is present and every substitution is rejected.
- **SC-002** Zero unauthorized target writes, grants, contacts or disclosures for invalid plans. Zero active grants after valid setup.
- **SC-003** Two independent offline installations report matching release and schema with distinct state. Each approved path records one source acceptance, one recipient receipt and no billing effect.
- **SC-004** Repeat and restart cause zero duplicate resources or effects and no increase in remaining authority. Every interrupted stage has a verified recovery or clean reversal.
- **SC-005** Unrelated sentinel hashes and modes match at every boundary. Zero owned remnants after teardown, no recovery of secrets and no surviving redacted exports past 30 days.

## Assumptions

One supported Linux amd64 profile, isolated synthetic inputs only. Use the
[shared gates](../../openspec/changes/verify-installed-peer-exchange/gates.md),
[restart guarantees](../011-exchange-recovery/spec.md) and unchanged
[installed peer responsibilities](../010-installed-peer-exchange/spec.md).
Defer live deployments, registry publication, new contract versions,
platforms, upgrades and real credential provisioning.

## Clarifications

### Session 2026-12-16

- The [design](../../openspec/changes/package-exchange-runtime/design.md) calls for independent release trust. Verify the artifact before invoking packaged instructions. The signer and the installer have separate roles.
- The [standing directions](../../openspec/changes/verify-installed-peer-exchange/standing-directions.md) limit rehearsal to isolated installations. A configuration or install record supplies no patient authority or publication permission.
- Exact repetition refers to an already verified release and plan on the same target. Changes to an existing release belong to a separate reviewed transition. Retain the release identity for later rehearsal without retaining site state.
