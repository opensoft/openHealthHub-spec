# Design · Reproducible installation and configuration

## Context

The [proposal](proposal.md) packages the [restartable service](../recover-exchange-service/design.md)
and its clients. The current checkout supplies build inputs, test harnesses
and separate private peer objects. An operator must be able to identify
and install an exact build from an offline bundle without the source tree.

## Goals / Non-Goals

Target one pinned Linux amd64 environment first. Deliver an installable
distribution with a production build of the Rust service, offline
dependencies, versioned configuration and operator tooling. Test it in
disposable isolation only. Exclude live environments, registry publication,
vendor credentials, cloud provisioning and general platform support.

## Decisions

### Make the release independently inspectable

Produce a versioned archive with executable service and lifecycle tooling,
service supervision definitions, supported database initialization and
migrations, installable Frappe application, participant clients, scoped
adapters, configuration schema, example placeholders, operator guide,
dependency inventory, license notices and a machine-readable manifest.
Include exact source revisions, toolchain and platform identities, component
hashes and contract versions. Keep peer source, databases, clinical content,
test controllers, enrollment material, live addresses and secrets outside.
Identify separately supplied inputs and licenses by digest and supported
version. Never silently download a missing prerequisite.

Pin dependencies before building. Normalize ordering, timestamps, owners and
paths. Compare two clean builds byte for byte. Bind a detached attestation
to the bundle digest using a disposable release identity separate from the
installer. Verify against an independently provided trust root. An embedded
checksum alone detects damage but cannot establish release provenance.
Keep the attestation outside the deterministic payload.

Ship the same service executable that the rehearsal exercises. Keep fault
injection, accelerated clocks and synthetic provisioning outside that
executable. Use an operator-supplied configuration and separately provisioned
trust. Qualification never creates a usable site enrollment. The distribution
must refuse startup without its required configuration. Only the isolated
profile is exercised here. A real environment needs its own review of
endpoint, trust, retention and capacity policy before deployment.

### Validate configuration before effects

Use a versioned closed schema with explicit tenant, source, destination,
purpose, contract pins, database and identity references, listener and
resource bounds and retention. Resolve role-specific secrets only at runtime
from provisioned references. Fail before mutation on unsupported combinations,
malformed fields or ambiguous scope. The qualification overlay restricts
listeners to private loopback and excludes shared databases. Configuration
cannot grant a route, change clinical eligibility or override current state.

### Stage installation in an empty target

Separate preflight, staging, activation and removal. Bind a durable install
record to the planned target and manifest. Atomic activation begins disabled.
An identical repeat changes no data. Conflicting state requires the upgrade
path. Preserve unrelated data on failure or removal. Verify version, status,
stop, restart and scoped removal through the documented operator interface.
Source-based startup cannot satisfy installed acceptance.

## Risks / Trade-offs

- A toolchain upgrade changes bytes. Treat differences as blocking and
  update the approved input inventory explicitly.
- Setup may accidentally depend on a builder cache. Install with no network,
  developer checkout or shared cache on two fresh disposable targets.
- Packaging private artifacts can exceed redistribution rights. Inventory
  origins, separate restricted inputs and flag unresolved distribution rights
  before any release decision.

## Migration Plan

Use a clean target with no existing route. Verify the [installation cases](specs/exchange-package/spec.md)
and compare a packaged round trip with 010. On partial setup, keep traffic
disabled and roll back only owned resources. Preserve the previous release
for the next feature's rehearsal.
