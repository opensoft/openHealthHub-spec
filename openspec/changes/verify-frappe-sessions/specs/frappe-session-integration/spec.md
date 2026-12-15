## Purpose

Prove that the installed Exchange Administration app uses a current Frappe
session to perform only the permitted management operations on the intended
synthetic route, without acquiring clinical or participant authority.

## ADDED Requirements

### Requirement: FS1 · Exercise the installed client under isolation

Qualification SHALL use the selected application revision installed on one
verified, disposable Frappe build with generated accounts, isolated local
dependencies and the running Rust management service. All interactions
SHALL remain synthetic and confined to the run.

#### Scenario: A real session reaches the service
- **WHEN** a provisioned editor logs in over HTTP and submits a valid review through the installed method
- **THEN** the reply agrees with the independent Rust view of that editor's disabled route
- **AND** evidence identifies the installed revisions and distinguishes this run from simulated requests

#### Scenario: Required evidence is absent
- **WHEN** install identity, confinement, independent expiry or the real session path cannot be verified
- **THEN** the affected run cannot qualify
- **AND** a substituted session, direct method call or mock service cannot satisfy the installed check

### Requirement: FS2 · Require a current authenticated session

The app SHALL accept only protected POST requests from a currently valid
framework session with an enabled, explicitly mapped account. It SHALL
validate the session's CSRF token and current assignment at each request
before dispatch. Framework administrative privileges alone SHALL grant no
exchange authority.

#### Scenario: Invalid request never reaches Rust
- **WHEN** a guest, unmapped administrator or non-session client calls the method, a request uses a verb other than POST, the session cookie is invalid or the CSRF token is missing, invalid or from another session
- **THEN** no management request is dispatched and no protected result is returned

#### Scenario: Authority ends between requests
- **WHEN** the user logs out, the session expires, the account is disabled or its binding is removed after a successful request
- **THEN** the next attempt with the old session fails before dispatch
- **AND** an independently authorized user can still review the unaffected route

### Requirement: FS3 · Isolate users, tenants and individual requests

The server SHALL bind one current user to the provisioned tenant, route,
role and transport for that request. It SHALL refuse any ambiguous input,
caller-selected authority or missing or inconsistent binding. No subsequent
request SHALL inherit a prior user's channel.

#### Scenario: No matching channel
- **WHEN** a valid session has no channel or the channel belongs to another user, tenant, route or run
- **THEN** no management request is dispatched and no previous result is returned

#### Scenario: Two tenants share the installation
- **WHEN** independent accounts from two tenants alternate requests on a reused worker, overlap requests on separate workers and continue after an exception
- **THEN** each permitted operation reaches only its intended service as its assigned role
- **AND** no request observes another account's review, delivery or audit result

#### Scenario: Input attempts to change the binding
- **WHEN** a request adds a scope, role, identity, credential, host or unsupported field, repeats a business argument or supplies inconsistent values across inputs
- **THEN** no management call is made and neither route changes

### Requirement: FS4 · Preserve independent approval and participant authority

Draft, review, publish and resume SHALL enforce the existing Management v1
role, revision, digest and grant rules. Only independent participant clients
SHALL control their respective grants. The app SHALL have no signing,
clinical, ledger or participant privileges.

#### Scenario: Publish once
- **WHEN** an editor drafts from disabled, both participants independently opt in and distinct authorized approval requests race on the same reviewed revision and digest
- **THEN** the route stays inactive until approval and exactly one transition succeeds
- **AND** an independent review confirms the new revision and the matching policy audit decision

#### Scenario: Invalid approval cannot take effect
- **WHEN** an editor self-approves, a participant grant is absent or withdrawn, the digest or revision is stale, or a session attempts participant or clinical operations
- **THEN** no unauthorized transition, grant, clinical read or delivery occurs
- **AND** an authorized fresh review still reflects the last committed state

### Requirement: FS5 · Preserve pause, retry and outage behavior

A scoped operator SHALL be able to pause via the installed app and directly
through Rust during an outage. Recovery SHALL preserve the pause until a
distinct authorized approver resumes under fresh authority. Retry SHALL
retain the eligible original delivery's identity and limits. A missing or
unverifiable result SHALL never be reported as a confirmed success.

#### Scenario: An operator pauses through the app
- **WHEN** the assigned operator pauses an active route through the installed method
- **THEN** an independent review confirms the pause and a retry cannot release work
- **AND** the operator has no authority to change the mapping or grant access

#### Scenario: Outage and recovery
- **WHEN** the operator pauses with the app offline and the app subsequently restarts
- **THEN** queued work, historical sends and late results remain fenced and the other tenant stays usable
- **AND** an operator cannot resume, while a distinct approver can resume the exact current revision with both grants

#### Scenario: Scoped delivery retry
- **WHEN** an operator requests retry of eligible original work and separately requests foreign, held, ambiguous, completed or exhausted work
- **THEN** only the eligible request can produce an attempt within the existing budget
- **AND** a successful eligible retry produces exactly one receiver effect across all attempts and the app reveals no foreign work

#### Scenario: Uncertain response
- **WHEN** the bridge times out, loses a reply or receives an invalid service response
- **THEN** the app conveys no success or sensitive details and makes no automatic repeat attempt
- **AND** a separate authorized observation establishes the actual outcome or leaves it unresolved

### Requirement: FS6 · Limit disclosure and destroy temporary state

Auditors SHALL receive only scoped, redacted decisions. Administration
responses SHALL be non-cacheable and limited to the existing management
projections and essential framework protocol fields. The app SHALL retain
no raw management requests, audit exports or clinical facts in site storage.
Logs, error records and exported evidence SHALL exclude raw inputs,
credentials, session material, clinical content and identifying details.

#### Scenario: Audit and errors remain bounded
- **WHEN** an auditor reads the route audit, attempts a write and encounters malformed input or a service failure
- **THEN** only time, run alias, role alias, revision, operation, outcome and counts appear in permitted audit rows
- **AND** the attempted write has no effect and checks of HTTP responses, logs, cache and site records find no prohibited disclosure

#### Scenario: Normal exit and interrupted run
- **WHEN** the fixture exits, the launcher is lost or the absolute lifetime ends
- **THEN** teardown or independent expiry destroys all temporary data, users, credentials, keys and backups by teardown or 24 hours from creation, whichever is earlier
- **AND** retired sessions cannot act on a replacement run and retained redacted audit and test exports expire within 30 days of creation
