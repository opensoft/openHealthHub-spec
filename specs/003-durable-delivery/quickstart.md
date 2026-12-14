# Reproduce 003 in a disposable workspace

Select `003-durable-delivery` and `spec/specs/003-durable-delivery` explicitly through SPECIFY_FEATURE and SPECIFY_FEATURE_DIRECTORY. Start at the assembly root on a clean recursive checkout. Use the [entry record](evidence.md) to check the reviewed predecessor commits and upstream locks.

Use Git for Windows Bash for the assembly scripts. Keep the 003 selection in this shell for the entire run. Use a separate child process for any inherited commands that set another feature.

1. Run `python -B scripts/validate-pins.py`. Verify the locked peers, both schema copies and the active change. Check entry evidence before authorizing any run.
2. Run `python -I code/ci/delivery.py --preflight` with Docker available. A failed isolation, disposable trust, independent expiry or controlled clock check stops the run.
3. After the gate, run `python -I code/ci/validate.py` and the [private peer qualification](../002-route-authorization/quickstart.md) in isolation. Run `python -I code/ci/delivery.py` for DD1–DD4. It repeats preflight before starting PostgreSQL. No host database, port publication, volume or external connection is needed for the test process.
4. Run `python -I spec/ci/trace.py`, `python -IB spec/ci/test_trace.py` and `python -IB code/ci/test_delivery.py`. Run `openspec validate --all --strict` from spec using the locked CLI. Check the assembly pins, feature trace and git status. Record aggregate outcomes only and leave admission and merging separate.

The build stage needs package access. No runtime test data or keys belong in that stage. A missing prerequisite stops qualification. No direct delivery or QA configuration participates.

## Replaying the initial failure

The tests-only commit intentionally has no library target. On a disposable
checkout of code at `5244f363c74f9adfa9dd4e6d639b442e6cf7501f`, build the
`dependencies` stage with `docker build --target dependencies -f ci/Dockerfile.delivery .`.
It prepares the locked cache using an empty temporary target and then removes
that target. In an isolated throwaway container from that image, copy only
`route-authorization/tests/common` and `durable-delivery/tests` to the
corresponding directories under `/build`. From `/build/durable-delivery`,
`cargo test --locked --offline --test delivery --no-run` reports E0432.

For the separate executable red run, select code
`881a1393553d47ce8d2d58ff6c43c4ffcf1e6986` in that disposable checkout.
Run the preflight and then `python -I ci/delivery.py` from the code root.
The 18 cases reach the PostgreSQL fixture and fail at unimplemented operations.
Do not use either earlier checkout for acceptance.
