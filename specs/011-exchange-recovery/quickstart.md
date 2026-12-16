# Rehearse recovery in isolation

Use the [shared entry gates](../../openspec/changes/verify-installed-peer-exchange/gates.md)
and [010 quickstart](../010-installed-peer-exchange/quickstart.md) from the
recursive assembly. Keep the approved Linux checkout exception and a
verifiable restoration snapshot of 002. Select only this feature.

```sh
export SPECIFY_FEATURE=011-exchange-recovery
export SPECIFY_FEATURE_DIRECTORY=spec/specs/011-exchange-recovery
bash .specify/scripts/bash/check-prerequisites.sh --json --require-tasks --include-tasks
python3 -B scripts/validate-pins.py
python3 -B scripts/validate-manifest.py
python3 -B scripts/validate-repository-naming.py --project project.yaml
```

Before any suite verify the locked OpenSpec CLI, validate
`recover-exchange-service` and all changes strictly, verify Spec Kit core,
pins, peer assemblies, packaged schemas, frozen dependencies and inventories.
Independently probe the existing topologies plus recovery. Require private
pipes and sockets, no external route, no mounts or published ports, resource
bounds, fresh identities, watchdog and volatile storage. Verify normal and
abandoned removal including checkpoint, witness and restored state.
Stop on missing evidence. Record each result in [evidence](evidence.md).

After entry reproduce 628 inherited checks, then execute the [task order](tasks.md).
Require failing tests before each implementation. Recheck modified artifacts
and affected preflights before running. Exercise all 13 [scenarios](../../openspec/changes/recover-exchange-service/specs/exchange-recovery/spec.md).
Compare independent installed and hub records across real process stops.
On discrepancy retain only aggregate results, fence affected work and
destroy the run. Verify no named runtime or storage survives and restore
002 exactly. No QA access or live recovery.
