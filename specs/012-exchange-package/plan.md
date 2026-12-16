# Implementation plan for the offline exchange package

**Branch** `012-exchange-package` · **Date** 2026-12-16 · [Specification](spec.md)
· [Ratified scope](../../openspec/changes/package-exchange-runtime/decision.md) at
`02478ded835257c09a38bc538a3daed4b964f216`.

## Summary

Ship the restartable Rust service, clients and operator tooling together.
Inspect the bundle independently, rehearse it twice on separate installations
with actual installed synthetic peers and verify rollback of setup only.
No clinical contract change, real credentials, enrollment, public release,
registry push, site upgrade or deployment.

## Constitution check before design

1. I · Use the approved change, one selected checkout, private isolated targets, independent trust, generated identities and aggregate evidence. Verify them before execution.
2. II · The source signs and the practice decides. Do not package data or transfer review authority. Observe billing counts independently.
3. III · Verify both peer assemblies and both schemas. Keep facts 2.0, link 1.0 and the chart mapping independently pinned. Reject retired clinical 1.0 and ineligible OpenEMR 8.6.0.
4. IV · Reuse the restartable service with current authority and receipt checks. Installation cannot publish or confer authority. Preserve pause and historical withdrawal rules.
5. V · Close entry before the 721-check baseline. Require a failing assertion for each change and review correction. Record hosted checks and installed results separately.

## Technical context

One Linux amd64 profile, Debian 12.15. Build with Rust and Cargo 1.93.1,
GCC 12.2.0 and the locked registry from the pinned dependency stage.
Run on Python 3.12.16, PostgreSQL 15.20, OpenSSL 3.0.22 and libseccomp
2.5.4. Installed synthetic peers use the admitted Frappe 15.128.0 base.
Use the following Docker images by immutable identity with pull disabled.

| Input | SHA-256 |
|---|---|
| Offline builder | `ff314e7df746d1242ad7367fc4235ba1ab85ccb3b82354f3c7e4f69bbc13714b` |
| Empty runtime | `58b2a170d8479fb2eb87cbdcb3181118705b3a8eb868ff71cd9b41cbb336a3cc` |
| Peer prerequisites | `7139d3ca7649d265498baba9d8fa470541fc9ec955eecd4d8d389c150291b4e1` |

No network or host volumes. Private pipe supervision and local socket only.
Use exclusive volatile workspaces. Bound the build at 4 GiB and the service
target at 768 MiB with a 256-process limit. Keep the 011 service limits.
Use a fresh database, credentials and separate peers per target. See the
[trade-offs](research.md), [model](data-model.md) and [operator contract](contracts/package.md).

## Project structure

- `spec/specs/012-exchange-package` owns requirements, planning, [tasks](tasks.md), [verification procedure](quickstart.md) and evidence. Extend `spec/ci` trace coverage.
- `code/distribution` owns release construction, trusted verification, installer, supervision, package assets, operator guide and isolated checks.
- Reuse `code/durable-delivery`, `code/route-authorization`, `code/exchange_admin`, `code/participant` and scoped site adapters. Reuse `code/installed` and `code/recovery` for external qualification only.
- Extend code validation for public-input checks. The assembly updates the plan link and both pins.

## Delivery and validation

Apply release integrity, plan validation, installed operation and lifecycle
in order. For each, fail a focused regression first, build the change,
verify each new artifact and repeat affected preflights before exercising
it. Compare two clean builds, two independent peer paths and stage-by-stage
interruption and removal. Require cumulative acceptance, local reviews,
private pins and hosted results on reviewed heads. Preserve evidence
of every limitation. Follow the [gates](../../openspec/changes/verify-installed-peer-exchange/gates.md)
and standing conditions. No deployment or archive.

## Constitution check after design

1. I · Independently inspect builder, signer and empty target and reuse the isolated peer topology. Credentials are disposable external inputs.
2. II · Only opaque signed messages and outcomes reach the coordinator. Verify receipt, acceptance, no unintended target and no billing change.
3. III · Bind both schema pins, mapping, dependency lock and release inventory. Verify before installation.
4. IV · Distinct runtime identities, disabled initialization and immutable decision limits. No unverified recovery, enrollment or approval.
5. V · Check all eleven scenarios and every failure mode separately. Keep hosted claims narrower than local installed evidence.

## Complexity tracking

The trusted bootstrap stands outside the unverified distribution. It can
check a detached signature before executing any incoming code. The build
and signing roles remain separate. The only workflow exception is the
owner's checkout reuse instruction, with independent 002 restoration.
