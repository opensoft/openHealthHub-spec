# Local qualification sequence

Use the approved Linux checkout from PowerShell. Protect and inventory 002 before switching any repository. The exception applies to 015 alone. Use the exact matching branch in each leg and assembly. Retain the frozen 014 approvals and source revisions in the [decision](../../openspec/changes/add-persistent-deployment-profile/decision.md).

```sh
export SPECIFY_FEATURE=015-persistent-deployment-profile
export SPECIFY_FEATURE_DIRECTORY=spec/specs/015-persistent-deployment-profile
bash .specify/scripts/bash/check-prerequisites.sh --json --require-tasks --include-tasks
```

1. Follow the [plan](plan.md) and [common entry procedure](../../openspec/changes/verify-installed-peer-exchange/gates.md). Finish read-only analysis and record it separately. In the specification leg use the verified locked CLI in isolation for `openspec validate add-persistent-deployment-profile --strict` and `openspec validate --all --strict`.
2. Verify the [014 inputs and rehearsal procedure](../014-exchange-operations/quickstart.md), inherited stages, installed dependencies, private signatures, upstream locks and independent preflight for each topology. Exercise observer loss, emergency fencing, turnover, oldest-copy expiration and abandoned cleanup with isolated probes before suites. Stop on a gap.
3. Reproduce all 1,075 inherited checks against the original releases before modifying code. Record each group including installed scenarios. Write a failing executable assertion for each change. Verify new artifacts and relevant isolation again before first use. Pass the same assertion, then repeat regressions.
4. Qualify the new profile only on the isolated synthetic harness. Compare original histories independently. Record interruption and recovery drills apart from endurance. Require one continuous observed day with fresh shift authority, a confirmed staffed window and disposal proof. Never substitute a clock fixture.
5. Record outcomes, failures and gaps. Check cleanup and restore all 002 branches, selection, files, modes, stashes and index bytes at exit. Hold publication, admission, site activity, merge and deployment for separate decisions.

## Reproducing the first increment

Use the approved matching 015 checkouts and the entry checks above. From the specification leg run `python3 -IB ci/trace.py` and `python3 -IB ci/test_trace.py`. The latter already includes the nine 015 trace tests. Changing the mapping or its status requires a corresponding review of evidence and the expected digest.

For synthetic control tests use the pinned target image and limits from `code/distribution/sandbox.py`. Verify normal and abandoned removal, then repeat the inherited retention and boundary probe inside the test container. Stream the checked files below into an empty private directory in volatile storage with their assembly paths intact. Verify digests before import. Run the command from that directory with a 125-second external deadline and independently verify removal.

- All six files from `code/persistent/` at the tested revision in [evidence](evidence.md)
- `code/distribution/seal.py`, `code/operations/intake.py` and `code/durable-delivery/Cargo.lock`
- `spec/contracts/upstreams.lock.json` and `spec/contracts/v1/openchart-mapping.json`

```sh
python3 -IB -m unittest discover -v -s code/persistent
```

The expected local result for this increment is 29 passing tests. None of these commands installs a sender, grants service authority or measures endurance.
