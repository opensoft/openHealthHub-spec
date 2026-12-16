# Reproduce 010

Select the matching three branches from the assembly root. Set
`SPECIFY_FEATURE=010-installed-peer-exchange` and
`SPECIFY_FEATURE_DIRECTORY=spec/specs/010-installed-peer-exchange`.
Use the [approved gates](../../openspec/changes/verify-installed-peer-exchange/gates.md)
and [later decisions](../../openspec/changes/verify-installed-peer-exchange/standing-directions.md).

## Before the first suite

1. Verify 002 preservation, the owner packet, 009 admission and the exact
   three merged bases. Check both gitlinks, sorted tree digests, applicable
   workflow references, protected files, naming and the Spec Kit manifest.
   Require both constitution checks, the completed checklist and read-only
   analysis. Run `bash .specify/scripts/bash/check-prerequisites.sh --json --require-tasks --include-tasks`.
2. In spec use the locked OpenSpec CLI to run
   `openspec validate verify-installed-peer-exchange --strict --no-interactive`
   and `openspec validate --all --strict --no-interactive`. Repeat the
   [009 inputs and preflights](../009-participant-opt-in/quickstart.md)
   with 010 selected. Check all bare peers, the gitlinks, canonical schemas,
   packaged copies, contract lock and mapping.
3. Verify the [peer runtime](research.md) using the [recorded digests](evidence.md).
   Check every byte and size against the chart's uv.lock for Linux amd64
   cp311 or universal wheels. Require all eight. On the verified 007 base,
   use the bench interpreter to install just these wheels offline into
   /home/frappe/peer-packages with --no-index --no-deps --no-compile.
   Use the frozen verified archive for repeat runs. Check installed imports,
   distribution inventory and base layers. No private content in the image.
4. Use the 007 runtime bounds for each peer in its own network-none namespace.
   Independently verify disjoint namespaces, private loopback, no external
   route, immutable root, bounded volatile storage, fresh trust, normal
   shutdown and abandonment. Include the paired administration, Rust and
   sandboxed browser configuration, separate participant confinement and
   retention probes. Stop on any disagreement.

## After entry

Reproduce all 535 distinct predecessor checks. Use the original private
[profile](../005-exchange-administration/private-check.md) and inherited
commands. For each increment run the failing assertion before the change.
Before executing new artifacts recheck their identity and configuration.
Run `python3 -IB spec/ci/test_trace.py`, `python3 -IB spec/ci/trace.py`,
`python3 -IB scripts/test-feature-paths.py` and the installed cases under
`code/installed` with the private bare repository root. Verify independent
observations for all 17 scenarios, redaction and post-run removal.
Use the same verified private input directory as the native profile. Run
the following from the assembly after the checks above. Keep PEERS in
the local shell only. The installed command requires the two pinned
bench images, sandboxed browser and validated Rust build inputs. There
is no site or remote-service parameter.

```sh
python3 -IB code/installed/test_sites.py
python3 -IB code/installed/test_confirmation.py
python3 -IB code/installed/test_evidence.py
python3 -IB code/installed/test_structure.py
python3 -IB code/installed/test_installed.py "$PEERS"
```

The last command runs setup, runtime and teardown interruption probes
and all 18 assigned cases across four independent runs. Each run starts
six fresh peers, two isolated tenant bindings, a separate direct control
and a fresh administration site, then verifies removal before the next
run. The bounds remain 600 seconds per container and 240 seconds and
64 decisions per service. Each tenant ends its run after an intentional
hold or loss of ordinary access. This prevents a later case from retrying
prior work. The host allows four 750-second budgets for the four runs.
Count the 18 cases once. The outer launcher and diagnostics add no cases.
Run the native and administration protocol checks using the inherited
exchange commands. The five historical protocol tests and one new
administration test are included there. Compare the independent runtime
inventory with the pre-run list, including stopped containers. Repeat
cumulative suites, strict validation, checks and local reviews.

Publish private component PRs only after validation. Update both pins,
digests and workflow references together, then verify hosted results and
private assembly reads. Record exact-head evidence. Apply Q4 and Q5 only
as authorized. Restore and verify 002 on every exit. No QA or deployment.
