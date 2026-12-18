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
4. Qualify the new profile only on the isolated synthetic harness. Compare original histories independently. Record interruption and recovery drills apart from endurance. Require the ratified automatic trial and full simulation with independent synthetic authority and disposal proof. Never substitute a clock fixture.
5. Record outcomes, failures and gaps. Check cleanup and restore all 002 branches, selection, files, modes, stashes and index bytes at exit. Follow the [015 standing decisions](../../openspec/changes/add-persistent-deployment-profile/decision.md) for conditional publication and admission. Keep site activity, merge and deployment on hold.

## Reproducing the isolated writer and peer checks

Use the approved clean 015 checkouts and the entry checks above. In the specification leg run `python3 -IB ci/trace.py` and `python3 -IB ci/test_trace.py`. The latter includes the 015 trace checks. Changing the mapping or status requires a review of evidence and the expected digest.

From the assembly root supply the local verified bare peer directory as `PEERS`. Only use the approved offline images and pinned synthetic sources. Verify the four locked legs and the original gate and abandonment evidence before invoking the runner. Allow the real deadline and retry groups to finish.

```sh
python3 -IB code/persistent/test_qualification.py
python3 -IBu code/persistent/qualify.py "$PEERS"
```

The runner uses the selected Git revision, locked offline builds and private disposable targets. It checks target boundaries, watchdog expiry, tools and package inventory before loading the candidate. The installed drills use separate peer databases and compare independent observations. A missing observation, skipped test, substituted identity or cleanup failure holds the result. Check for surviving scoped containers after any interruption. Direct host discovery is unsuitable for these private database and peer tests. Record exact counts against the revision in [evidence](evidence.md). These runs supply no measured day, site permission or admission.

## Recovery and turnover procedure

The default qualification command above now includes the PD6 and PD7 drills. The fault is confined to an exact ephemeral target identified by the test harness. It includes an immediate database interruption and a separate simulated writer-host loss during staging. The replacement is a new container on the same kernel. PostgreSQL system identity and Linux boot identity remain authenticated inputs. A physical reboot or migration across kernels requires separate evidence. Do not modify the boot binding to make a restore pass.

Verify the old container is absent before loading the copy. Require a current witness, matching source and practice histories, two live signed writer observations with an independently checked database lock and an approved, compatible return. The measured endpoint is verified pause. A subsequent single-use signed decision and the writer's signed acceptance prove the synthetic return. Treat a missed observation, lost lock, changed journal, later revocation, partial candidate or expired handback as a hold. Keep uncertain work held. Do not try the direct path as a fallback.

## T010 · Automated qualification only

Use the [ratified decision](../../openspec/changes/amend-015-synthetic-qualification/decision.md) and [measurement contract](contracts/persistent.md). Run locked strict validation of both changes and all changes. Keep the historical live, contact and day launchers off. No operator enrollment, UI, witness prompt, human shift or real signature participates. No automatic human attendance claim is valid.

1. Verify clean selected inputs, clocks, isolation, signed releases, synthetic independent holders, external pause, abandonment and oldest-copy deadlines. Use the same isolated topology for trial and measured body. Record the exact installation.
2. Run the separate installed trial only after the entry gates, baseline and failing tests. Require exactly twelve measured five-second intervals with independent clock and native outcome proofs, one intra-window writer change and handoffs at 20 and 40 elapsed seconds. Record worst cost and smallest margin. Invalidate on non-positive margin or any missing proof. Hold the simulation if the trial fails.
3. Verify independent response, escalation, pause, handback, restart, reconciliation, fault and disposal drills separately. Count no trial or drill towards the uninterrupted simulation. Require independent synthetic approvals at offsets 0, 480 and 960. Keep all 288 exchanges inside their own intervals through real second 1,440. Report setup and teardown outside the body. No shortened run, retries on uncertainty or combined credit.
4. Deny, fence, verify cessation and removal on failure or completion. Verify stale inputs and retain only bounded aggregate evidence. No site, attendance, deployment or admission decision follows.

### Reproduce the automated timing gate

After the entry checks above, run each host suite independently from the assembly root. Use only the verified local bare peer directory for the installed command. These tests do not enroll people or send notifications outside the synthetic environment.

```sh
set -eu
for suite in simulation trial trial_boundary simulation_clock trial_clock response
do
  python3 -IB "code/persistent/test_${suite}.py"
done
python3 -IBu code/persistent/trial.py "$PEERS"
```

The last command first observes a trial-length span of real time and exits on a clock fault. It then checks the exact inputs, performs two offline builds, prepares the disabled installation and attempts the zero-credit timing trial. Clock monitoring continues through the installed work. Stop on a reversed or inconsistent clock, issuer loss, missed interval, missing proof or failed cleanup. Verify the affected process and container inventory separately after every failure. Retain unresolved effects as held. Never repeat a clinical delivery to fill a timing gap.

See the [local results and current hold](evidence.md#t010-automated-timing-and-response-checks-on-18-december-2026). A successful timing gate alone cannot authorize or launch a 24-minute simulation. The full execution path and qualifying evidence remain open.

### Clock preflight on Eagle

After verifying placement, use the selected Linux checkout via the approved PowerShell launcher. Before the installed command, the following read-only check exercises the same real clock thresholds over 90 seconds. It needs no operator input or time adjustment. Check the already-running distributions and their active time clients separately if it fails. A fresh WSL boot requires fresh verification. Keep Hyper-V synchronization intact. Never use a clock step or a changed threshold to let the trial through.

```sh
python3 -IBu - <<'PY'
import sys
import time
sys.path.insert(0, "code")
from persistent.qualification import elapsed, utc_ms, suspend_gap
from persistent.simulation import Origin

clock = Origin(elapsed(), utc_ms(), suspend_gap())
while clock.last < 90000:
    time.sleep(.05)
    clock.inspect(elapsed(), utc_ms(), suspend_gap())
print("Clock preflight passed", clock.last, "ms")
PY
```

[The Eagle correction and trial](evidence.md#eagle-clock-correction-and-t010-timing-trial--18-december-2026) cleared the initial clock blocker and produced zero-credit timing evidence. Continue to require real-time checks during every installation. The fixture has no authority to change a host's time service.
