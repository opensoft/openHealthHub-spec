# Design · One administration screen for one assigned route

## Context

[007](../verify-frappe-sessions/design.md) installed the app and exercised
the Frappe HTTP lifecycle. The [current adapter](https://github.com/opensoft/openHealthHub-code/blob/6a811d0f4d1abb8d5d9a4b36a56d839a2edf69bd/exchange_admin/exchange_admin/session.py)
accepts only three POST paths, a single session cookie and a small header
set. A real browser also requests a document and assets, sends browser
metadata and manages cookies. [Management v1](../../../specs/005-exchange-administration/contracts/management.md)
already defines authorization, projections and the exact operation inputs.

## Goals / Non-Goals

Deliver the [screen requirements](specs/frappe-administration-screen/spec.md)
inside the installed Exchange Administration app. Use one pinned Frappe
build and one verified browser engine in a disposable environment. Exclude
a general Desk installation, route or tenant selectors, a management API
expansion, participant opt-in UI, clinical tools, real identities and site
deployment. No new database, ledger reader, durable browser state or
external asset service is needed.

## Decisions

### 1. Give the installed app a small same-origin surface

Serve a fixed, non-cacheable document and local assets from the installed
app in its isolated site. A general Desk client would introduce unrelated
routes and session persistence. Use the real framework login and logout.
Unauthenticated content exposes only sign-in and public presentation.
Bind the displayed role to the verified server-side assignment and current
session. A control's visibility never authorizes an action.

Preserve the existing direct HTTP profile. Constrain the browser entry
path to a fixed origin, exact methods, paths and bounded inputs. Check
origin and browser metadata consistently before dispatch. Treat browser
metadata as additional checks, never as credentials. Limit cookies to the
framework session needed by this client. Keep the session identifier
in a browser-managed HTTP-only cookie and the synchronizer token in
volatile page memory. Reject duplicate or conflicting inputs before
framework normalization. Use the existing installed POST method for
every management action. No cross-origin access, redirects or arbitrary
proxies. Reject invalid input without reflecting it.

### 2. Present actions around an explicit review

Use a single responsive page with a role heading, current state, action
area and persistent status message. The read-only audit view replaces
the route controls for auditors. Render labeled grant states separately.
Keep full digests readable at narrow widths. Use semantic controls,
announced feedback, visible focus and deliberate focus return. Avoid
color-only distinctions and hidden hover actions.

The editor drafts the fixed provisioned binding. The approver confirms a
snapshot of the reviewed revision and digest. Never fetch and silently
approve a replacement. The operator can pause immediately without a
revision or confirmation dependency. A retry requires a current review
and one original canonical delivery identifier. Never offer a queue
browser or a way around a hold. Keep participant grants and emergency
out-of-band pause independent of Frappe.

### 3. Treat the page as a temporary view

Track session and request generations in memory. Clear a previous view
before a new login, on logout or loss of authority, and when leaving or
restoring the page. Discard responses to obsolete requests. A tab using
an obsolete token cannot inherit a new login. Invalidate confirmations
when the underlying review changes. Serialize mutations and fail closed
on malformed results, including revisions that the browser cannot represent
exactly.

Distinguish a confirmed projection from an unknown outcome. Rust can commit
before a reply is lost. A refresh may establish current state, while a
retry's receiver effect can remain unknown to the UI. In that case direct
the operator to reconciliation, without replay or optimistic success.
Keep request-specific data out of URLs, browser persistence and logs.
Use a restrictive content policy, no external resources or framing,
and text-only rendering of verified fields. No raw browser recordings,
credentials, request dumps or full-page screenshots in retained evidence.

### 4. Observe both sides in isolation

Use the [007 installation](../../../specs/007-frappe-integration/quickstart.md)
with a separately pinned browser and automation driver. Determine their
exact immutable inputs and compatible isolation settings during planning.
Use fresh, isolated browser contexts for distinct accounts, repeated
use of one context for logout and history, and overlapping tenant sessions.
Exercise the actual rendered controls. Direct requests can provide
negative coverage and independent comparisons only.

Confine the browser, app and observers to the disposable environment.
Keep the browser sandbox enabled. Restrict page traffic to the assigned
origin. Use no host network, exposed port, user profile, live account,
shared service, persistent cache or third-party dependency at runtime.
Keep transport keys and observer authority outside the browser. Verify
independent expiry and cleanup under the chosen runtime settings before
testing. Use fresh runs for independent scenarios when necessary to
respect the existing lifetime and audit bounds.

Correlate screen results with independent Rust review, audit, dispatch and
receiver observations. Distinguish pre-dispatch refusal from Rust denial.
Inspect redacted counts of prohibited markers across browser, site and
service outputs before teardown. Keep test-only fault controls outside
all screen and management routes.

## Risks / Trade-offs

- Browser defaults can conflict with the narrow 007 adapter. Exercise both
  profiles and require the original refusal cases to continue passing.
- A stale page can show an obsolete decision. Invalidate the view, require
  fresh review and keep the independent Rust authorization check.
- Browser state can outlive a tab. Use volatile profiles, no persistent
  stores, explicit clearing and independently verified process removal.
- One browser establishes evidence for that build only. A missing pinned
  dependency or failed isolation check blocks qualification.

## Migration Plan

Install only in a new synthetic run. No existing sites or durable schemas
change. Roll back by tearing down the run and returning to the verified
[007 assembly](https://github.com/opensoft/openHealthHub/commit/b2a962061872abed582068a57e9f499a0bc9972a).
