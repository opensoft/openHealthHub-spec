# Reproduce 009

From the assembly root set `SPECIFY_FEATURE=009-participant-opt-in` and
`SPECIFY_FEATURE_DIRECTORY=spec/specs/009-participant-opt-in`. Verify
[the owner decision and exact bases](../../openspec/changes/add-participant-opt-in/decision.md)
and the 002 snapshot. Check both constitution reviews and run
`bash .specify/scripts/bash/check-prerequisites.sh --json --require-tasks --include-tasks`.
Require the completed checklist and separate read-only analysis.

## Entry before suites

1. In spec run the locked CLI with `validate add-participant-opt-in --strict --no-interactive`
   and `validate --all --strict --no-interactive`. From the assembly run
   `python3 -B scripts/validate-pins.py` on the recorded base, recompute both
   sorted trees, protected files and Spec Kit manifest. Verify all private
   bare commits, gitlinks, both canonical schemas and all copies, lock and mapping.
2. Follow [008](../008-frappe-administration-screen/quickstart.md) through
   [007](../007-frappe-integration/quickstart.md) and
   [006](../006-openemr-read-assessment/quickstart.md) with 009 selected.
   Check immutable archives, platform and runtime versions and image contents.
   Independently preflight each intended isolation boundary including the
   sandboxed browser and participant process filter. Verify fresh trust,
   no external route, no host state, volatile storage, normal removal,
   independent expiry, cleanup and retention. Stop on any gap.
3. Only after all gates pass, reproduce the complete inherited commands
   including the [private profile](../005-exchange-administration/private-check.md).
   Require 432 cases and the separate launcher, observer and structural
   checks. Baseline trace tests and feature paths run separately.

## Qualification

Write and observe failing cases before each change. Run
`python3 -IB code/participant/test_run.py` for the independent launcher
checks and `python3 -IB code/participant/run.py` on the verified local exchange image.
Use only synthetic fixtures and the fixed terminal commands in the
[interface](contracts/participant.md). Verify both sides and tenants against
independent journal, policy and receiver observations. Require the named
results, redaction and removal. Repeat inherited checks and strict validation.
Run `python3 -IB spec/ci/test_trace.py`, `python3 -IB spec/ci/trace.py` and
`python3 -IB scripts/test-feature-paths.py`. Record local findings and limits.

Pins stay at 008 until separately approved publication of both legs, followed
by one assembly pin update. No shared site, QA, admission, deployment or
merge. Restore and verify the exact 002 snapshot after each run.

## Local check of the pull request workflow

From the assembly root with both 009 components selected, use the local
Python 3 interpreter with PyYAML (verified with 6.0.3). This checks the
read-only job and command order without executing workflow input. Run the
five listed commands separately from `code/` to rehearse the two jobs.
Record hosted results separately at T016.

```sh
python3 -IB - <<'PY'
from pathlib import Path
import re
import yaml

path = Path("code/.github/workflows/rust.yml")
workflow = yaml.load(path.read_text(), Loader=yaml.BaseLoader)
assert workflow["on"]["pull_request"] == ""
assert workflow["permissions"] == {"contents": "read"}
jobs = workflow["jobs"]
exchange = jobs["exchange"]
assert exchange["needs"] == "preflight"
for scope in (workflow, jobs["preflight"], exchange):
    assert "shell" not in scope.get("defaults", {}).get("run", {})
for job in (jobs["preflight"], exchange):
    assert not {"if", "continue-on-error", "permissions"} & job.keys()
    checkout, *steps = job["steps"]
    assert re.fullmatch(r"actions/checkout@[0-9a-f]{40}", checkout["uses"])
    assert checkout["with"] == {"persist-credentials": "false"}
    assert all(set(step) <= {"name", "run"} for step in steps)
assert [s["run"] for s in jobs["preflight"]["steps"][1:]] == [
    "python3 -I ci/delivery.py --preflight",
]
commands = [s["run"] for s in exchange["steps"][1:]]
assert commands[:2] == ["python3 -IB ci/test_exchange.py", "python3 -IB ci/exchange.py"]
assert commands[2:] == [
    "python3 -IB participant/test_run.py",
    "python3 -IB participant/run.py",
], "expected both participant checks after exchange"
print("Participant checks required in the exchange job")
PY
```
