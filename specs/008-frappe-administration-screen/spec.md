# Feature specification · An administration screen for one assigned route

**Branch** `008-frappe-administration-screen` · **Created** 2026-12-15 · **Status** [Synthetic qualification admitted](../../openspec/changes/add-frappe-administration-screen/decision.md#t017-admission)

**Input** Brett Heap selected a Frappe administration screen verified through
synthetic browser sessions. See the [ratified scope](../../openspec/changes/add-frappe-administration-screen/decision.md)
and [UI1–UI6](../../openspec/changes/add-frappe-administration-screen/specs/frappe-administration-screen/spec.md).

## Clarifications

### Session 2026-12-15

The ratified scope resolves role separation, exact approval, interrupted
delivery and browser history. A refused or missing reply cannot establish
a successful mutation. A fresh review can confirm route state but cannot
establish a receiver effect. No new owner choice was required.

## User Scenarios & Testing

### User Story 1 · Sign in to the correct workspace (Priority P1)

An assigned user needs only the tools for their role. Reusing a device must
never expose the last user's work. This is the prerequisite for every action.

**Independent test** Sign in two synthetic tenants and check their roles, keyboard
navigation and sign-out, including a stale tab.

1. **Given** a current assignment, **when** a user signs in, **then** the screen shows only that role's controls and no selectable destination.
2. **Given** a disabled, expired, unassigned or signed-out account, **when** it requests protected information, **then** nothing is disclosed or dispatched and the next user sees a clean screen.

### User Story 2 · Prepare and approve a route (Priority P1)

An editor needs to prepare an inactive draft. An independent approver must
be able to tell exactly which change both parties authorized.

**Independent test** Prepare a draft, compare two reviews and race approvals.

1. **Given** a disabled route, **when** the editor drafts, **then** the review shows a new inactive revision with both grants unset.
2. **Given** both grants, **when** a distinct approver confirms the exact current review, **then** one publication takes effect. Cancellation, self-approval, stale details and missing grants cannot publish.

### User Story 3 · Stop and reconcile delivery (Priority P1)

An operator needs immediate pause and a bounded retry without overriding
a hold. Ambiguity must be visible to avoid repeating a committed action.

**Independent test** Start with an independently activated route, pause it,
recover from an outage and compare eligible and refused retry effects.

1. **Given** an active route, **when** paused inside or outside the screen, **then** releases stop and recovery leaves it paused until separately approved resume.
2. **Given** one original delivery, **when** retry is eligible, **then** exactly one receiver effect is observed across attempts. A missing response never indicates success or initiates a repeat.

### User Story 4 · Inspect redacted outcomes (Priority P2)

An auditor needs evidence of decisions without permission to change a route.
A second tenant and independent observations make accidental disclosure detectable.

**Independent test** Inspect empty and populated histories during overlapping
activity, faults and account changes. Verify cleanup independently.

1. **Given** an auditor, **when** inspecting events, **then** only the assigned redacted outcomes appear and writes are refused.
2. **Given** normal or interrupted termination, **when** a new run starts, **then** no previous session, personal detail or retained work is usable.

### Edge Cases

A delayed result from an obsolete page, repeated activation during a pending
action, restored history, stale approval, audit limits, untrusted content,
delivery exhaustion and indistinguishable absent and foreign identifiers all
require safe feedback. An unknown result can remain unresolved.

## Requirements

### Functional Requirements

- **FR-001** Require current assigned sign-in and enforce the four existing roles on every operation. Allow no client choice of authority or destination. UI1.
- **FR-002** Reject ambiguous and unauthorized input, preserve the existing clients and clear previous results and pending work on session or view changes. UI1.
- **FR-003** Show permitted state, exact revision, full available digest and separate grants. Draft only the assigned binding and require fresh review after a conflict. UI2.
- **FR-004** Require independent explicit confirmation of the exact reviewed grant-backed publication or resume. Cancellation has no effect. UI2.
- **FR-005** Preserve immediate operator pause during a serviceable session and independent pause during outage. Never resume automatically. UI3.
- **FR-006** Restrict retry to one original identifier under current authority and existing limits. Clear input and never infer downstream acceptance or disclose foreign work. UI3.
- **FR-007** Show loading, ready, pending, confirmed, refusal, unavailability and uncertainty distinctly. Prevent duplicate actions, replay and obsolete updates. UI4.
- **FR-008** Support labeled keyboard navigation, visible focus, announced feedback, safe recovery instructions and readable narrow and wide layouts. UI4.
- **FR-009** Show only the permitted inert data and scoped read-only audit. Exclude protected values from persistence, URLs, errors, diagnostics and exports. UI5.
- **FR-010** Require independently verified browser interactions, both tenants and normal and interrupted containment, removal and expiry. UI6.

### Key Entities

An assignment binds one account to one route and role. A review identifies
one revision. A confirmation applies to that review only. A retry targets
one existing delivery. An audit contains at most 64 redacted decisions.

## Success Criteria

### Measurable Outcomes

- **SC-001** All seven actions succeed for their authorized roles through the installed screen. No unauthorized action changes state or discloses protected data across either tenant.
- **SC-002** Exactly one valid concurrent approval wins. Zero releases cross a pause. An eligible retry yields one effect, with zero new effects from refused work.
- **SC-003** Zero automatic mutation repeats, false successes or stale overwrites occur in the fault scenarios.
- **SC-004** All four roles can complete their permitted interactions by keyboard at widths of 360 and 1280 CSS pixels with no clipped controls or values.
- **SC-005** No prohibited markers escape, no retired login works, and both exit paths remove temporary state by teardown or 24 hours from creation, whichever comes first. Redacted evidence expires by day 30.

## Assumptions

One browser build, two synthetic tenants, one assigned route per service
and synthetic identities suffice. Retain all [007 limits](../007-frappe-integration/spec.md).
No site delivery, QA, live credentials, new privileges, clinical sources,
operational performance targets or general browser compatibility claim.
