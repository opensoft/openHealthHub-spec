# 015 amendment · Automated synthetic qualification

**Ratified on 18 December 2026.** The [owner decision](decision.md) identifies the approved revision and authorizes continuation of T010 under the standing decisions. The proposal below records the original request. Human rosters, witness prompts and attended attempts remain retired for this simulation.

## Why

The original PD5 at `2e8695839521ebf339e2dd815c9d4b54a6fbfaa3` required a real day and a continuously attended shift. Brett requested a repeatable automated exercise of workload, authority transfer and operator response, with an explicit limit on what the shorter evidence can establish.

## What Changes

- **BREAKING for 015 synthetic acceptance.** Replace the 86,400-real-second run and eight-hour human qualification with one continuous **1,440-real-second** exercise. One elapsed minute represents one simulated hour. Three consecutive 480-second shifts use three distinct simulated operators. No human exercise of any duration is required.
- Keep 288 complete installed exchanges with independently verified native effects. Each simulated five-minute interval lasts five real seconds. A separate timing trial must establish feasibility. A missed interval fails the run.
- Require automated, independently evaluated shift decisions and separate automated alert, acknowledgement, escalation, pause, reconciliation, recovery and closure scenarios. No real operator enrollment, scheduling, manual action, live signature or operator browser is used in execution.
- Keep clinical checks, independent custody, real deadlines, exclusive writer control, safe stop, retention and independently verified disposal. Preserve the separate future site limit of eight attended hours per approved window.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `persistent-deployment-profile` · Replace PD5 and its three scenarios for synthetic qualification. Include the automated response evidence needed to exercise unchanged PD6 and PD7. The [delta](specs/persistent-deployment-profile/spec.md) targets the [unarchived original change](../2026-12-19-add-persistent-deployment-profile/proposal.md) at `2e8695839521ebf339e2dd815c9d4b54a6fbfaa3`. Read it as a proposed overlay. Preserve the ratified text and decision history. No canonical capability has been archived yet.

## Impact

The [design and change map](design.md) identify the old gates, proposed substitute, execution costs and evidence limits. After ratification and a separate instruction to proceed, reconcile the existing 015 Spec Kit records, supervisor, qualification harness, operator guide, review checks and evidence schema. No change to the constitution, peer APIs, clinical route, deployed configuration, existing releases, direct path or QA is proposed.

Only a **compressed synthetic simulation** could pass this gate. A pass establishes neither real 24-hour endurance nor human attendance, operator competence or site readiness. Owner ratification, independent assessment, hosted validation, feature admission, any real-site exercise, installation and activation remain distinct decisions. The [task list](tasks.md) records the work that would remain.
