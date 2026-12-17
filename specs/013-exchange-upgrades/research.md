# Upgrade decisions

## Version pair

Use the [verified 0.12.0 release](https://github.com/opensoft/openHealthHub/pull/13)
and a separately endorsed 0.13.0 upgrade package. Bind the latter to the
former by digest. Retain unchanged installed apps, client, adapter, contract
and prerequisite identities. Compare actual files, settings, platform,
schema, release signatures and a complete generation report. Changing
only a version string cannot qualify. Use two independent locked builds
and the existing ephemeral signing job.

## Preserve the ledger

The [prior package](../012-exchange-package/contracts/package.md) authenticates
a private stopped cluster and the entire installed tree. A direct copy into
a new installation would change the sealed cluster identity. Reuse the
private supervisor, binding and keys. Add a transactional upgrade journal
to the hub database and compare it with an independently authenticated
record outside that database. The old service replaces its singleton
during recovery so no migration record belongs in that singleton.
Require an exact physical inventory change for new storage.

## Current work and recovery

The [recovery contract](../011-exchange-recovery/contracts/recovery.md)
allows backup only while enabled. Fence new ingress, finish or classify
in-flight work, seal the copy before disabling the route and check the
copy against the independent high-water witness while paused. Lease or
source retry expiry cannot prove absence. A revoked binding is terminal.
Use two populated revoked routes and separate active rehearsals for
successful handback. Reconcile held and completed work with both peers
before allowing a separate approver. Refuse blind downgrades, automatic
replay of uncertain deliveries and recovery from the checkpoint alone.

## Isolation

The admitted target permits only private pipes and volatile state. Keep
the installation lock during mutation and service, keep independent proof
outside the installation, and reject partial or contradictory records.
Never flush committed observations into logs. The installed practice alone
proves a late receipt through the existing scoped observer.
