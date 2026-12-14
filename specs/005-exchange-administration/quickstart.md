# Reproduce the isolated 005 qualification

In the selected assembly set `SPECIFY_FEATURE=005-exchange-administration` and `SPECIFY_FEATURE_DIRECTORY=spec/specs/005-exchange-administration`. Use the [004 private input layout and inherited commands](../../specs/004-exchange-api/quickstart.md) with the 005 selection. Never mount the checkout, attach a site, publish ports or forward Git credentials.

1. Check the ratified change, constitution, completed analysis, both assembly pins, both native schema byte comparisons, all six upstream heads and mapping digest. Run `python -IB code/ci/delivery.py --preflight` before executing any acceptance or regression suite. Require independent expiry, blocked egress, fresh trust and the controlled 24-hour and day-30 boundaries.
2. Run the inherited locked suites. Use `python -IB code/ci/exchange.py --peers PATH --contracts spec/contracts` for protocol and native parity. The exchange launcher also runs administration against real loopback services. Retain only aggregate results. Verify the Rust checks in `python -IB code/ci/delivery.py`.
3. In spec run `python -IB ci/trace.py`, `python -IB ci/test_trace.py`, `openspec validate --all --strict` and `openspec validate add-exchange-runtime --strict`. In the assembly run naming, manifest, pins and feature-path checks. Record private and hosted evidence separately.
4. Verify teardown and never reuse a run. Stop on drift, expiry or incomplete evidence. Leave the PRs open for owner disposition.
