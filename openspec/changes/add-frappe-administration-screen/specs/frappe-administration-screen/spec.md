## Purpose

Let the four existing administration roles safely operate their assigned
synthetic route from an installed Frappe screen and recognize when a
management outcome has yet to be established.

## ADDED Requirements

### Requirement: UI1 · Use a real session and a fixed assignment

The screen SHALL require a current, mapped Frappe session before disclosing
protected state. The server SHALL determine the account, role, tenant,
route, service and current assignment for every request. Management actions
SHALL use only the existing seven protected same-origin POST operations.
The browser SHALL have no participant, clinical, signing or ledger authority.

#### Scenario: Assigned roles
- **WHEN** an editor, approver, operator and auditor sign in through independent browser sessions
- **THEN** the editor has draft and review, the approver has review, publish and resume, the operator has review, pause and retry, and the auditor has audit only
- **AND** the screen presents only their respective controls and enables actions only when their required inputs and known state permit

#### Scenario: Invalid access
- **WHEN** a guest, unmapped administrator, expired session or disabled account requests protected state, or a request has a foreign origin, invalid CSRF token, ambiguous fields or caller-selected authority
- **THEN** the screen discloses no protected result and the invalid request causes no management dispatch
- **AND** directly attempting a forbidden operation cannot change policy, grant access or release work

#### Scenario: Browser integration preserves the installed HTTP contract
- **WHEN** the 007 HTTP profile and the new browser profile exercise the same installed app
- **THEN** the original positive and refusal cases retain their outcomes and loading a document or asset performs no management action
- **AND** a missing, conflicting or unsupported browser request context cannot be used to bypass the session or select another destination

#### Scenario: Session changes in the browser
- **WHEN** the user signs out, a different account signs in, the page returns from history or a request detects lost authority
- **THEN** the screen clears prior protected content, pending confirmations and delivery inputs before allowing further actions
- **AND** an old tab, stale form or delayed reply cannot act as the new user or display the previous user's data in the new session

### Requirement: UI2 · Review one exact revision before approval

For an authorized review the screen SHALL show state, exact revision,
full digest when present and each participant's opt-in separately. Draft,
publish and resume SHALL use the corresponding reviewed revision. Publish
and resume SHALL require explicit confirmation of the displayed revision
and digest by an independent approver with both grants current.

#### Scenario: Draft and publish
- **WHEN** an editor reviews a disabled route and submits a draft from the screen
- **THEN** the route remains inactive and both grant indicators start unset
- **AND** after independent opt-ins and a fresh review a distinct approver can confirm publication exactly once, as verified independently in Rust

#### Scenario: Stale or competing approval
- **WHEN** a revision or digest changes, a grant is missing or revoked, the editor attempts approval, or two confirmations race
- **THEN** no invalid approval takes effect and at most one valid transition occurs
- **AND** a cancelled confirmation sends nothing and a stale or refused decision requires fresh review without silently substituting a newer revision

### Requirement: UI3 · Preserve pause and bounded retry

An operator SHALL be able to pause an active route immediately and
request a scoped retry for one original delivery by canonical identifier.
Only a distinct authorized approver SHALL be able to resume the reviewed
paused route. Retry SHALL preserve current authority, ordering, holds,
reconciliation, identity and the existing attempt budget.

#### Scenario: Pause and recover
- **WHEN** the operator pauses through the screen or directly through Rust during a Frappe outage
- **THEN** an independent check confirms that releases are blocked at the next authorization boundary and stay blocked when the screen returns
- **AND** an operator cannot resume, while an independent approver can confirm a freshly reviewed resume with both grants

#### Scenario: Retry outcomes
- **WHEN** the operator submits an eligible retry, then separately attempts missing, foreign, held, uncertain, completed and exhausted work
- **THEN** only the eligible retry can make an attempt and the receiver records exactly one effect across all attempts for that delivery
- **AND** the screen clears the input, reveals no difference between foreign and missing work and does not equate a retry response with clinical acceptance

### Requirement: UI4 · Make uncertainty and interaction state explicit

The screen SHALL distinguish loading, ready, in progress, confirmed,
refused or unavailable, and unknown outcomes without relying on color.
It SHALL prevent duplicate submission while pending, never automatically
repeat a mutation and never infer success from a timeout, invalid response
or previous result. Controls and feedback SHALL be accessible by keyboard.

#### Scenario: Lost or delayed reply
- **WHEN** an operation is activated twice before completion, loses its reply after commit, returns malformed data or finishes after a newer view
- **THEN** the screen sends at most one mutation for that pending action and does not present an unverified success or overwrite a newer view
- **AND** an uncertain result directs the user to a fresh authorized check or independent reconciliation and stays unresolved if the effect cannot be established

#### Scenario: Keyboard and narrow viewport
- **WHEN** each role uses the screen with keyboard alone at 360 and 1280 CSS pixels wide
- **THEN** labeled actions, confirmation and cancellation are reachable with visible focus, status changes are announced and errors identify the next safe action
- **AND** essential controls and values remain readable without clipping or page-wide horizontal scrolling

### Requirement: UI5 · Limit disclosure across the whole browser lifecycle

The screen SHALL render only approved projections as inert text. Only the
auditor SHALL receive scoped audit rows containing time, run alias, role,
revision, operation, outcome and counts. Pages and responses SHALL be
non-cacheable. Session material SHALL remain confined to essential
authentication and CSRF handling. The app SHALL persist no management
content or credentials in browser storage.

#### Scenario: Audit and disclosure
- **WHEN** an auditor inspects decisions and attempts a write, or any role encounters invalid data, a service error or a redirected response
- **THEN** audit access remains read-only, injected markup cannot execute and no protected value is sent to another origin
- **AND** no forbidden values appear in rendered output, URLs, browser history entries, persistent storage, diagnostics, site logs or retained evidence

#### Scenario: Overlapping tenant activity
- **WHEN** two independent tenants interleave and overlap browser operations including refusals, logout and an exception
- **THEN** each action reaches only its assigned service, no protected output crosses tenants and the unaffected session remains usable

### Requirement: UI6 · Qualify the installed screen under containment

Qualification SHALL exercise the installed screen with a pinned browser
and driver, real synthetic Frappe logins and independent Rust and receiver
observations. All processes SHALL remain isolated, time bounded and
disposable under the existing retention rules.

#### Scenario: Evidence for all seven operations
- **WHEN** the browser performs draft, review, publish, pause, resume, retry and audit on the selected build
- **THEN** independent observations match the browser results and establish the actual effect or refusal for each operation
- **AND** missing inputs, simulated sessions, direct API calls alone or absent isolation evidence cannot qualify the screen

#### Scenario: Normal and interrupted teardown
- **WHEN** the run ends, the launcher disappears or the absolute deadline is reached
- **THEN** an independent observer confirms destruction of browser profiles, temporary state, ledgers, keys and backups by teardown or 24 hours from creation, whichever comes first
- **AND** retired credentials cannot act on a fresh run and permitted redacted audit and test exports expire by day 30
