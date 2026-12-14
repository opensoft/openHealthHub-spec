# Reproduce the isolated checks

From an assembly checkout on `004-exchange-api`, set `SPECIFY_FEATURE=004-exchange-api` and `SPECIFY_FEATURE_DIRECTORY=spec/specs/004-exchange-api`. Use the approved Docker builder, no host networking or mounts.

1. Verify both gitlinks and digests with `python -B scripts/validate-pins.py`. Verify [the upstream lock](../../contracts/upstreams.lock.json) against the six local Git heads and exact schema bytes.
2. Run `python -I code/ci/delivery.py --preflight` before any acceptance run. Require the independent watchdog, blocked egress, fresh trust, teardown and expiry results.
3. Run the inherited [003 checks](../003-durable-delivery/quickstart.md) and `python -IB spec/ci/test_trace.py`.
4. Run `python -I code/ci/exchange.py` for the isolated HTTP suite. Add `--peers PATH --contracts spec/contracts` with the six pinned read-only peer repositories for native parity. Missing peers cannot qualify parity.
5. In spec run `python -I ci/trace.py`, `openspec validate --all --strict` and `openspec validate add-exchange-runtime --strict`. Verify the assembled pins again. Review and obtain separate admission before advancing.

Stop on any mismatch. The disposable namespace must expire without a running client. Retain aggregate results only.
