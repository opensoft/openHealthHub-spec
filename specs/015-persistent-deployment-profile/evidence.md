# Local evidence · 015

See the [scenario map](matrix.md). Entry checks precede every suite. All execution, review, site, installation and route decisions remain open until independently demonstrated.

## T001–T002 · Sources and handoff before suites · 2026-12-17

The approved PowerShell placement check verified the existing Linux project. Confirmed 002 in all three repositories before reuse. Compared branch heads, staged state, exact index bytes, stashes, status, the ignored selection and all 13 pending file contents and modes with preservation inventory `f6adc548a4dc81fee413e5c9f85cd00f117754d35883212d3550198d4eabe21a`. Preserved that inventory separately. Brett's exception covers this feature only. No site, external access, hosted publication, integration, QA or deployment approval follows.

Checked [014 admission](../../openspec/changes/verify-exchange-operations/decision.md), local and origin branches, read-only remote heads, both merge parents, reviewed trees, component gitlinks and sorted tree digests. The starting commits were as follows.

| Repository | Main | Sorted tree SHA-256 |
|---|---|---|
| Specification | b5a253cdce06b813fb6ff5f4081872a52af9790e | 4be6e47efd042083d89db946fc5aa57bf360522b347c8f4d6e75859efa94273e |
| Code | 8cd3c3b700ad2bc496fe96891e50054d26d25513 | 60bfa6e55a4ce7e2dbb20b7f73f69c2c3b60bc535855dbaf4f8c85ed3ed7760f |
| Assembly | c6abfae00ff7b2dd02d192498c7df4a2bb533a54 | 7c11e14782c187371e81a5f5195d72715dbd2437114bf3d580cd319da05b2c59 |

The owner record at `e9beea8e7e2a5d5892a0c32e7eb5a1085efa07b4` updated the opening and closing status in the [proposal](../../openspec/changes/add-persistent-deployment-profile/proposal.md). Investigated an initial comparison against the pre-ratification text. Verified both exact records, unchanged proposal body, design and capability against `2e8695839521ebf339e2dd815c9d4b54a6fbfaa3`. Preserved all 64 prior scenarios and all five preceding designs and proposals.

Selected `SPECIFY_FEATURE=015-persistent-deployment-profile` and `SPECIFY_FEATURE_DIRECTORY=spec/specs/015-persistent-deployment-profile` with matching local branches. Completed specify, clarify, plan and tasks, both constitution checks, exact required-task prerequisite path, 16/16 checklist and [read-only analysis](analysis.md). No hook, scope or version conflicts. Validated all ten Spec Kit files, 11 protected shape files, naming, project manifest, workflow references and inherited gitlinks. Checked the base pins before advancement. Compared workflow bytes with each accepted main. An additional check for immutable Actions refs identified the inherited `actions/checkout@v4` and `actions/setup-python@v5` in the shape-protected assembly workflow. Verified its exact approved digest and both component workflows' full commit references. No drift. No change to these inherited tags. The local changes are pending independent review.

## Gate 3.1 · Independent inputs

- From the specification leg, verified the SHA-512 lock entries, 80 dependency closure and locked OpenSpec 1.12.0 archive `899c274a6451aaa6fdccf1000ac9cbe16fe67ca3842ce83e7aad9c0ee3a39072`. Read-only isolated Node 22, no external network or telemetry. Both `openspec validate add-persistent-deployment-profile --strict --no-interactive` and `openspec validate --all --strict --no-interactive` passed, 12/12.
- Matched openChart and openPractice bare assembly heads, four leg heads and gitlinks, canonical facts and link schemas and both packaged copies. Verified [lock](../../contracts/upstreams.lock.json) `e53c186cb1f8990e02f30f73f8c9572ef849363ab08d3cf1ddfc8d9712d2a78d` and [mapping](../../contracts/v1/openchart-mapping.json) `b29b3169874e0e5a372c8af6e90874ef360c635d81a443667d8891a5ee01168b`.
- Verified private release directories, binaries, detached signatures, guides and inventories for 012, 013 and 014. Original digests `2f0f6ec5669c0fd7fceace1d08de7a689c75f551ef32d69906d61f99eb9394de`, `438314fe1a577f0cac69aeb6477fa6221936284a029f9b22e95f12b3d609bda5` and `5d4e4ffdd8ec0dab3b91dc242ab5b1ca6714ce043a1d6d0ed16591b67bae83a2`. Matched 014 signer, source, manifest, launcher, guide and approval independently. No reuse of this approval for 015.
- Rechecked installed (21), recovery (23), distribution (36) and upgrade (30) source inventories. Verified 21 Frappe archive blobs, 23 peer image blobs, eight locked wheels, installed package sets, browser executable, 40/40 OpenEMR platform checks and locked dependencies. The isolated MariaDB tool reported no MAC address. The expected loopback-only network and package checks were independently verified. No change to OpenEMR eligibility.
- Matched 19 packaged exchange sources, binary hashes, recovery base layers and Rust registry closure 129/129 (`53fc6abd244cf6be295407a102333652500ffff7728719d5f49526ecfd187489`). Matched pinned builder and runtime layers, configuration, OpenSSL, libseccomp, PostgreSQL 15.20, Python 3.12.16 and independent source inventories against [inherited inputs](../014-exchange-operations/evidence.md).

