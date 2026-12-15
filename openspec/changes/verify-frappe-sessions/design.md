# Design · Disposable Frappe session qualification

## Context

The [005 client](https://github.com/opensoft/openHealthHub-code/tree/c946225f54eba4bddab98bf0900fdd76f8569c57/exchange_admin)
expects a trusted channel in the current request. Its
[qualification](../../../specs/005-exchange-administration/research.md)
supplies that channel in a synthetic context. The [proposal](proposal.md)
extends evidence to the installed app and its normal HTTP lifecycle.

## Goals / Non-Goals

Demonstrate the path from a synthetic login through Frappe to the correct
running Rust service and back. Exercise two independent tenant bindings,
including reuse of a worker by different users. Keep the framework outside
the clinical and delivery data paths. A graphical UI, general bench
distribution, live single sign-on, site acceptance and new roles are excluded.

## Decisions

### 1. Use the installed app and real session lifecycle

Install the app from the selected code revision in a fresh isolated site.
Pin one reproducible framework build and its database, cache and runtime
inputs by immutable revision and digest during planning. Record their source
and verify installed versions. Keep setup identities separate from the four
ordinary administration roles. Use independent HTTP cookie jars, normal
framework login, session validation, CSRF checks and logout. This exercises
browser session semantics without depending on a graphical test driver.
Keep direct calls and simulated sessions for fast regression coverage only.

### 2. Resolve scope on the server for each request

Connect the installed POST method `exchange_admin.api.submit` to a
request-local channel after framework authentication. The synthetic
controller owns the run and maps the site and current account to one
tenant, route and management identity. Require current account and
assignment on every invocation. Drop request state on success, refusal
and exception. A shared privileged service credential would erase the
distinction between editor and approver.

Keep transport keys and fixed destinations under the disposable controller's
custody. Expose only a bounded, role-scoped operation to the app. Accept
only the documented arguments for that operation at the HTTP boundary.
Detect extra, repeated and conflicting inputs before any framework
normalization can hide them. Keep framework control fields separate.
Reject non-session authentication for the qualified method. No client
value may select a principal, endpoint, credential or trust policy.

### 3. Verify effects outside the web response

Use [Management v1](../../../specs/005-exchange-administration/contracts/management.md)
unchanged over loopback mutual TLS. Rust checks current authority, revision,
digest, grant state and delivery eligibility. Independent participant clients
alone grant or revoke. Compare the app result with separately authenticated
Rust state, redacted audit and receiver counts. A successful HTTP status
alone cannot prove a transition. For pre-dispatch denials verify no management
call. For Rust denials verify the policy and delivery state are unchanged.
Allow an authorized denial audit entry.

Use a directly authenticated operator to pause while Frappe is unavailable.
Restoring the client cannot resume the route. A lost reply leaves the outcome
unknown until a separate authorized check reconciles it. Never retry a
mutation automatically or treat a timeout as proof of absence.

### 4. Bound the installation and evidence

Prepare pinned dependencies before qualification. Keep all listeners on
isolated loopback or private local sockets. Forbid host port publication,
external egress, shared volumes, live credentials and shared services.
Use volatile storage for the site, account and session state, cache, logs
and generated secrets. Preserve existing exchange encryption and key
separation. Run an independent expiry mechanism even if the launcher dies.
Verify it with the intended runtime settings before the first suite.

Retain only redacted counts and permitted audit fields as run evidence.
Check request handling, error paths and stored artifacts against synthetic
markers before destruction. Do not export framework dumps or session
material. Keep reviewed source and procedural documentation separate from
expiring run evidence.

## Risks / Trade-offs

| Risk | Control and evidence |
| --- | --- |
| A framework upgrade changes login or parameter parsing | Qualify one recorded build. An unverified build blocks the run. |
| State persists in a reused worker | Alternate tenant requests, overlap independent sessions and exercise error recovery. Check both Rust services. |
| Framework diagnostics expose input | Inspect success, rejection and exception paths, including error records, logs and cache. Fail on forbidden material. |
| Setup time consumes short-lived authority | Complete setup before granting management access. Preserve the existing grant bound and an absolute installation deadline. |
| A partial environment produces a misleading pass | Report offline, installed, private peer and hosted evidence separately. A missing installed run blocks qualification. |

## Migration Plan

No shared system needs migration. Provision and remove only the isolated
fixture. On failure stop requests, retire the run and discard its storage
and credentials. Verify the old session cannot act in a fresh run.
A local code rollback leaves the previous management protocol intact.
