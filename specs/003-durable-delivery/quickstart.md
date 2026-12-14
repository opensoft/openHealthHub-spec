# Reproduce 003 in a disposable workspace

Select `003-durable-delivery` and `spec/specs/003-durable-delivery` explicitly through SPECIFY_FEATURE and SPECIFY_FEATURE_DIRECTORY. Start at the assembly root on a clean recursive checkout. Use the [entry record](evidence.md) to check the reviewed predecessor commits and upstream locks.

1. Run `python -B scripts/validate-pins.py`. Verify the locked peers, both schema copies and the active change. Check entry evidence before authorizing any run.
2. Run `python -I code/ci/delivery.py --preflight` with Docker available. A failed isolation, disposable trust, independent expiry or controlled clock check stops the run.
3. After the gate, run the [inherited suite](../002-route-authorization/quickstart.md), including private peer qualification. Run `python -I code/ci/delivery.py` for DD1–DD4. It repeats preflight before starting PostgreSQL. No host database, port publication, volume or external connection is needed for the test process.
4. Run `openspec validate --all --strict` from spec using the locked CLI. Check the assembly pins, feature trace and git status. Record aggregate outcomes only and leave admission and merging separate.

The build stage needs package access. No runtime test data or keys belong in that stage. A missing prerequisite stops qualification. No direct delivery or QA configuration participates.