## T003 · Gates 3.2 and 3.3 before suites

Completed the 18 inherited groups using [the common entry procedure](../../openspec/changes/verify-installed-peer-exchange/gates.md), [014 qualification instructions](../014-exchange-operations/quickstart.md) and the frozen releases. No suite or application change preceded entry. Rechecked the standalone and paired browser sandboxes, participant confinement, synthetic Frappe and six disjoint peer processes, private installation, upgrade, recovery and independent receiver topologies. Checked the actual namespaces and mounts, loopback and failed external IPv4 and IPv6 route lookups, no published ports, no bind mounts, fresh keys, read-only roots, volatile state, limits, independent watchdogs and normal and abandoned removal. Confirmed PostgreSQL restart and exclusion. Measured 28, 32, 28 and 40 distinct namespaces respectively across package, upgrade, recovery and observation groups per mode.

For 015 ran a separate external canary probe with the pinned runtime and inherited `ci/preflight.py` and `ci/retention.py`. First run stopped on the image's `GPG_KEY` environment name. Confirmed the immutable image configuration and public fingerprint format. Removed that name from the child environment and kept the blanket credential check. Confirmed removal after the failed probe, repeated one disposable process successfully and then repeated all modes.

| Probe | Independent roles | Distinct network, process, mount and IPC namespaces | Observed result |
|---|---|---|---|
| Normal | 16 | 64 | Fresh keys, private copies and listening socket removed. 24.45 s |
| New set and observer loss | 16 | 64 | All prior proofs refused. External observer and writer termination verified while independent pause and witness remained available. 29.11 s |
| Abandoned | 3 | 12 | Prior proofs refused. Independent 18 s watchdog removed abandoned writer, witness and receiver with volatile copies. 23.78 s including setup and inventory |

Across modes verified 35 distinct generated role keys. Probed vault, issuer, signer, installer, editor, approver, operator, both participants, receiver, witness, writer, stop authority, backup and two controls in separate processes. Each used an isolated unprivileged runtime with 768 MiB memory, no additional swap, PID limit 256, no persistent logging, no external network and private no-execute tmpfs. The canary recorded the original boot clock before setup. Copy and restore preserved the original start and deadline. Verified the earlier expiry than a new copy, rollback refusal and removal boundaries at teardown, 24 hours and day 30. Confirmed zero scoped remnants. These short probes check the environment only. No product turnover, fault recovery, attendance or endurance credit is claimed.

All entry gates passed for the unchanged inherited baseline. Recheck changed inputs and applicable probes before their first use.

## T004 · Unchanged regression baseline

After entry commit `213c72df5cc316baaf358d0c05e169c4d1bab9f2`, reproduced 1,075 distinct inherited checks under [014 counting rules](../014-exchange-operations/evidence.md) on unchanged code `8cd3c3b700ad2bc496fe96891e50054d26d25513`. No required group skipped. Repetitions, diagnostics and isolation probes receive no extra credit. No new behavior or new implementation preceded this result.

| Group | Distinct checks | Evidence |
|---|---:|---|
| Through recovery with current trace suite | 740 | Private 54, Rust 39, launchers 2, delivery 44, exchange 24, native 11, administration 35, assessment 132, HTTP 16, screen 19+10+18+24+30+11, participant 45+8, trace and paths 37+2+1, fixture 9+36+5+16, installed 18, recovery 1+4+18+6+55+1+1+8 |
| Distribution | 107 | 100 public, workflow, compiler, administration install, two-target comparison and three lifecycle checks |
| Upgrade | 137 | Workflow, 124 public, nine isolated migrations, one build comparison and two installed groups |
| Operations | 91 | 83 public, workflow, two guide checks, one reproducibility comparison and four installed incidents |

Used the [private procedure](../005-exchange-administration/private-check.md), [009](../009-participant-opt-in/quickstart.md), [010](../010-installed-peer-exchange/quickstart.md), [011](../011-exchange-recovery/quickstart.md), [012](../012-exchange-package/quickstart.md), [013](../013-exchange-upgrades/quickstart.md) and [014](../014-exchange-operations/quickstart.md) commands with feature selection fixed at 015. Replayed the predecessor trace command on a volatile Git archive of the original 014 specification. Independently verified all 244 Git blob identities. All 37 trace tests passed and 204 distinct references matched. The unmodified validator on 015 exited with `missing feature inventory` because it closes the feature list at 014. Keep this separate from the baseline. Add executable tests before extending the validator and retain its exact 014 checks.

