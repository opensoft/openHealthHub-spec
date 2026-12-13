# Reproduce feature 002

Start at the assembly with both components on the corresponding feature
revisions. Use Rust 1.93, the MSVC toolchain, CMake and native Git Bash on Windows. Provision dependencies
once with Cargo fetch using the crate lockfile, before generating test trust.

```powershell
$env:SPECIFY_FEATURE = '002-route-authorization'
$env:SPECIFY_FEATURE_DIRECTORY = 'spec/specs/002-route-authorization'
& 'C:\Program Files\Git\bin\bash.exe' .specify/scripts/bash/check-prerequisites.sh --json --require-tasks --include-tasks
Set-Location code/route-authorization
cargo fmt --check
cargo clippy --locked --offline --all-targets -- -D warnings
cargo test --locked --offline --test isolation
cargo test --locked --offline
```

Tests use temporary loopback sockets with generated keys. Bound the test process
to five minutes. Stop if trust, expiry or address checks fail. No site settings
are needed. Rerun the [Phase 1 suite](../001-exchange-foundation/quickstart.md)
separately. Preserve only aggregate results. No service remains after exit.
