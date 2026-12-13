# Reproducing the baseline

Use the recursive assembly checkout and the pinned peer setup in its README.
Use only the locked openChart and openPractice sources. Run from the assembly
in PowerShell with Python dependencies installed and Rust dependencies cached.

```powershell
$env:SPECIFY_FEATURE_DIRECTORY = 'spec/specs/001-exchange-foundation'
$env:SPECIFY_FEATURE = '001-exchange-foundation'
$gitBash = 'C:\Program Files\Git\bin\bash.exe'
& $gitBash .specify/scripts/bash/check-prerequisites.sh --json --require-tasks --include-tasks
python scripts/check-phase1.py
cargo fmt --manifest-path code/Cargo.toml --check
cargo test --manifest-path code/Cargo.toml --locked --offline
cargo build --manifest-path code/Cargo.toml --locked --offline
python -B code/tests/qualify.py --peers ../hub-peers --contracts spec/contracts --profile code/target/debug/openhealthhub-profile.exe
```

If CARGO_TARGET_DIR is set, use its debug executable. Stop on any nonzero
result. Expect 4 Rust, 45 upstream and 8 comparison tests. The upstream
runner starts temporary loopback listeners. Do not supply site credentials,
production URLs, patient input or a shared bench. Follow the assembly guide
for strict OpenSpec validation and the read-only semantic analysis. The
structural check does not replace that analysis or owner review.