### Interruptions and recovery of the validation environment

The first operator rehearsal did not produce an accepted report. One retry left a created, never-started station. Verified its exact random name, image, label, PID zero, empty start history, no bind mounts and no network before removing that station alone. A later attempt reported a cleanup hold. Independent removal checks passed. Diagnostics isolated a freshness refusal at `code/operations/stations.py` line 130. The observer handoff must take less than one second after receipt. Four isolated probes exceeded that bound. Linux-only PATH improved CLI latency, but an installed diagnostic still measured 1.908 seconds at one handoff. No deadline or signed input was altered. Diagnostic sessions receive no credit.

The host restarted during an earlier test batch. Rechecked the project mount, original Docker engine and image records, both upstream assemblies and all 002 preservation records. Repeated strict validation, runtime, observer, participant and browser probes and the interrupted groups. Retained release images matched. The independent 010 observer rejected a rebuilt exchange image whose Docker layers had changed. Compared exact installed package lists, configuration, executable, libseccomp, gate and fixture hashes with the retained inputs. Verified both rebuilt image layers on repetition and normal and abandoned cleanup before repeating the installation from the beginning.

| Rebuilt test image | Inventory SHA-256 | Repeated RootFS SHA-256 |
|---|---|---|
| Exchange | `46a2a817d44f07963c76153612671109c5bebc6357929ebce0e990f324dfcfc7` | `385549f64d7fa7ced416a71f77b3b9ed63a85a63772d4af5b26b881834004176` |
| Recovery | `6e3b850e8c28b53b6677d0e2a2bcfc0bccadadf98b4b73c716756edde19c62a6` | `31aa4bed55fbc43c588ecceefac0f32d7fd41890e48e7a4394f43d701b328fc4` |

### Independent readback

- OpenEMR 8.6.0 remained ineligible, zero targets. All 11 installed browser and 16 HTTP cases passed. The independent 010 observer checked all nine running containers in each of four installations. The wrapper completed in 659.355 seconds. All eight installed recovery cases passed across groups of five, two and one.
- Rebuilt from each original source twice with the pinned offline builder. Compared exact archive bytes with the retained originals. Used separate synthetic signing for the new comparisons. No old approval replaced or reissued. Verified all 129 crate hashes and both optimized binaries. All 11 distribution scenarios and 10 upgrade scenarios passed. A different signer on identical bytes was refused. Four upgraded targets reopened 21 boundaries each and verified revocation or single-path return.
- Ran the original signed `python3 -IB intake.py "$PEERS" < approval.json` separately and verified the fresh report with `code/operations/evidence14.py`. All four incidents passed in 246.3 seconds, including receipt reconciliation in generation 2. Witness SHA-256 `e1772bef49c8d20edc1319315978f35e9fa849c5d542d0cc0eab330893c8d55e`. No scoped containers remained. Timing sensitivity on a busy host remains a risk. This supplies no 015 endurance or site evidence.

## T005 · Failing assertions before implementation

After baseline evidence `9e1e935`, added ten PD1 and twelve PD2 tests and a synthetic fixture only. Compared eight sources against the frozen inputs and new digests, checked the pinned runtime, then observed normal and abandoned removal. Ran `python3 -IB -m unittest discover -v -s code/persistent` inside a private, unprivileged, read-only Linux container without network, mounts from the host or retained output. It returned exit 1, 22 failures, zero errors. The explicit module assertions reported missing `persistent.profile` and `persistent.custody`. Required behavior includes disabled intake, signed profile separation, disjoint resources, current independent role proof, denial during rotation or outage and no cached reuse. No 015 implementation existed.

## T006 · Disabled control intake and current synthetic authority · 2026-12-17

| Code test revision | Failure before the corresponding change | Code revision passing the same tests |
|---|---|---|
| `1f7cc221c2922fb2ee9aff95d361ae230757b3b0` | All 22 missing behavior assertions failed. An implementation trial still refused an unrelated fencing action after worker revocation | `d5d4253863222665878b5f684c92daa63be944d4` passed 22/22 |
| `4333927693afc5c2bfb9b1bf9881db395ebbeaf9` | Five failures in 27 tests. Rotation after revocation, clock reversal and catch-up, unavailable custody during a stop, expiry during stop signing and a replaced guide | `08430f48577a05e23988b5c8053681b4960154e2` passed 27/27 |
| `952b3a232c2bf20b99c8e837f6dbad37c649ac3f` | Two failures in 29 tests. Either authenticated reader could report revocation during disagreement and the prior worker would regain authority on a stale agreement | `c2dfd1a940c067b8002be43d26b55c1b7513c31c` passed 29/29 |

