## Purpose

Give an operator a verifiable offline distribution and a repeatable way
to install, configure and remove the exchange on a supported clean target.

## ADDED Requirements

### Requirement: PK1 · Identify the exact release

The package SHALL bind a version, source revisions, platform, toolchain, dependency inventory, licenses, contracts, migrations, service, administration app, adapters, clients and operator guide to one verifiable manifest.

#### Scenario: Repeat build

- **WHEN** two clean builders use the same pinned inputs and build instructions
- **THEN** the deterministic package bytes and manifest digests match and both inventories identify all delivered components

#### Scenario: Substituted artifact

- **WHEN** any packaged file, attestation, expected signer, dependency or platform differs from the approved release
- **THEN** verification stops before target mutation and identifies the affected category without exposing private material

#### Scenario: Distribution boundary

- **WHEN** the package is inspected independently
- **THEN** no private peer source, credential, site record, database, raw clinical payload or test-only authority is bundled
- **AND** separately required inputs and redistribution limits are explicit

### Requirement: PK2 · Fail closed on configuration

The installer SHALL validate a versioned configuration and independently supplied identity references before activation. Configuration SHALL NOT create a grant, enroll a patient, bypass a pause or enable an unapproved destination.

#### Scenario: Approved configuration

- **WHEN** the operator provisions valid distinct service roles and matching contract versions
- **THEN** preflight identifies the planned installation with no secret output and all new routes start disabled

#### Scenario: Invalid configuration

- **WHEN** a field is unknown, repeated, missing, out of bounds or incompatible, a role is shared, or a pin or reference cannot be resolved
- **THEN** preflight rejects the entire plan before any durable change or contact with a destination

#### Scenario: Unapproved target

- **WHEN** the rehearsal points to shared storage, a live address or an external service
- **THEN** the operation stops before making a connection or provisioning any state

### Requirement: PK3 · Install without a checkout

An operator SHALL be able to install on two clean disposable targets using only the package, declared prerequisites and approved private inputs without a developer tree, registry, network download or shared cache.

#### Scenario: Two fresh installs

- **WHEN** each target is provisioned from scratch
- **THEN** both report the expected release and schema inventory with distinct site state and credentials
- **AND** a separately approved synthetic path on each completes the installed peer round trip through the packaged service

#### Scenario: Missing input

- **WHEN** an offline prerequisite is removed or differs from the inventory
- **THEN** the installer reports the unmet prerequisite without running a fallback setup or leaving an active service

### Requirement: PK4 · Safe lifecycle

The installer SHALL track ownership of resources and make repeated setup, interrupted setup, stop, restart and removal predictable without altering unrelated data.

#### Scenario: Repeated setup

- **WHEN** the identical verified plan is applied twice to a populated target
- **THEN** the second invocation creates no duplicate object, loses no delivery state and grants no new authority
- **AND** a conflicting release or ownership record requires a distinct reviewed transition

#### Scenario: Failed setup

- **WHEN** installation stops at each durable stage and the operator resumes or reverses it
- **THEN** no partial stack serves traffic and exactly one valid installation or a verified clean target results

#### Scenario: Restart and removal

- **WHEN** the service stops and restarts before the operator removes the installation
- **THEN** committed state and safety limits survive restart and scoped removal leaves unrelated sentinel data intact
- **AND** all disposable state and installation credentials are accounted for at teardown
