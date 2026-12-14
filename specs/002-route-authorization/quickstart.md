# Reproduce feature 002

Start in the assembly with both components at their pins. The hosted Rust
job and the Windows check use Python 3 and Docker with Linux containers.
In PowerShell 7.4 or later with Git for Windows use the following commands.
Stop on any nonzero exit.

```powershell
$ErrorActionPreference = 'Stop'
$PSNativeCommandUseErrorActionPreference = $true
$env:SPECIFY_FEATURE = '002-route-authorization'
$env:SPECIFY_FEATURE_DIRECTORY = "spec/specs/$env:SPECIFY_FEATURE"
& 'C:\Program Files\Git\bin\bash.exe' .specify/scripts/bash/check-prerequisites.sh --json --require-tasks --include-tasks
python -I spec/ci/trace.py
python scripts/validate-pins.py
python scripts/check-phase1.py
python -I code/ci/validate.py
```

The hosted Linux job first runs `python3 -B route-authorization/test_isolated.py`
to check GNU timeout status handling. It then runs `python3 ci/validate.py`. This
fetches locked dependencies before the offline formatting, lint and build
steps. Only compiled tests and a preflight script enter the runtime image.
The supervisor must terminate a one-second probe. The real suite has a
separate 300-second deadline, no external network interface, no host
mounts, a read-only root, no capabilities, no core dumps and no log driver.
Loopback and outbound route checks run before the isolated trust tests.

For local Linux hosts with working bubblewrap user, PID and network
namespaces, the earlier supervisor is also available. Use Rust 1.93, GCC,
CMake, Python 3 and GNU timeout. Run from the assembly in Bash.

```bash
set -euo pipefail
export SPECIFY_FEATURE=002-route-authorization
export SPECIFY_FEATURE_DIRECTORY="$PWD/spec/specs/$SPECIFY_FEATURE"
.specify/scripts/bash/check-prerequisites.sh --json --require-tasks --include-tasks
python3 -I spec/ci/trace.py
python3 scripts/validate-pins.py
python3 scripts/check-phase1.py
for manifest in code/Cargo.toml code/route-authorization/Cargo.toml; do
  cargo fetch --manifest-path "$manifest" --locked
  cargo fmt --manifest-path "$manifest" --check
  cargo clippy --manifest-path "$manifest" --all-targets --locked --offline -- -D warnings
done
cargo test --locked --offline --manifest-path code/Cargo.toml
python3 -B code/route-authorization/test_isolated.py
python3 -I code/route-authorization/isolated.py
```

The bubblewrap runner builds without running tests, verifies forced namespace cleanup,
then starts a fresh namespace under a five-minute external timer. It refuses
unexpected interfaces or outbound routes before the trust tests. The isolation
binary must succeed before the authority cases run. Only the test binaries,
runner and system tools are mounted read-only. Temporary state is in memory.
The generated trust and grants expire within the process lifetime.

Rerun the [Phase 1 suite](../001-exchange-foundation/quickstart.md) against
both locked peers before admission. The code-only PR job cannot read these
private checkouts. The spec job uses the exact openxFactory lock at
`0d09ba75110c7cb69ff273926ea4de66b6beb5e0`. Run the same checks from the
spec repository with Node 22 and npm in a disposable checkout.

```bash
set -euo pipefail
export OPENSPEC_TELEMETRY=0 DO_NOT_TRACK=1
python3 -I ci/trace.py
npm ci --prefix ci --ignore-scripts --no-audit --no-fund
node ci/node_modules/@fission-ai/openspec/bin/openspec.js validate --all --strict
```

Preserve only aggregate results. Do not provision a site, reuse credentials,
archive the change or start the delivery feature on the strength of these tests.
