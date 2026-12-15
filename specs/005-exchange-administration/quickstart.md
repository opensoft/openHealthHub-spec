# Reproduce 005

Run in a recursive assembly checkout with `SPECIFY_FEATURE=005-exchange-administration` and `SPECIFY_FEATURE_DIRECTORY=spec/specs/005-exchange-administration`. Use the approved Docker builder and the [004 private input layout](../004-exchange-api/quickstart.md). No site, port publishing, host mounts, shared trust or Git credentials enter the namespace.

1. Verify ratification, constitution, prerequisites with tasks, analysis and both component pins. Run `python -B scripts/validate-pins.py`. Compare the six bare repository heads and four gitlinks to [the upstream lock](../../contracts/upstreams.lock.json). Compare both copies of each schema with openPractice spec. Match the lock and mapping SHA-256 values in [the entry record](evidence.md).
2. Before acceptance run `python -IB code/ci/delivery.py --preflight`. Require fresh trust rejection, blocked egress, clock limits and independent removal of the abandoned namespace. Stop on mismatch.
3. Follow the [isolated profile procedure](private-check.md) for 54 inherited cases. Run `python -IB code/ci/validate.py` for 39 locked Rust cases. Run `python -IB code/ci/test_exchange.py` and `python -IB code/ci/test_delivery.py` separately for launcher cleanup.
4. Run `python -IB code/ci/delivery.py` for 42 inherited delivery cases and two additional recovery audit cases. Run `python -IB code/ci/exchange.py --peers PATH_TO_PEERS --contracts spec/contracts` for 19 protocol, 11 native and 34 administration cases. Without both options only protocol and administration are qualified. The real lease expiry checks include two 30-second waits. Require 201 total runtime cases locally. Keep only redacted counts.
5. From spec use the locked commands below. The install directory is ignored. Then run assembly naming, manifest, phase 1, feature-path and pin validation. Inspect each hosted job and the private fetch step separately.

```text
python -IB ci/trace.py
python -IB ci/test_trace.py
npm ci --prefix ci --ignore-scripts --no-audit --no-fund
node ci/node_modules/@fission-ai/openspec/bin/openspec.js validate --all --strict
node ci/node_modules/@fission-ai/openspec/bin/openspec.js validate add-exchange-runtime --strict
```

Never reuse a retired namespace or restore to an active route. The Frappe method uses a synthetic request context and an authenticated loopback channel. This does not establish site acceptance. Leave owner admission, routing and merging for separate decisions.
