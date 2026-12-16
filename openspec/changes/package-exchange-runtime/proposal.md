# 012 · Reproducible installation and configuration

**Proposed for ratification.** Follows [011](../recover-exchange-service/proposal.md). The [shared gates](../verify-installed-peer-exchange/gates.md) apply.

## Why

An operator needs a versioned installation that runs independently of a
developer checkout. A test image and instructions to start fixtures do not
identify the binaries, configuration or evidence that belong together.

## What Changes

- Produce a versioned Linux amd64 distribution with a Rust service, administration app, participant tools, peer adapters, migrations, dependency inventory and operator instructions.
- Define a closed configuration format, preflight checks, distinct service identities and a disabled initial state. Keep private dependencies and credential material outside the bundle.
- Build twice, install offline in two fresh environments, verify an installed transaction and exercise interrupted setup, stop, restart and removal.

## Capabilities

### New Capabilities

- `exchange-package` — a reproducible distribution with operator-controlled installation and configuration.

### Modified Capabilities

None. Existing clinical, delivery, management and participant contracts remain in force.

## Impact

Add release tooling, schemas, service definitions and an offline installation
guide. Use the [baseline contracts](../../../contracts/v1/README.md) and the
assembly's project and pin formats. Pin the supported runtime and dependency
versions in Spec Kit. No public registry, shared host, real secret or new cloud
resource is needed for acceptance.

One Spec Kit handoff to `spec/specs/012-exchange-package` after approval and its predecessor gate.
Qualification stays inside disposable synthetic environments. No QA change, live access,
deployment, admission, merge or archive is authorized by this proposal.
