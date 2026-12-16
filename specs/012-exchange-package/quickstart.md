# Rehearsal procedure for 012

Use the approved Linux launcher, protected 002 snapshot and exact matching
branches. Set `SPECIFY_FEATURE=012-exchange-package` and
`SPECIFY_FEATURE_DIRECTORY=spec/specs/012-exchange-package`. Read the
[decision](../../openspec/changes/package-exchange-runtime/decision.md)
and [gates](../../openspec/changes/verify-installed-peer-exchange/gates.md).
Do not run a suite until the entry record is complete.

1. Verify the approval, merged predecessor, remote commits, digests, shape, manifest, naming, constitution, core, templates, artifacts and analysis. Validate this change and all changes strictly with the locked CLI.
2. Repeat [011 entry](../011-exchange-recovery/quickstart.md) with the current selection. Inspect upstream Git objects, providers, pins, archives, dependencies and runtimes. Include the prior private database and supervisor settings.
3. Independently verify the builder lock, toolchain, offline crates, [platform images](plan.md), prerequisite inventories, empty target mounts, ownership, namespace isolation, private trust, separate signer, watchdogs and removal. Require both normal and abandoned probes. No shared target, credential, registry or QA access.
4. After clearance reproduce the full 721-check predecessor including the 010 and 011 installations. Save red then green results in [evidence](evidence.md) with commands, inputs, scope and counts. Recheck changed artifacts before use.
5. Use `python3 -IB spec/ci/test_trace.py` and `python3 -IB spec/ci/trace.py` from the assembly. Run `python3 -IB -m unittest discover -s code/distribution` for the release, plan and lifecycle regressions. Use `python3 -IB code/distribution/qualify.py "$PEERS"` for private full qualification. PEERS is the same immutable bare repository directory as 010. The [package contract](contracts/package.md) governs independent verification.
6. Repeat inherited and new checks, confirm removal and review every change. Check the actual hosted revisions and private pin logs. Admission remains conditional. Revalidate each main and restore 002 exactly.

Discard failed installations. Never retain the private signing identity,
credentials, databases, native packets or site records. Preserve the
reproducible release identity and only aggregate run evidence.
