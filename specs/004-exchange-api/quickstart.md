# Reproduce the isolated checks

From an assembly checkout on `004-exchange-api`, set `SPECIFY_FEATURE=004-exchange-api` and `SPECIFY_FEATURE_DIRECTORY=spec/specs/004-exchange-api`. Use the approved Docker builder, no host networking or mounts.

Use an approved local directory containing six read-only shallow bare Git repositories. For each of openChart and openPractice the directory itself is the assembly repository with HEAD, refs and objects. Its code/ and spec/ children are separate bare repositories at the exact gitlinks. For example the practice leg has PATH/openPractice/code/HEAD. Require self-contained objects without alternates. Keep the combined object data, refs and contracts under the 64 MiB input bound. The isolated runner receives Git data over standard input without config, hooks, checkout mounts or Git credentials.

1. Verify both gitlinks and digests with `python -B scripts/validate-pins.py`. Verify [the upstream lock](../../contracts/upstreams.lock.json) against the six local Git heads and exact schema bytes.
2. Run `python -I code/ci/delivery.py --preflight` before any acceptance run. Require the independent watchdog, blocked egress, fresh trust, teardown and expiry results.
3. Retain the 004 selection. Run `python -I code/ci/validate.py`, `python -IB code/ci/test_delivery.py`, `python -IB code/ci/test_exchange.py`, `python -I code/ci/delivery.py` and `python -IB spec/ci/test_trace.py`. In a separate isolated runner with Git, the locked profile binary, code/requirements-test.txt and the peer input on volatile storage, run `python3 -B code/route-authorization/test_isolated.py` and `python3 -B code/tests/qualify.py --peers PATH --contracts spec/contracts --profile /opt/profile`. Require the 1, 45 and 8 results in addition to the 39 and 42 Rust cases.
4. Run `python -I code/ci/exchange.py` for the isolated HTTP suite. Add `--peers PATH --contracts spec/contracts` with the six pinned read-only peer repositories for native parity. Missing peers cannot qualify parity.
5. In spec run `python -I ci/trace.py`, `openspec validate --all --strict` and `openspec validate add-exchange-runtime --strict`. Verify the assembled pins again. Review and obtain separate admission before advancing.

Stop on any mismatch. The disposable namespace must expire without a running client. Retain aggregate results only.