Used real ephemeral Ed25519 keys held in anonymous descriptors. Verified the separate signing domain, closed seven-member inventory, guide digest, locked inputs and target observations before returning a disabled report with zero admissions. Substitution tests verified refusal without target changes. Both readers must attest to fresh challenges before and after possession proof. Either authenticated revocation now blocks that role in the current trust context. The independent stop accepts a separate expiring challenge and cannot resume a sender.

Repeated the isolated discovery command from T005. Verified hashes for the six files in `code/persistent/`, the original seal verifier, Cargo lock, operations intake and two pinned contract files. Used the existing target profile in `code/distribution/sandbox.py` with runtime `sha256:58b2a170d8479fb2eb87cbdcb3181118705b3a8eb868ff71cd9b41cbb336a3cc`. Passed the inherited boundary probe from `code/frappe_qualification/run.py` on normal and forced expiry paths before discovery and again at test startup. Verified the input archive in private volatile storage and checked removal externally.

These checks exercise software intake, role validation and simulated topology. The two readers use separate keys in a single synthetic test process. The guide and local verifier are control inputs only. The synthetic stop callback records a request. It provides no proof of an actual writer fence. No installed 015 sender, durable witness, approved artifact, attended window or site was exercised. Keep PD1–PD3 evidence open, including continuity across restart. The 1,075 checks above apply to the inherited baseline before the first 015 code change.

## T013–T014 · Trace checks only

The independent trace portion can run before the remaining stories. All nine tests in specification revision `520fcf9bd71026c61a568b8cfc219a32670531e4` failed on the original validator. Even the valid 015 inventory stopped before it could check mutations. Specification revision `9988a414a9287a58f37742ae48b541a4fef1ff94` passed all nine unchanged. From the specification leg, `python3 -IB ci/trace.py` verified all 204 frozen references, the 17 current requirement and outcome identifiers, 17 tasks, five stories and 31 ordered scenario mappings. `python3 -IB ci/test_trace.py` passed all 46 tests including the nine new ones. Coverage includes altered assignments, source or scenario substitution and unsupported success claims. The original workflow command is unchanged.

T013 and T014 remain open for candidate evidence and distinct site decisions. All 31 scenario rows remain open. No final candidate rerun, independent assessment, hosted verification or admission is claimed. T007 starts with failing writer succession, continuity and native evidence tests. Verify all new inputs and topologies before use. Preserve 014 pins until authorized coordination.

## T007 entry · 2026-12-18

Brett authorized T007–T008 under the existing 015-only exception. Rechecked placement and the original 002 inventory before switching. Confirmed the three 014 commits listed above by remote readback. Verified local 015 assembly `2b5c552`, specification `6d4efb1` and code `c2dfd1a`, prior analysis and 16/16 checklist, both explicit selectors, preserved stashes and the unmodified 014 sources. Kept the completed T004 baseline at `9e1e935`. This continues the same feature.

Before tests verified the ratified design and capability, all 12 strict changes with the same locked CLI, protected workflows, 11 shape files, ten Spec Kit hashes, manifest, naming and both original gitlink digests. Verified 012–014 archive digests and detached signatures, launcher and guide, retained image identities, both bare assemblies, four legs, lock, contracts, mapping and 58 chart and 195 practice package members. Confirmed the builder toolchain, original Cargo lock and all 129 crate checksums using the offline compiler stage.

Reused the T003 qualified synthetic boundaries. Repeated the applicable retention, egress, isolation, watchdog and normal and abandoned removal probes on the peer and writer profiles. Verified pinned target package and tool inventory, private PostgreSQL 15 with peer authentication, no TCP listeners, local locking and committed canary survival through database restart. No application suite ran before clearance. Repeat relevant probes for changed inputs. The 010 lost-reply lookup exception does not apply.

## T007 · Test-first succession and native handoff

Code `759b87e12a4023cd5166bb1b4aefe48d3d970985` contains only the two new test files. In the isolated target, started private PostgreSQL and used Python unittest to load the 17 Writer methods and Native.test_native_commit_and_fresh_review. All 18 failed on the explicit missing `persistent.exchange` assertion before any implementation. Zero errors or skips. The first outer count check expected 17 instead of 18. Corrected that total and repeated the unchanged assertions with the same failures. No installed pair was exercised by this failing import. Cases cover actual deadline and count, restart, advisory lock conflict, checkpoint loss, grant roles, revocation, invalid inputs, historical withdrawal, proof and lease handling, single-use reads, handoff and installed effects.
