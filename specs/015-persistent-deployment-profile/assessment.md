# Independent assessment of feature 015

**Historical T015 procedure.** See the [completed assessment](admission.md) for the final pinned candidate. The [standing decision](../../openspec/changes/archive/2026-12-19-add-persistent-deployment-profile/decision.md) requires a qualified security assessor independent of implementation and distinct from the primary reviewer. Conduct the assessment separately and supply separate proof for each result. The local panel and its automated checks provide supporting evidence. The reviewer must establish independence, use approved tools and report their own results. This page supplies no attestation or grant.

## Match the inputs first

The [recorded run](evidence.md#frozen-candidate-and-installed-outcomes) used the following inputs. Start by verifying the commits against the trusted local repositories. The assembly gitlinks still select the released 014 components. Selecting the assembly alone will not reproduce this run.

| Input | Measured commit or SHA-256 |
|---|---|
| Assembly | `2b5c552c544a224f56ffbf4af8c5bc80f1a952c9` |
| Specification | `e8e88e99cb04f9bd922dd3278d496653ea0aeda5` |
| Code | `6f635d503a198ea9e68a586dac65749d712334df` |
| Offline writer built twice identically | `afd77cfaaa1c380ff951cf83e9dba1d6320f00bad159d28a20eec727f2797a95` |
| Installation and control scope | `a4434e71e7bb8e5133a3e93403151888bc478a08ad17d300f5cee5607951ec23` |
| Profile inventory reconstructed from source | `e3eefdad62ff4494f33c453ab5726769b763a84ddb151fd5df8c1b1c71e31eb5` |
| Operator guide from source | `05a573310f74ce401ded439c2f7d0c343914ea967c670cbebabbbbaf744893b4` |

Specification commit `9680a8fe75d35b54c4d13632fba7338812a2c34b` added results and updated task status after the measurement. Record the actual review commits separately. Compare each later change with the measured inputs. The installation scope in `code/persistent/qualify.py` includes all three commit IDs, the payload digest and the profile digest. Even a documentation commit changes this scope. Reproduce the relevant checks on the selected revision and bind each result to the scope it actually covered. Do not copy a passing decision between scopes.

The runner reports this installation scope as `candidate`. The release record uses a different value, `readiness.fingerprint(candidate)` in `code/persistent/readiness.py`. Supply the following fields exactly as defined by that function.

| Input type | Fields |
|---|---|
| Artifact SHA-256 values | `binary`, `configuration`, `signer`, `guide`, `trust`, `profile`, `distribution`, `contracts`, `dependencies`, `mapping` |
| Git commits | `assembly`, `spec`, `code`, `chart`, `practice`, `chart_spec`, `practice_spec` |

Bind the measured installation scope, payload, peer inputs and independent observations to that release fingerprint in the assessment. Use the release fingerprint as the scope of each qualification result. Verify each proof and reviewer independently before reconciliation. A digest alone establishes neither authenticity nor reviewer independence. If any source is missing, record the gap and hold the decision.

From the selected assembly, record the output of these read-only checks.

```sh
for repo in . spec code
do
  git -C "$repo" rev-parse HEAD
  git --no-optional-locks -C "$repo" status --porcelain --ignore-submodules=all
done
git -C spec diff --stat e8e88e99cb04f9bd922dd3278d496653ea0aeda5 HEAD
sha256sum code/persistent/operator.md spec/contracts/upstreams.lock.json spec/contracts/v1/openchart-mapping.json
```

Verify both upstream assemblies, their code and specification gitlinks and the packaged schemas against the [peer lock](../../contracts/upstreams.lock.json). Verify the [mapping](../../contracts/v1/openchart-mapping.json) independently. Follow the [entry and reproduction procedure](quickstart.md) in isolated synthetic resources under the reviewer's control. A missing input, changed scope, incomplete observation or failed teardown holds the affected result. Never use shared QA, live data or a participant account.

## Synthetic run record

Use these conventions for the isolated 015 exercise. Use compact sorted JSON as in `persistent.exchange.canonical` for structured hashes. Record the seven revisions in `readiness.REVISIONS`. Use each peer's installed code gitlink for `chart` and `practice`. Keep both assembly roots with their four checked gitlinks in the peer lock. Verify the frozen installation tuple before accepting any drill, then compare its `candidate` with both measured stages.

| Input | Check before reconciling the detached record |
|---|---|
| Binary and distribution | SHA-256 of the two byte-identical writers and of the exact archive from `qualify.package`. Check the archive member and recompute `installation_scope` from the actual heads and payload. |
| Guide, profile, contracts and mapping | Hash the exact guide, rebuilt `profile.inventory`, `contracts/upstreams.lock.json` and `contracts/v1/openchart-mapping.json`. Verify the two pinned schema hashes in the installed peer packages. |
| Configuration | Hash the object with `target` from `profile.TARGET` and `limits` from `profile.LIMITS`. Verify the actual deployment settings and original and replacement resource isolation separately. |
| Dependencies | Hash the object with `builder`, `runtime`, `cargo` and `inputs` from `seal.BUILDER`, `seal.RUNTIME`, `seal.LOCK` and `seal.INPUTS` and `tools` from `service.DEPENDENCIES`. Verify the actual offline images and installed inventories first. |
| Signer and trust | Confirm the independently supplied expectations, observed release holders, signed enrollment targets and separate control of the roles. A fresh synthetic holder per set cannot stand in for one approved site release signer. |

For the synthetic record, bind the complete sequence of enrollment observations. Order the eight native drills as in `qualify.NATIVE`, with the failover replacement immediately after its original. Follow with the two trial sets and twelve simulation sets in ascending index within each stage. Each `Synthetic enrollment` line identifies the stage (`native`, `trial` or `simulation`), test, original or replacement, and zero-based set index before the redacted object. Require exactly one observation per entry, 23 in total. Check the stage as well as the set index because the two measured stages reuse the trial harness. Require the same approved release holder for the interrupted upgrade and its replacement. Distinct sets require disjoint trust. The signer digest covers the ordered list of `release_key_sha256` values, each computed over the 44-byte public DER. The trust digest covers an object with `enrollments` set to the ordered list of three-digest observation objects and `roles` set to the two `role_inventory_sha256` values in trial and simulation order. Each observation binds the signed target digest and a digest of the separately measured external services. Distinguish those external observations from the full target measured inside the isolated writer. Check the actual approvals and controls independently. The hashes alone grant no authority.

For each of the eight native peer groups, two trial sets and twelve simulation sets, compare the five individual trust values from each of three validated pairs with every earlier group in the same run. Serialize comparisons during concurrent setup. Fail on any repeated value or missing group. The replacement writer uses the existing failover peers. Verify the cumulative counts of 120 after the native drills, 150 after the trial and 330 after the simulation. Require `distinct_peer_keys` equal to 330 in the final result. Keep only the count. A changed digest of a whole installation cannot prove that every peer key changed. Reconstruct enrollment order by the explicit stage, test, phase and set labels because concurrent preparation can change output order.

Use this fingerprint for the particular synthetic record only. Fresh holders change the evidence. Never transfer that record to a different run, a site or a real release. Keep attestation, provider decisions and scope-specific review separate. Retain only redacted counts, offsets and bounded proof references. Expire exports within 30 days.

| Record in milliseconds | Meaning in order |
|---|---|
| `timing_ms` | One row per interval with sample, start and finish offsets from that stage's origin. Require 12 trial and 288 simulation rows, all inside their own five-second intervals. |
| Response offsets | Three rows for primary receipt, backup receipt and missing backup receipt. Each starts at the corresponding receiver origin and lists fault presentation, notice delivery, primary acknowledgement, escalation, backup acknowledgement and clearance. Missing events use `null`. |
| Stop offsets | From the first completed observation, record stall notice, escalation, backup acknowledgement, signed pause sent, confirmation timeout, external fence and verified cessation. Require loss of the process and database lock, unchanged witness and denial of reopening. |
| Recovery offsets and closure | The independent controller starts timing at fault injection, before waiting for confirmation of loss. Record history reconciliation and final verified usable pause against this conservative origin. Report closure after disposal separately. Require the successful native case and independent removal checks. |

## What to return

Record the reviewer's role, qualifications, independence from implementation, review date, exact revisions, approved tools and methods. Bind the configuration, guide, binary, distribution, profiles, trust and signing identities to independent proof references. Compare both the original and replacement resources. Record only redacted summaries and references. Exclude keys, credentials, payloads, identifiers and raw logs.

Use the [scenario map](matrix.md) and [local evidence register](evidence.md#015-release-responsibilities-and-control-evidence). For each scenario record an independent observation, proof reference, outcome, limitations and any open finding. Identify skipped or unobserved work explicitly. Separate failures and corrected reruns. Count overlapping checks only once.

| Scope | Observations to reconcile |
|---|---|
| PD1–PD2 | Disabled start, disjoint resources, independent release and role custody, replacement and refusal on loss of trust |
| PD3–PD4 | Actual expiry and decision limits, one writer across handoff, original native effect and receipt, separately authorized read, withdrawal, uncertain outcomes and explicit retry only after proven absence |
| PD5 | Zero-credit 12-interval trial, uninterrupted 288-interval simulation, three fresh approvals, two turnovers, native comparisons, actual clocks, positive margin, resource use and final disposal |
| PD6–PD7 | Separate alert and backup receipts, verified stop, measured recovery to pause, checkpoint agreement, prior-writer exclusion and separately approved handback |
| PD8 | Each of the eight classes in the [retention record](evidence.md#disposition-of-retention-requirements), oldest-copy deadlines, abandonment, marker checks, export expiry and missing site policies |
| PD9 | Candidate binding, evidence substitutions, provider gaps, missing site decisions and independent refusal of installation and activation |

For PD8.1 and PD9.3, distinguish observing the correct refusal from granting the missing site decision. A site can remain blocked after a successful refusal check. The [automated simulation decision](../../openspec/changes/archive/2026-12-19-amend-015-synthetic-qualification/decision.md) provides no real-day endurance, human attendance or site evidence.

## Disposition

Return the report with any findings, remaining gaps and a verifiable reviewer attribution. T015 needs the independent assessment alongside the final local checks. Q8 permits private publication only after local qualification. At T016 verify both component heads and their hosted checks, then both gitlinks, digests, workflow references and authenticated private fetches in the assembly. A skipped fetch supplies no proof. Track any unavailable optional analysis separately by provider and revision under Q10. A required failure, unresolved finding or unproven equivalence blocks admission.

Freeze the final assembly and both component commits after the pin update. Revalidate changed inputs, including the installation scope, and obtain independent assessment on those exact revisions. Keep the concluding report and Q11 disposition in a detached record keyed to those three commits and the release fingerprint. Retain the evidence links and the responsible reviewers. Do not change the reviewed commits to record their own result. Any later in-tree summary is a separate revision subject to its own verification.

At T017 apply Q11 only to the exact reviewed revisions after every condition passes. Preserve separate records for site acceptance, disabled installation and activation. No merge, archive, deployment or route change follows from this review.
