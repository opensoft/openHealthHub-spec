# Local evidence · 015

See the [final admission and archive](admission.md) and [scenario map](matrix.md). The chronological entries below preserve their status at the time of each run. Site, installation and route decisions remain open.

## T001–T002 · Sources and handoff before suites · 2026-12-17

The approved PowerShell placement check verified the existing Linux project. Confirmed 002 in all three repositories before reuse. Compared branch heads, staged state, exact index bytes, stashes, status, the ignored selection and all 13 pending file contents and modes with preservation inventory `f6adc548a4dc81fee413e5c9f85cd00f117754d35883212d3550198d4eabe21a`. Preserved that inventory separately. Brett's exception covers this feature only. No site, external access, hosted publication, integration, QA or deployment approval follows.

Checked [014 admission](../../openspec/changes/verify-exchange-operations/decision.md), local and origin branches, read-only remote heads, both merge parents, reviewed trees, component gitlinks and sorted tree digests. The starting commits were as follows.

| Repository | Main | Sorted tree SHA-256 |
|---|---|---|
| Specification | b5a253cdce06b813fb6ff5f4081872a52af9790e | 4be6e47efd042083d89db946fc5aa57bf360522b347c8f4d6e75859efa94273e |
| Code | 8cd3c3b700ad2bc496fe96891e50054d26d25513 | 60bfa6e55a4ce7e2dbb20b7f73f69c2c3b60bc535855dbaf4f8c85ed3ed7760f |
| Assembly | c6abfae00ff7b2dd02d192498c7df4a2bb533a54 | 7c11e14782c187371e81a5f5195d72715dbd2437114bf3d580cd319da05b2c59 |

The owner record at `e9beea8e7e2a5d5892a0c32e7eb5a1085efa07b4` updated the opening and closing status in the [proposal](../../openspec/changes/archive/2026-12-19-add-persistent-deployment-profile/proposal.md). Investigated an initial comparison against the pre-ratification text. Verified both exact records, unchanged proposal body, design and capability against `2e8695839521ebf339e2dd815c9d4b54a6fbfaa3`. Preserved all 64 prior scenarios and all five preceding designs and proposals.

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

## T008 · Writer, native effects and corrective review

The first writer at code `d63d6c3` used PostgreSQL 15 and an external checkpoint file in the isolated target. Added two further negative tests in `fc66787` for action-only responses and refused chart acknowledgement before correcting those paths at `963bd14`. Two additional installed assertions and the initial runner assertions in `64bb3ea` failed before the relay and repeatable runner supported them. During setup two database path failures and an obsolete test total gave no credit. Corrected the private data path and totals and repeated the suites.

At `435953476ac7cad37cda6db954b05db98f1dc98b` both offline builds produced SHA-256 `8282db8f03afa19d6151199ebdfdd8f0ba0da1a96e8893328c7b5a6895f850da`. Passed 29 controls and 19 isolated writer checks including the actual 240-second deadline and three-attempt limit. Two runner checks passed. Three separately installed drills verified a committed native notification and fresh practice read after turnover, an unanswered commit held with one native receipt and no chart acknowledgement, and withdrawal of authority before commit with zero effects. Independent ledger comparisons included foreign and direct controls. These results describe this intermediate revision only.

Brett explicitly approved the local multi-agent panel for 015. Nine local reviews examined the implementation at `4359534`, specification `ead498a` and assembly `2b5c552`. This is a development review. The required separate security assessment and final candidate review remain open. At `4cdc0f93def8a2e009afa09be952ee48a9a4c2e8` all eleven new isolated regression assertions failed with zero errors or skips, and four of six runner assertions failed. At `c02de56` the practice revision regression also failed. The earlier binary accepted a constructed settlement or absence, generic approvals, a mid-signature source revocation and stale publication or release state. It did not distinguish participant revocation from unlink or preserve sufficient predecessor evidence. The controller and runner also needed bounded frame I/O, enrollment checks, immutable fixtures, safe diagnostics, exact test identities and independent completion checks.

Code `2bd8425b8cf90df82d0abee57e635ae7113ddbb6` passed 28 short writer checks including those eleven regressions, and seven runner assertions. The synthetic unit fixture can explicitly authorize a single command. Installed drills use a different key held by the external peer observer. The chart sequence is an ordering input. The practice revision is independently checked with the native status operation. No real grants, site topology, full issuance service, separately protected durable witness or endurance evidence can be inferred from synthetic keys, modeled roles or a local file.

### Repeated qualification and additional peer tests

The full run on `2bd8425` reproduced the binary SHA-256 `597dbb4892354b84fe8c7081138cb02bc4224e2596b74b69b2a63d382ef02c9d` twice. All 59 isolated checks passed (29 controls, 28 short writer cases, the real deadline and the retry series). The three installed cases passed with distinct six-site cohorts. This established the working US2 base for independent test work. The assembly remains on the original 014 pins.

Q3 authorizes checking an exact original outcome at the disposable synthetic practice for 015. The existing pinned `recovery/guarded.py` already supplies that read-only operation. It validates the original signed frame, issuer, message, binding, outcome and receipt, then uses the practice channel to return the committed answer. A separate drill retains the unresolved case. No observer writes to either peer or automatically retries an uncertain delivery.

Added two required installed drills in `7d0f79a`. Four negative runner assertions failed and the old case inventory rejected the expanded set. After implementation in `1a37f67`, nine harness assertions passed. Actual practice process termination after commit, read-only recovery, one accepted receipt, one attempt and a separate fresh read passed. The first explicit absence drill stopped before redelivery on a scheduler import conflict with the newly added recovery module. Reproduced this with the local module search path and a focused test in `8b7ca13`. The evidence group was also missing from the integrated runner. Selected the inherited scheduler by its explicit location and added the evidence group in `000b19f`. All eleven runner assertions then passed, including the separate import reproduction.

## T009, T011 and T013 · Independent failure cases

After the US2 base passed, code `04641bc` reproduced 30 failures, zero errors and zero skips in the isolated target. These consist of 14 interval and retention cases, eight monitoring and recovery cases and eight candidate and site evidence cases. T013 also uses the nine trace failures from the first increment. T010, T012 and T014 first implementation `1c05bca` passed the same 30 assertions without skips. The procedure used verified target inputs, the inherited 014 telemetry and incident modules and private volatile storage. The eight readiness cases also ran independently before the combined run.

These are boundary checks with synthetic inputs. The elapsed-time fixtures cannot establish attendance, actual grants, disposal receipts, native workload continuity, independent alert acknowledgement or a successful recovery drill. The evidence reducer consumes externally verified evidence references. It cannot authenticate reports, accept a site, sign a decision or operate a sender. Preserve all 31 open rows until their actual evidence is assessed.

## Second local review and separate drills

Code `000b19f9317ffed05bb10d398ef6aad98a181904` passed eleven runner tests, both matching offline builds, 89 isolated checks and five installed drills. Explicit retry used a pre-commit process stop, proof of absence, an expired lease, the chart's own due time, a distinct operator instruction and writer backoff. It kept the original identity through a second attempt with one native effect. The unanswered commit remained held in its separate drill.

Three follow-up reviewers checked this revision. They confirmed earlier corrections and identified additional issues with paused successors and new windows, negative tests denied too early, control loss, peer dispatch before actual approval and evidence reuse between providers and sites. Before changing behavior reproduced six isolated writer failures, three runner failures and two readiness failures. Tests are in `ac85c95`. The cold-copy preflight first verified a stopped, independently opened PostgreSQL 15 cluster copy with a committed canary and the same bounded private storage. Normal exit and an abandoned target both passed removal checks.

Code `7e74de215060b090a5b6ec34d2d4ed780eb5c569` passed the six focused writer cases, all 14 runner assertions and all 32 isolated evidence assertions. A fresh decision after expiry starts paused and requires independent resume. The writer signs accepted requests using a private per-process key. The installed relay checks that proof on the exact command before using a fresh lease, read, retry, vote or release. Negative authorization cases also exercise valid signatures with conflicting inputs. A replacement controller can verify a signed recovery point in pause against an independently retained checkpoint. A stale database copy is refused. The trust boundary is a supervised synthetic installation on one Linux boot. The observer pins the writer key over the controlled pipe. There is no cross-boot recovery authorization or permission to bypass the boot check.

The readiness reducer binds provider identity, prevents reuse of proof references across categories and binds installation and activation to the inputs they cover. The result is a gap report for externally verified inputs. A changed target, missing scope or unverified independent assessment cannot be treated as acceptance.

### Witnessed pause, escalation and shift boundaries

At `7e74de2` repeated builds matched SHA-256 `f9392583cfeb4cd230467dc120ba0736f7cf24118afb63c3f39242e86ee4838e`. All 97 isolated checks and six installed drills passed. The sixth committed a real synthetic notification and read, paused and fenced, retained a checkpoint outside the database, stopped the writer, restored a physical PostgreSQL copy, constructed a fresh controller and compared the unchanged native histories and matching checkpoint. The independent relay measured 943 ms from its first loss notification to the verified paused comparison in this one drill. The original remained stopped. No new route was opened. The controlled test excludes time before that notification. It cannot prove host-loss recovery, target throughput or a site objective.

The next red series covered three external-stop cases, one active writer ignoring an external marker, six window-authorization cases and the runner's incomplete group declarations. The first real stall test used the time before the initial storage query and failed when the sixth sample arrived just under 30 eligible seconds. Counted elapsed time from the completed initial observation and kept the threshold unchanged. The independent escalation check exercised eight real receiver samples. It withheld the primary receipt, verified the backup notification and acknowledgement, stopped only the test writer, checked release of the PostgreSQL advisory lock and denied reopen. The tests at `5bef5ef` preceded the changes at `7c19e77`.

The synthetic window guard requires distinct principals, binds fresh signed responses to the scope, window, sample and interval, and requests fencing on a gap. Its test keys and patched clock contribute zero seconds and zero intervals. The live operator, independently controlled respondents, measured resources, verification of disposal and an external watchdog remain separate inputs.

### Second follow-up and recovery evidence

At code `7c19e7721598ec46e04cef3e306d599ae34ec211` two builds matched SHA-256 `50a9ea364c07f0508c4138f350448f55ebe9d0f21d099b8dc72821e5048be831`. All 107 isolated checks, 15 runner assertions and six installed comparisons passed, including 922 ms from the cold drill's loss notification to verified pause. Three reviewers checked the earlier corrections. They confirmed the provider and target checks and found further defects in rejecting a changed witness, isolating a substituted approver, pinning the active verification key and enforcing the writer's effective expiry.

Before the final corrections reproduced a rejected recovery reopening, absence of the true signed expiry, acceptance of an unverified replacement key and missing expiry handling. Also exercised the duplicate provider proof with both names correct, which was already refused. See tests at `8eb8e43`. Before the new installed verification channel was used, an independent process in the locked, unprivileged disposable target verified the non-listening local socket marker, its single owning process and executable bytes. Verified target removal.

At `150cd8c611696a6f1fc38ae7a64672097a88f565` a failed post-open check discards the loaded state and restores the prior secret. The substituted approver is tested with an independent decision. Writer acceptance signs the earlier applicable deadline with the exact command. The relay checks that deadline and independently verifies the process and public key against the executable digest inside the current private target. The two reviewers confirmed their remaining reproductions no longer apply to the inspected paths. These are local development reviews only.

Three supplemental black-box checks passed on the same application sources and identical compiled writer. The local supplemental case digest is `3f4b7c1c3a15dee9ff728e515b34a81299dd2805c79351fa60d3c84241b929a8`. The cases were injected only into the volatile test harness and are excluded from the standard counts. An immediate PostgreSQL stop after a synthetic receipt, spent read, pause and fence recovered the same checkpoint, budgets, generation and totals in 914 ms from first confirmed loss. A substituted non-executable candidate failed enrollment before launch and returning to the original image remained paused and fenced. The independent stop capability terminated the private test writer during simulated custody loss. This subset does not establish full upgrade reversal, continued service after host loss, a separately administered witness or operational handback.

## T008 local checkpoint and final rerun for this increment

The last focused regressions are in `8eb8e438d42dfa138876c91043215e4e5f4937f8`. No new dependency or change to the 014 code paths, contracts or installations was required.

On code `150cd8c611696a6f1fc38ae7a64672097a88f565` the verified offline source input SHA-256 was `45bec35d912f0916238423fe22edc06dec29c8e924cff8f54472127623318aa5`. Both clean offline builds matched `0fbf0c3830b8c9a99aec2e11c8999a28363391e6301153243feadec6c2cfef42`. Rust formatting matched. From the selected assembly, ran the [qualification procedure](quickstart.md) using the runner's main function with private inputs and bounded diagnostics. No failed, skipped, expected-failure or unexpected-success result was counted. The complete local totals at this checkpoint are as follows.

| Evidence | Result |
|---|---|
| Runner checks | 17 passed |
| Private target | 110 passed, comprising 29 controls, 39 evidence, 39 short writer, one live escalation, one real deadline and one timed retry case |
| Installed comparisons | Six passed, comprising turnover with fresh authorized review, unresolved lost reply, revocation during preparation, confirmed committed reply after process death, explicitly authorized retry after native absence and same-boot cold recovery |
| Recovery observation | 1,138 ms from the independent observer's loss notification to a matching paused comparison on this run. This measures only the controlled cold drill |
| Specification | 46 trace checks passed, 17 requirements and outcomes, 17 tasks, five stories and 31 scenario mappings. Strict 015 and all 12 strict changes passed |
| Assembly | Existing pin and manifest checks, eleven shape hashes, repository naming, ten Spec Kit files and explicit selection verified |

T008 covers implementation and local verification of the bounded synthetic writer. It does not close the broader OpenSpec acceptance gate. The installed observer verifies a one-use signed command and the effective deadline, the chart and practice retain clinical ownership and the direct control uses distinct identities. Unresolved deliveries have no implicit retry or alternate destination.

## Qualification disposition at the local checkpoint

The current Spec Kit tasks and [31-row scenario map](matrix.md) distinguish completed implementation steps from acceptance. No mandatory scenario has been closed by changing a status label. Use these limits when interpreting the local evidence.

| Scope | Verified locally | Evidence still required |
|---|---|---|
| PD1–PD2 | Closed signed inputs and disabled report, synthetic roster, issuance and rotation checks, isolated runtime and installed peer inventory | Complete independently measured deployment topology and separation of custody, observation, administration and recovery authorities |
| PD3–PD4 | Bounded writer, signed decisions, stale exclusion, isolated approval and historical identity checks, native peer comparisons, same-boot succession, fresh read and explicit absence retry | Integrated service lifetime and management transitions, installed historical relationship and wider turnover evidence on the complete candidate |
| PD5 | Interval and shift guard tests with no endurance credit | One continuous supervisor, confirmed external observation and real-time grants, all 17,280 samples, 288 intervals and three complete eight-hour windows. Brett's eight-hour start is unscheduled. No attendance inferred |
| PD6–PD7 | Live stall drill and independent emergency termination, immediate database interruption, same-boot cold restore and substitution refusal | Full external acknowledgement and observer-loss drills with independent role holders, loss of the host, compatible interrupted upgrade, exclusive reconciled reversal and handback. Never resume with unproven authority or witness state |
| PD8 | Modeled eight-class policy and inherited copy ages, target teardown, refusal and expiry fixtures | End-to-end turnover with all actual copies, backup and marker inspection, verified expiry and stale input rejection, real site policies before any site decision |
| PD9 | Exact local per-group checks, scoped evidence reducer and targeted local reviewers | Final rerun including all 1,075 inherited checks, final local panel and a separately executed qualified security assessment. No external provider disposition or substitute assessment is credited |

The first full inherited run is pre-change entry evidence only. The final T015 rerun depends on the completed stories. The approved 015 exception under Q8 is conditional on completed local qualification. T016 has no private 015 publication or hosted result here. Keep assembly gitlinks and pins on the verified merged 014 components until that condition holds. Q10 cannot turn a cancelled optional check into a pass. T017 has no admission. There is no site decision, installation approval, route activation, merge, archive, QA change or deployment.

## T012 and T010 preparation entry, 2026-12-18

Brett continued 015 only under the standing decisions. The approved launcher verified the Linux placement. The saved 002 inventory, original indexes, stashes and ignored selection matched before selection. Remote mains and inherited pins matched the recorded baseline. Selected assembly 2b5c552, specification e6c4cb0 and code 150cd8c. Ratification, read-only analysis, 16 checklist items, explicit selection and prerequisites, strict focused and all-item OpenSpec validation, immutable images, six upstream inputs and the approved prior release inputs were rechecked before testing.

The independent target inventory, private socket, PG15 restart and cold copy canary, executable and socket ownership probe, peer packages (58 chart, 195 practice), normal teardown and abandoned watchdog removal passed. The canary copied 40,308,736 bytes with 389,144,576 bytes spare. The locked offline build and license check reproduced writer SHA-256 0fbf0c3830b8c9a99aec2e11c8999a28363391e6301153243feadec6c2cfef42 from input 45bec35d912f0916238423fe22edc06dec29c8e924cff8f54472127623318aa5. Use only synthetic private containers on this kernel. Keep disruptions separate from any interval credited to a real day. No operator attendance, grant, hosted result or site permission inferred.

### Test-first corrections and specialist review

The following are local checkpoints. Every unsuccessful test or preflight below blocked the corresponding result.

| First failing input | Observation | Correction |
|---|---|---|
| Code `ade90af`, `c5c2a86` and `34ddd98` | Five isolated failures, then missing installed coverage, unverified handback and missing measurement guards. The old monitor accepted the name of a responder. | `29333c9`, `cce7941` and `c9555d8` introduced signed acknowledgements, bounded transfer and the whole-target interruption drill. The first 30,557 ms observation lacked fresh status checks. No credit. |
| `4137473` | Interrupted copy, unrelated competitor exit and later revocation failed in the isolated tests. Host checks also exposed missing storage verification, improper stop dependencies, replay and absent handover controls. | `b0cd6aa` added private staging, independent PG and exclusion checks, responder separation and a one-use handback. The initial 26,491 ms observation predated signed status and resume confirmation. No credit. |
| `f501fe9` and the earlier pending rehearsal assertions | Six runner failures for timing, omission, resource pressure, removal and authorization. | `665e06b` and `5d89ab6` connected the disposable workload. The first installed measurement then stopped because the already-removed approval process was still in the launch inventory. No row was credited. |
| `4e84f8d` | Seven runner failures included the retired process, delayed collection and halt, early stop scope, status and return proof and expiry. An invalid version directory raised an unexpected exception. The old writer failed the new signed-status test. | `48db286` restricts the meter to the six live site processes and writer while preserving approval cleanup. It checks the complete control files, polls for lost authority during installation, signals halt before joining, verifies the signed status and requires the writer's receipt for the exact resume within the independent decision deadline. |

The approved local panel covered architecture, performance, defensive controls, QA, static analysis, integration, persistence, reliability and maintainability. The coordinator checked the revised assertions and installed cases. This was incremental review. Final branch review and the independently executed security assessment under T015 remain separate. There was no remote review request.

### Candidate and preliminary observation

The corrected candidate is code `48db286183da18dcdd9f931e1f33f78db3836bf7`. The locked source archive SHA-256 is `b2eb42b2c46c23bf62803762aee73b1324628bfc08e4d0ed5e01a3c4e9398bab`. The new offline binary SHA-256 is `afd77cfaaa1c380ff951cf83e9dba1d6320f00bad159d28a20eec727f2797a95`. The status signature binds a new challenge, the previous request digest, observed time, generation, pause, fence and checkpoint. It cannot grant a command. The old profile and prior distribution releases are unchanged.

All 17 focused checks and 42 runner checks passed. In the preliminary installed rerun the simulated loss reached verified pause in 31,643 ms. A separate measurement preflight took 66,631 ms including setup and removal. It verified one commitment, receipt, fresh review and separate control, with zero outstanding items and 4,212,310,016 bytes summed container peaks. These runs contribute zero day samples.

### T012 complete locally · PD6 and PD7 · 18 December 2026

On code `48db286183da18dcdd9f931e1f33f78db3836bf7` the first combined run stopped at cleanup for the parallel writer group. The suite failed even though all seven installed drills reported success (1,457 ms and 25,871 ms for the two recoveries). The paired cleanup exception obscured the initiating failure. No cause was established. The 41 writer tests passed separately, the isolated inventory returned to empty and the entire run was repeated with group timings and bounded diagnostic locations. No code, timeout, concurrency limit or acceptance condition changed between those runs. Only the complete repeat is counted below.

| Check on the clean code revision | Result |
|---|---|
| Runner assertions | 42 passed |
| Independent offline builds | Both reproduced the corrected writer digest above |
| Private target | 120 passed across 29 intake and custody, 47 evidence, 41 writer, one emergency stop, one deadline and one bounded retry test |
| Installed drills | Seven passed, no skipped, exceptional or missing result |
| Teardown | Scoped container inventory empty after the repeat |

The 41-case group took 167 seconds including removal. The deadline case took 243.78 seconds. The runner used the [reproduction procedure](quickstart.md), calling the same main function from the approved launcher with elapsed timers around each group. The 1,075 inherited checks belong to the recorded entry baseline. T015 still requires repetition on the final candidate.

**PD6.** The eligible stall opened at 30 seconds on the receiver clock. Primary non-response escalated to the backup with a distinct signed receipt. Wrong-role, stale and duplicate acknowledgements failed. A stopped sender was externally terminated and its advisory lock released without Frappe. During the installed loss drill the outside receiver saw missing samples at five-second intervals. After two misses the workload was unknown. The backup acknowledged the escalation, and two live, separately signed status reports and independent PostgreSQL and peer checks were necessary to clear it. The observer granted no delivery authority.

**PD7.** The observer started timing at or before disruption. An immediate PG15 interruption, crash recovery and physical copy reached the reconciled paused state in **1,647 ms**. Simulated loss of the whole disposable writer target during partial image staging reached that state on a new target in **26,228 ms**. Both were within 3,600,000 ms. The old writer container and its private storage were removed. The replacement reused the authenticated Linux boot epoch and PostgreSQL cluster identity. This exercises loss of the disposable target on the same kernel. A physical reboot, transfer to another kernel and a production upgrade have no result here.

The independent comparison covered one mediated commit, one accepted native receipt, one consumed review read, one attempt and zero pending items for each recovered binding. The external witness, current grants, generation, budgets and peer histories matched. No acknowledged effect was lost or duplicated. The disjoint control committed a different notification. Foreign and billing state stayed unchanged. Conflicting checkpoints, a later revocation, lost authority, spent requests, uncertainty and a missed deadline all hold the affected path. A partial binary could not launch. The return used the same approved synthetic writer image under a fresh worker generation. A competing writer was excluded and the successor remained paused pending a separate one-use, generation-specific decision. Resume required a signed acknowledgement from the new writer before final fencing. No reversal used 0.14.0. The installed lost-reply, revoked-grant, supported confirmation and explicit retry cases ran separately from these recoveries. These are synthetic observations only. No grant, site approval, hosted result or final admission follows.

### T010 preparation · two real intervals · 18 December 2026

On `48db286183da18dcdd9f931e1f33f78db3836bf7` the independent rehearsal invocation followed the seven disruption and control cases and confirmed empty inventory at entry. The 42 host tests passed and both offline builds reproduced the corrected binary. The same qualification main function ran with rehearsal enabled for **600,001 ms** and collected **120 of 120** five-second samples. It held one observer process across two fresh installed sets. The signer fixtures did not represent Brett or an independent shift grant. The qualification clock remains at zero.

| Five-minute interval | Mediated commits | Verified receipts | Fresh reads | Disjoint controls | Workload including removal | Sum of memory peaks | Backlog | Memory-limit events |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 1 | 1 | 1 | 1 | 62,502 ms | 4,197,683,200 bytes | 0 | 0 |
| 2 | 1 | 1 | 1 | 1 | 71,099 ms | 4,196,339,712 bytes | 0 | 0 |

For each set, the temporary approval process exited and its removal was verified independently of the six live site processes and writer. Each set supplied signed pause and fence receipts and all seven subsequent container absence checks passed. The final scoped inventory was empty. The peak column adds the seven cgroup high-water marks. It is neither simultaneous consumption nor evidence of maximum throughput. Keep application capacity evidence and the full PD8 disposal proof open.

**No qualifying interval or shift claimed.** T010 and OpenSpec 4.3 remain open. The [day handoff procedure](quickstart.md) identifies the remaining work. Connect an independently observed full-day supervisor to the actual grant, presence, stop and turnover checks. Demonstrate independent disposal, continuity, saturation and refusal measurement throughout the day. Confirm external role holders, including two distinct synthetic operators, independent attendance observation, emergency stop ownership and backup response. Coordinate Brett's eight continuous hours and exact UTC bounds once these inputs are ready. Obtain all three fresh window decisions at the appropriate boundaries. No dates are reserved. No authority for QA, merge, deployment or live activity was used.

## T010 day supervisor entry · 18 December 2026

Brett continued T010 under the existing decisions. The checked Linux launcher returned the authorized project root. All three main refs matched the frozen remote commits. Before selecting 015 the 002 heads, index bytes, pending file hashes and modes, ignored selection and stashes matched. Selected assembly `2b5c552`, specification `fad116b` and code `48db286`. The ratified design, scenarios, analysis and previous 1,075-test entry baseline remain applicable. All 16 checklist items, prerequisites, core digests, pins, manifest, naming, focused and all 12 strict validations passed. The spec-driven change has 11 of 18 governance tasks recorded complete.

Before this suite the signed 012–014 inputs, prior archives, tree digests, six reference images, six upstream revisions and 58/195 peer packages were verified. The executable and process marker, private deployment probe, abandoned removal, peer watchdog, memory readings, boot clock, loopback, non-inheritable role channels and parent-loss exit were checked. The locked writer reproduced `afd77cfaaa1c380ff951cf83e9dba1d6320f00bad159d28a20eec727f2797a95`. There were no surviving test containers. Keep the existing direct path, QA, publication, deployment and site controls separate. No operator or shift credit comes from these checks.

### First failing assertions

Before implementation, code `542793d63dd664a3f5c5589edaa09d5bffc8fcbf` produced 11 failures, zero errors and zero skips in `code/persistent/test_day.py` on the same host as the installed runner. The full-day entry point was absent. Cases require distinct signed grant channels, separate presence, a real unbroken clock, complete witnessed handoffs, synchronous refusal on authority loss, application-level load measurements, an independent watchdog and positive closure of every cohort. No simulated case may create elapsed credit.

The first 11 controller assertions passed. The next integration checks at `8131e22` produced nine additional failures in 20 tests with zero errors or skips. Missing paths included external control channels, observation of controller loss, load and removal proofs, scope binding, late completion refusal and the actual worker grant deadline. The failing assertions preceded their implementation.

### First installed measurements and further failing assertions

On code `022bec0` all 20 day checks and 42 host checks passed. Disconnecting the controller from a live isolated target led to independent removal in 687 ms, before the 35-second target timeout. A separate measured cohort finished in 63,804 ms with one mediated commitment, receipt, fresh read and disjoint control. It reported 4,206,985,216 bytes of summed cgroup peaks, no remaining backlog and no refusal. These checks used no day authorization.

At `5ade1f3` six of 27 checks failed before the next change, with no errors or skips. An absence check alone could credit an unseen population. The signed message also needed to bind the whole roster. Further cases required an isolated, non-convertible rehearsal protocol, bounded health samples and safe handling of a completed measurement near a pulse boundary. A seventh new test confirmed that the existing clock check rejected a bad start before requesting a decision.

### Day preflight and local panel · 18 December 2026

The initial controller integration at `e897364d381ed43b4421c3329774e13f367d8bb3` passed the first 27 checks and collected 120 samples in 600,000 ms. Both sets closed and the final scope was empty. It used the earlier succession workload. The panel found it unsuitable for an uninterrupted day, so discard those observations for day readiness. Qualification credit remains zero.

With Brett's existing panel authorization, reviewed as a local branch against `origin/main` at `8cd3c3b700ad2bc496fe96891e50054d26d25513`. Focused on T010 from `48db286` through `e897364`. The coordinator and nine read-only specialists covered architecture, performance, control conformance, QA, static quality, API contracts, data integrity, reliability and maintainability. This is a focused local review. It cannot substitute for T015, independent assessment, hosted checks or owner admission.

The 18 new regression cases failed on the unchanged implementation, first in memory to preserve the rehearsal revision, then from the identical file at `31acc21ec25b4aef9fd72b1801b19a7705f7b17d`. The file digest was `38a4cbbb82d7be27a5840e3f693462c8fac0ce7af7c28111343da1835fcc419b`. Both executions had 45 cases, 18 assertion failures, no errors and no skips.

| Finding | Correction and verification at `0c759147ddc7390d6ac59337e1407e7cdb022370` |
|---|---|
| Late controller start, stale renewal, pending interval and permit overruns | Enforce both signed UTC and boot-clock limits. Reject overdue work before renewing. Bound the permit delivered to the practice by the current observation. Exercise late startup, withdrawal, observed versus scheduled close times and all three handoffs as sequencing tests. |
| Incomplete role channels or wrong rehearsal boundary | Validate the full channel set before changing its state. Challenge each future roster for reachability only. Accept the last timely measurement after sample 120 and refuse any extra pulse. |
| Existing or replaced target, blocked inspection and partial stop | Arm only after absence. Observe and pin actual identities before accepting removal. Monitor control loss during inspection. Stop eligible targets independently and hold any incomplete cleanup. |
| Restart inside endurance, unverified decision counts and inferred capacity | Use a dedicated single-process measured case. Verify signed admissions, leases, votes, settlements, reads and releases against budget and independent peer outcomes. Count native completion times and actual reservations. A separate regression denies a second reservation before forwarding. The isolated writer suite exercises the 64-decision limit separately. |
| Backlog can stall while signers remain responsive | Bound eligible work by progress. At 30 seconds stop the run and emit a separate incident. Challenge the backup on absent primary acknowledgement. Two healthy observations for alert clearance remain a separate recovery check. No clearance can restart an invalid day. |

The corrected code passed all 45 day-control and 42 existing host checks. In separate disposable drills, controller disconnect to confirmed removal measured 492 ms. Independent heartbeat expiration to confirmed removal measured 526 ms. Both inert targets returned 137 before their own 35-second timeout. A focused measured workload with a local lease fixture finished in 67,519 ms. It confirmed one commit, receipt, fresh read and disjoint comparison, six authenticated decisions, no final backlog or refusal and complete removal. These focused trials prove neither a window grant nor continuous attendance.

### Real deadlines, clean repeats and clock qualification · 18 December 2026

The suite at `0c75914` correctly refused the valid resume after an existing two-second test grant ran out. The focused local reproduction measured the valid request **63 ms beyond expiry**, even in isolation. An additional delayed run failed at the same assertion. Test-only `babef0e` reserves ten seconds for the signing round trips, checks that a successful resume preserves the original grant end and explicitly waits for the real deadline before testing refusal. The ordinary and delayed repetitions both accepted the valid resume, denied the substituted authority and refused the post-expiry check. No runtime expiry, retry or safety limit changed. The full repeat passed 120 isolated tests and seven installed cases. Cold and replacement recovery measured 1,413 ms and 25,818 ms to verified pause.

Two fresh uncredited preflights then stopped independently. One rejected a clock discrepancy after one measured set. The other rejected an acknowledgement at the signed-deadline check. Both cleaned up. Three tests failed on `bbde5ea` before the timing correction in `1c49f64`. Wait for an adequate observation interval before taking a new job or starting a fresh review. Require live observation even after signature verification and preserve the original acknowledgement end. Never issue a second delivery to resolve an uncertain response. All 48 controller and 42 runner checks passed. The repeat passed 120 isolated checks and seven installed cases with teardown. Cold and replacement recovery measured 1,657 ms and 25,905 ms.

A separate Linux probe saw 1,565 ms divergence from UTC over 120,029 ms of guest boot time. A read-only comparison across Windows and the guest recorded the following independently sampled deltas. The pipe has scheduling latency.

| Source | Elapsed milliseconds |
|---|---:|
| Windows stopwatch | 98,540 |
| Windows UTC | 98,530 |
| Linux UTC | 98,552 |
| Linux unadjusted monotonic clock | 98,558 |
| Linux boot clock | 100,009 |

At `d57a3d2` seven new assertions failed in 55 cases before changing the observer. The boot clock could advance qualification faster than the independently measured day. On `d19ef93da10080f4b9302b8b8ba2187732dcfe4e` all 55 passed. Use unadjusted monotonic time for the independent observer, compare to UTC on every pulse and monitor the boot versus monotonic gap separately for suspension. A timer wake-up alone cannot establish elapsed time. Preserve the existing one-second UTC discontinuity limit. Keep the sender, watchdog and disposal upper bounds on their original boot-clock deadlines. Translate only the remaining duration, cap each permit at issuance and recheck on use. No workstation settings changed. The deadline and handoff fixtures cannot supply day evidence.

### Owner coordination

Brett designated `engineer001` as the independent attendance witness and local coordinator, with separate role controls. This records the assignment only. Verify the actual handoff, readiness and control separation with that coordinator outside the subject. No local endpoint, enrollment, grant, attendance or schedule follows from a name. A fixture-only connectivity check exchanged 22 non-authorizing readiness proofs and closed all 22 channels without opening any window. Require the real roster and independent observation before proceeding. No external contact was made.

### Final local preflight for T010 · 18 December 2026

| Frozen input to the observed rehearsal | Revision |
|---|---|
| Assembly | `2b5c552c544a224f56ffbf4af8c5bc80f1a952c9` |
| Specification before this result | `7b4a0b2c34db78f1d00572e26d5df21c6324fb81` |
| Code | `d19ef93da10080f4b9302b8b8ba2187732dcfe4e` |

**Separate checks.** All 55 day-control tests, 42 runner tests, 120 isolated tests and seven installed drills passed. The latter covered the standard comparison, lost and recovered replies, revocation, explicit retry, cold restore and failover. Two offline builds reproduced the same locked writer. Recovery reached independently verified pause in 2,236 ms for cold restore and 26,449 ms for simulated host loss. A separate stop-only process confirmed target removal in 494 ms on control loss and 622 ms from heartbeat expiry. There were no surviving scoped containers before the measured preflight.

**Measured exercise.** A new invocation of the installed `check_day` entry point used one supervisor, seven separate private preflight responders and two sequential sets. Diagnostics observed clock deltas and the redacted cohort returns without supplying any time or authorization. The raw observer measured **600,000 ms** for **120/120** samples. Maximum sample lateness was 72 ms. Maximum absolute UTC difference was 117 ms. There were no missed intervals. The independent stop process verified both populations and their absence. Controller and signing processes exited. Scoped container inventory was empty.

| Interval | Whole set including removal | Admission to native confirmation | Sum of memory peaks | Peak pending | Peak accepted commits in a second | Highest decisions per sender | Capacity refusals |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | 73,844 ms | 1,228 ms | 4,203,212,800 bytes | 1 | 1 | 6 of 64 | 0 |
| 2 | 71,170 ms | 1,048 ms | 4,204,867,584 bytes | 1 | 1 | 6 of 64 | 0 |

Each set verified one mediated commitment, its native receipt, a separately authorized fresh read and one disjoint comparison. Both closed with signed pause and fence evidence and zero outstanding work. The peak memory column adds independent high-water marks. The small offered load gives no site capacity guarantee.

**Disposition.** Rehearsal credit is zero. T010 and OpenSpec 4.3 remain open. Require a verified coordinator handoff, separate presence control, distinct independently controlled synthetic operators, live role decisions and separate checks of external observation and escalation. Recompute the installation scope on the exact inputs before starting. Require three fresh eight-hour grants, one independently witnessed human window, observed turnover, 17,280 timely samples and all 288 complete sets in a single 86,400-second run. Preserve original copy and export deadlines. T015 independent assessment, full inherited validation, publication, hosted checks, admission and site acceptance remain separate. No QA, live, merge or deployment authority was exercised.

Focused and all 12 strict OpenSpec validations passed, as did the 46 trace checks. Coverage retained 31 scenarios, 17 FR/SC identifiers, 17 mapped tasks, five stories and 204 distinct evidence references. All ten assembly core digests, prerequisites, naming, manifest and existing release pins verified. Assembly pins remain unchanged pending qualification. The two proposed dates are availability requests only. No start or booking was made.

### Immediate local handoff entry · 18 December 2026

Brett superseded Monday availability with a request to start as soon as safe. Brett and engineer001 reported being present together on Eagle. Plan for the first shift to be attended. There was no scheduled or credited start to backdate. Keep engineer001's coordinator control distinct from the human attendance witness and Brett's operator control. The desktop check found a shared interactive session. A shared login and self-reported names cannot establish independent control of the live channels.

Confirmed the approved placement, exact 002 inventory, verified three remote main heads and matched selected 015 revisions `2b5c552`, `a3a0e04`, `d19ef93`. The ratification, prior 1,075 checks, Spec Kit selection, checksums, 16 checklist items, gates and protected pins remain applicable. Strict validation passed for this change and all 12 changes. Repacked all 80 npm archives from local cache using their exact lockfile SHA-512 checksums, normalized headers and no lifecycle hooks. The resulting local 1.12.0 tool bundle has SHA-256 `7de1b457e7292e7eafae1f15e80f6347fcff9d77d8b728067b487ad2ad8c1854`. This is a different archive encoding of the locked dependency set.

Before new tests reconfirmed six pinned images and six peer commits, private PostgreSQL 15 and restart, abandonment, marker ownership, both package sets, outbound isolation and independent cleanup. Reproduced the locked writer. Verified Windows interactive desktop and STA availability for human prompts. Do not change local accounts, machine settings, network services, QA or the direct route.

### Immediate local contact sequence · 18 December 2026

Code `9a1b4fa80b06265b41aba66311a2ccad3e7284c0` produced eight failures with no errors or skips before implementation. The cases cover role separation, restricted purpose and input shape, fresh challenge, expiry, rejection, signing-key mismatch, failed confirmation and actual private socket exchange. The implementation at `66087cef2dda511e6ff1d5a6fa5b462e3f5416ad` passed the same eight cases. It adds a local contact procedure and a separate readiness-only channel verifier. No qualification or grant behavior changed.

Against assembly `2b5c552`, spec `9cdb451` and code `66087ce`, an interactive handoff opened at 16:04:56 UTC (08:04:56 Pacific). Each of three private child processes created a distinct ephemeral signing identity. The Windows dialog defaulted to no approval and required a manual choice. Three responses arrived in order in 23 seconds. All three detached signatures verified over separate role messages in a non-authorizing domain bound to the installation scope, role set and fresh contact nonce. All child processes, dialogs and sockets closed. There was no listener, profile login, persistent key, transfer to a participant, or clock credit. Separate fixture-only tests exercised 22 signed readiness responses for an attended first slot and closure of every endpoint. Those fixture keys cannot supply an independent live enrollment.

All 8 contact, 55 controller, 42 runner and 46 trace tests passed. Focused and all twelve strict OpenSpec validations passed. Existing release pins, naming, assembly manifest, all ten core digests and selection verified. The last 120 isolated tests, seven installed drills and 600-second preflight were on the earlier code `d19ef93`. This handoff did not repeat or promote them. Revalidate the exact candidate at actual enrollment.

**T010 and OpenSpec 4.3 remain open.** The owner replaced the Monday plan with immediate first-shift availability on Eagle. The two people reported being physically present and sharing a Windows login, keyboard and mouse. They have distinct Comet profiles. The host check established one interactive Windows session and found no independent account under the role label. The contact protocol verifies transient responses. It cannot establish who operated either control, continuous observation or independent custody of live channels. No qualifying window was opened, no grant was issued and no time was backdated.

### Locked-profile contact follow-up · 18 December 2026

Brett confirmed that both people use Eagle, each Comet profile has independently enforced access, and neither person can use the other's control without approval. This is the owner's account of custody. The browser protocol only verifies signed contact and overlap. It does not inspect browser credentials or assert identity from a profile label.

Before browser use, verified the Windows Node 24.11.1 binary, a synthetic non-exportable signing key, local loopback binding and closure. Seven JavaScript contract tests failed before implementation. Four adapter checks failed before the adapter was implemented. Repeated the same failures from code `97072d05af3bb7171f52bde62d93604aa5915664`. All eleven passed at `2e02f662d1d64f200df97be543ca3b90b4e0d866`. A separate test traversed both challenge rounds, rejected an outside origin and verified the content policy. A fresh cancellation test produced no confirmations and closed the helper.

The interactive run used the browser program in memory before committing it while the prior installed test revision remained frozen. Its SHA-256 `fb0d5e96018cc202ed0647effc45798b0eecc543af2c622caf79102ae2ce0edd` matches the committed script. The initial check expired without complete proof. Its result was discarded. The new run used a fresh origin, new scope and fresh keys. Brett reported both tabs confirmed. Independent process readback verified all three different role keys over both rounds, positive overlap and clean closure. Only the local contact domain was signed. The later reusable Python launcher was verified separately. No claim that a person attended a full window follows from the responses.

The regular suite on `66087ce` passed all 120 isolated checks and seven installed cases. Cold and replacement recovery took 2,975 ms and 26,638 ms to independently verified pause. All scoped containers were removed. The browser check added only standalone host-side files and tests.

**New preflight at `2e02f66`.** Assembly `2b5c552` and specification `0418b65` were selected for the repeat. The two-set run passed 120 samples in 600,000 real milliseconds. Worst lateness measured 12 ms and maximum UTC disagreement 346 ms. Each set had one verified mediated commitment, receipt, separate read and direct control, no final backlog, six signed decisions, no refusals and confirmed pause, fencing and removal. Setup through removal took 71,443 ms and 66,138 ms. The largest sum of memory peaks was 4,199,329,792 bytes. The controller verified closure. The scope was empty.

**Qualification remains held.** The temporary Windows contact listener is closed and no browser contact keys can authorize a day. Neither the native prompt nor the separate Comet profile check supplied a live day channel. No independently enrolled live roster, fresh shift authorizations or sustained human presence were verified. Connect separately controlled issuers, both synthetic operators, independent outcome observation, operator and presence controls and stop and backup response through the authorized private channels. The real run needs an agreed new start, the complete 86,400 seconds, verified shift boundaries and all 288 measured sets. No attendance credit, admission, publication or site action.

### Automated T010 entry · 18 December 2026

Brett ratified `09949cb2ee0f32c92348c8d60dfc76ba7dcee091` and authorized T010. Receipt `a5ef202` and aligned documents `dd5e877` replace only synthetic criteria. The historical attended, browser and live handoff entries above are superseded and supply no credit. Existing 015 checkout exception and 002 inventory verified before selection. No attended controls were started.

Before suites, verified actual three main heads and sorted trees from T001, original workflow bytes, six private heads, both gitlinks per peer, locked facts and link schemas and packaged copies through installed inputs (58 and 195), original mapping, OpenEMR source digest, image identities and original 012–014 release inputs. Reproduced 014 bytes twice, checked independent approval and guide. Rechecked runtime and builder package and tool inventory, 129 crate hashes, isolated Rust build and writer `afd77cfaaa1c380ff951cf83e9dba1d6320f00bad159d28a20eec727f2797a95`. Verified isolated PG15 restart, 40 distinct namespaces per topology, sender loss, normal and abandoned teardown, private peer roles, participant confinement, standalone and paired browser sandbox, network and retained-copy boundary probes. No scoped survivors.

Read-only analysis is recorded separately. Repacked 80 locked offline OpenSpec dependencies with verified integrity. The focused parent, amendment and all 13 changes passed strict validation before suites. The amendment depends on the still unarchived capability. Do not archive it in isolation. The parent now contains the exact replacement. No archive or admission. All ten Spec Kit core files and 11 shape copies, component digests, pins, manifest, naming and task prerequisites verified. Recheck each changed input before its first use.

## Automated qualification entry baseline on 18 December 2026

After gate record `e7e3691`, replayed all 1,075 inherited checks from 17:56:35 to 19:07:03 UTC before changing test or implementation code. The original 014 inputs above were used for release validation. Verified all archived spec members against Git, the exact merged code tree, two builds for each release, independent incident and native observers, and removal between groups. The 015 checkout returned to `86b73e1` with no scoped workloads. The original count breakdown above applies unchanged (740 + 107 + 137 + 91). All 14 serialized groups exited successfully. No skipped required group or credit for reruns, preflights, setup or 015 simulation.

| Replay group | SHA-256 of transient combined output |
|---|---|
| spec | `0828092b29a8712b2010f878f63ab55b19e63a711585141101cdaff7adba4a9d` |
| trace | `d5b159200d59cb7d4efd17257d7ff928f780013c18e8ecdb746cfbc39ba9858a` |
| foundation | `bfc98c331dd316d2d6d9a156ae9a5e18141fd6b2ecea0ffc080cc088f65bd2d6` |
| queues | `f8dd0566ee4072bddceca7dff22ca960a5312946597def5578fcfc1406d89176` |
| assess | `0b5d4f6b846a252bc51cc72b2d3a119fc83d84f65e145e78446fed7fb327f7af` |
| participant | `e67762d651dce9576c091cfc07f87e2d0ebc3c4aa678ccbf5bd66f4e677aa190` |
| screens | `2c4ab4bea5b8310bf4d47a135c2ff68de32e5a6d140b629ef0cf14a7d5601110` |
| service | `ae0f309c0d8a8058b5b2d03696cfb21aa43b04011becd7abbdbc5b9890ad0a1c` |
| migrate | `f2cd31352e0787cdad18c460e4cc1f06d1b6c54c7bdf2db05569d0d9a35c0906` |
| fourVerified | `c8bc760c969760bc92f51c7ae720e4e9ff636b12ab69a045c65b0e5c04e043dc` |
| independent | `7d6c402110fddc922886accbea91931ba4324f098694f75cf9ec3cea42a893c8` |
| build12 | `ee91f86aaefdb7522375cc8a851a7f7584683a44ba42c6340026444b18879943` |
| build13 | `2bde2038db5be8b600ecc23c4b958e29a56c989f7a85a0e271cb7b69419eb6ce` |
| live | `63033d2f1e904e9d7c48ea73796691349a76af7113b41180b59934e63f6564d7` |

## T010 automated timing and response checks on 18 December 2026

Brett ratified the [synthetic amendment](../../openspec/changes/archive/2026-12-19-amend-015-synthetic-qualification/decision.md) at `09949cb2ee0f32c92348c8d60dfc76ba7dcee091`. The separate [baseline record](#automated-qualification-entry-baseline-on-18-december-2026) precedes these changes. Use the same 015 branch in the three approved checkouts. No operator browser, attendance workflow or historical day launcher participated.

The first updated specification checks at `3a10a54` observed seven failures in 49 tests. The old rule still required the earlier source and 31 scenarios. After `fb3244c` all 49 passed. Trace binds both source digests and the scenario map, with 37 scenarios, 17 covered FR/SC, 17 tasks, five stories and 204 inherited references. No qualification follows from tracing.

### Assertion record

Each named case failed before the corresponding implementation and passed afterward. Names below omit the common `test_` method prefix. The first two groups failed on missing components. They are local assertions, not installed results. The boundary group originally raised an error on expected retirement. Its revised assertion failed explicitly before any fix.

| File under code/persistent | Failing tests | First passing implementation | Count | Cases |
|---|---|---|---:|---|
| `test_simulation.py` | `37b2b13` | `9cdda33` | 14 | `three_exact_shift_bounds`, `twelve_real_intervals_no_credit`, `missed_reordered_replayed_or_spliced`, `real_half_open_deadlines_and_samples`, `missing_receipt_read_direct_effect_or_backlog`, `duplicate_native_ids_or_direct_reuse`, `unsafe_handback_or_wrong_window`, `no_partial_or_undisposed_run`, `day_classification_and_writer_cutoff`, `no_clock_scaling_reversal_or_suspend`, `no_human_or_shared_controls`, `distinct_holders_and_withdrawal`, `premature_handover_and_replay`, `cross_role_generation_and_scope_substitution` |
| `test_trial.py` | `37b2b13` | `93414d7` | 7 | `no_attended_entry_point_or_time_controls`, `target_exercises_the_same_installed_sequence`, `deny_without_an_installed_trial_and_drills`, `disjoint_direct_counters_and_no_billing_changes`, `cumulative_receipts_and_fresh_read`, `missing_role_fails_before_effect_or_release`, `writer_must_retire_on_earliest_bound` |
| `test_trial_boundary.py` | `0de8fad` | `e3165c9` | 5 | `accepted_proof_takes_its_time_from_the_real_clock`, `no_gap_between_intervals_can_grant_access`, `retiring_authority_cannot_act_or_break_terminal_verification`, `failed_transition_never_permits_followup`, `expired_guard_stops_renewal_while_waiting_for_the_next_step` |
| `test_simulation_clock.py` | `ee7cb31` | `34c007e` | 5 | `observed_utc_rollback`, `raw_rollback`, `suspension`, `excessive_utc_drift`, `missing_sample` |
| `test_trial_clock.py` | `d21a1f1` | `e0a2b83` | 4 | `no_installation_after_guest_utc_reversal`, `clock_loss_between_work_and_response_stops_the_watchdog`, `expiry_has_a_distinct_bounded_reason`, `withdrawal_has_a_distinct_bounded_reason` |
| `test_response.py` | `a2f6eb1` | `f67eed4` | 4 | `expiry_even_when_poll_is_delayed`, `proof_crossing_deadline_is_stale`, `backup_failure_survives_two_healthy_observations`, `automated_responsive_and_unavailable_cases` |

The warm path keeps the same PostgreSQL process, pinned clinical inputs and isolated six-peer set. It requires a new visit, ordered writer decisions, native source and practice history, a fresh separately authorized read and a different direct commit on each interval. It requests new worker keys every two intervals and checks signed pause and fence receipts, prior counts and the persisted checkpoint. Seven independent private processes for each of three synthetic windows hold separate volatile keys. Closure requires signed predecessor evidence. A report or unit fixture cannot start a credited body.

### Installed attempts and denial

All attempts below used assembly `2b5c552c544a224f56ffbf4af8c5bc80f1a952c9` and specification `fb3244c20fefc91c697496cec476f68f3c055430`. Each new attempt starts with a new disposable installation or stops before setup. No carryover, uncertain retry or catch-up. All supplied zero credit. Elapsed command seconds include build and cleanup.

| Code | Command seconds | Result |
|---|---:|---|
| `93414d7087969ce1c3b94511ba4d5dbd199d0c9d` | 145.38 | No full interval. The first acceptance callback lacked its real timestamp. Corrected in `e3165c9` along with between-interval denial and bounded retirement. |
| `e3165c98dbfcbf0a12be71452f18d0c7de0c10a0` | 173.66 | Seven complete intervals, including the first 20-second handoff. Interval eight failed the clock check before its native sequence. The original combined check cannot distinguish which clock failed. |
| `34c007e7545e3946bfed52b5289d25b30b7f4c48` | 176.36 | The supervisor denied continuation during the first committed-history check. The clock classifier recorded no fault. This revision could not distinguish authority loss from expiry. No claim of delivery resolution or throughput. |
| `e0a2b833fe733638001eb26627f54357a9ade621` | 2.90 | The new pre-install check observed a UTC reversal. Last good real offset 2,490 ms. No roles or workloads launched. |

For the seven complete intervals the measured margins to the fixed right boundary were 592, 1,561, 1,940, 1,834, 1,744, 1,802 and 1,638 ms. Worst time from scheduled start through completed proof was 4,408 ms. These are partial diagnostics only. No second handoff, terminal reconciliation or complete 12-interval margin record was proven. Each exit verified absence of scoped containers, synthetic role and guardian processes. Negative inventory alone does not prove a successful handback or the full PD8 disposal obligation.

### Independent timing evidence

An isolated 600-sample comparison saw guest UTC step backward 412 ms between adjacent observations. A separate PowerShell and WSL comparison over 901 readings produced the following real elapsed observations. Windows totals include pipe delivery variance.

| Clock | Total ms | Smallest adjacent change ms | Reversals |
|---|---:|---:|---:|
| Linux unadjusted monotonic | 89,155 | 97 | 0 |
| Linux UTC | 89,057 | −414 | 3 |
| Linux boot | 90,583 | 100 | 0 |
| Linux monotonic | 90,583 | 100 | 0 |
| Windows UTC | 89,131 | 35 | 0 |
| Windows stopwatch | 89,134 | 35 | 0 |

The clock observer now checks a trial-length span before installation and samples independently while native operations are outstanding. It distinguishes clock reversal, suspension, disagreement, late work and lost authority, preserving the one-second UTC disagreement and ten-millisecond suspend limits. A measured rollback remains fatal even if the final elapsed totals are close. No clock, time service, host setting, real deadline or QA resource was changed.

### Separate response checks

The monitor previously accepted a delayed receipt before a delayed poll, and an incident could clear without preserving backup failure. Four regressions failed before `f67eed4`. Verify receipt timeliness before and after signature verification. Preserve failed escalation independently of cause clearance. Separate automated observations used the existing five-second service clock for a responsive primary, a missing primary with backup receipt and a failed escalation. They rejected forged, wrong-recipient, stale and replayed proofs. No alert, clearance or acknowledgement grants resume. These responder fixtures use disposable test keys and confer no real authority or independent assessment.

### Final local code and open gates

On code `f67eed465fb67dfbe2ff16e9d1ecaeda87707b07` with the same specification and assembly, all six files above passed again (39 tests, zero skips). The response group ran for 45.170 seconds. Two locked offline builds again matched writer SHA-256 `afd77cfaaa1c380ff951cf83e9dba1d6320f00bad159d28a20eec727f2797a95`. The standard isolated runner passed 120 checks (29 controls, 47 evidence, 41 fast, stop, deadline and explicit retry) and all seven separate installed drills. These included ordinary commitment and review, lost reply, revocation, recovery of the original reply, explicitly authorized retry after proven absence, cold restore and failover. Observed 1,789 ms and 26,417 ms to verified pause for cold restore and replacement respectively. Cleanup verified. These independent drills do not grant timing credit.

The final code's clock preflight independently stopped on guest UTC reversal after the last good offset of 26,914 ms. The timing trial remains blocked on a stable real clock. Authorizing a different isolated execution environment or changing workstation time synchronization is outside the current run. Do not tune around the failure, remove the UTC check, resume a partial run or change a service deadline. Recheck entry gates and run a new trial from zero on a verified stable environment. Confirm the separate first-interval denial is resolved under load. Further timing work may be needed.

T009 and T010 remain open. The installed driver currently covers the timing trial. The full 288-interval execution path still needs safe set turnover across the existing finite visit and container limits, with independent reconciliation, destruction and fresh trust. The schedule reducer alone provides no such evidence. Recheck all amended drills, retention, disposal, failed escalation holds, stale key denial and exact candidate bindings before any continuous simulation. No 24-minute run, actual day, staffed shift, release readiness, independent security acceptance, publication, admission, site activation, deployment or QA change. Keep the existing release, assembly pins, clinical contracts and direct path unchanged.

## Eagle clock correction and T010 timing trial · 18 December 2026

Brett explicitly requested correction of the WSL reversals on Eagle under the existing safety rules. This is an environment correction and a synthetic timing result. No human assignments, enrollment, live routing, QA, release, deployment or admission were involved.

### Reproduction and correction

With 002 verified and untouched, a read-only 90-second regression sampled guest UTC, raw monotonic, boot and monotonic clocks and the supplemental Ubuntu 24.04 time client's packet counter. The regression failed on two backward UTC jumps. The client updated at elapsed 27,635 and 59,243 ms, within 49 ms of the observed −496 and −498 ms jumps. Its last reported NTP offset before stopping was −558.217 ms. Both running Ubuntu instances shared the same boot identity and clock namespace. The Ubuntu 26.04 Chrony process had the observation-only `-x` option. A separate reference used the Hyper-V clock. Windows time remained synchronized.

In Ubuntu 24.04 only, stopped the additional `systemd-timesyncd.service` after checking its unit and dependent services. Repeated the same clock assertions for 90 seconds, avoiding a time-client query when inactive. Zero reversals, maximum UTC versus raw elapsed disagreement 411 ms and maximum suspend-gap change 1 ms. Disabled automatic activation of that unit after the check passed. The unit was previously enabled and active. This follows [Ubuntu's WSL guidance](https://documentation.ubuntu.com/wsl/latest/explanation/time-sync/). No manual time adjustment, host settings change, Hyper-V change, WSL shutdown or reboot. The time source is shared by the running WSL instances. Verify again on a future cold boot.

A further 1,801 paired Windows and guest readings took 180,812 ms on the independent monotonic clock. Zero reversals across all six measured clocks. Guest UTC advanced 180,796 ms, with 17 ms maximum disagreement. The 1,000 ms disagreement and 10 ms suspend-gap limits, immediate denial on reversal, all real service deadlines and the 60-second pre-installation check remain intact.

### Separate performance failure and red-first work

Repeated entry checks against the verified 002 preservation record, all three main heads, exact 015 heads, approved amendment, checklists, locked images, peer revisions, core hashes, shape, pins, feature selection and strict OpenSpec. Retained the [1,075-check inherited baseline](#automated-qualification-entry-baseline-on-18-december-2026) on its unchanged release inputs. No additional inherited count is claimed.

After the clock fix the trial on `f67eed465fb67dfbe2ff16e9d1ecaeda87707b07` stopped at the beginning of fresh review in interval one with `interval-expired`. Cleanup verified. No credit. No uncertain work was resent.

In the pinned target at `92eed48` all six signer regressions failed before implementation. Sixteen signatures required sixteen launches and 200 took 1,654 ms. The runner coverage test also failed at `3d07012`. The synthetic trial target now uses volatile Ed25519 keys in its existing [OpenSSL provider](https://docs.openssl.org/3.0/man7/EVP_SIGNATURE-ED25519/). It verifies the immutable library digest before loading. Each message receives a fresh signing operation. Independent CLI and Rust verification, custody decisions, peers, direct controls, clinical code and ordinary writer fixtures are unchanged. Pin mismatch, disposal, altered message or signature, wrong key, process count, fixture scope and runner inclusion are covered. The isolated repeat passed all six, the host runner suite passed all eight, and the same 200 signatures took 13 ms.

### Zero-credit native timing result

| Frozen input | Revision |
|---|---|
| Assembly | `2b5c552c544a224f56ffbf4af8c5bc80f1a952c9` |
| Specification before recording results | `c131699624117acd1c919afc40781e42eff4670a` |
| Code | `9d458ef85e8ed69a8d5a070f8c82e057ca0d988b` |
| Candidate digest | `120e90bbc0b96468144f5ee76a48021b7d079933d5574d41d41111db727deb26` |

The measured body completed 60,000 real milliseconds. All 12 independent samples and 12 complete native sequences passed. Each sequence included a distinct mediated event, committed effect, settled receipt, fresh separately authorized read and a disjoint direct delivery. Three synthetic windows opened at offsets 0, 20,000 and 40,000 ms. The two handoffs and three additional within-window writer successions passed. No partial result from any previous run contributed. No modeled time is awarded.

All entries below are milliseconds. Sample, work start and finish are offsets from the same unadjusted monotonic origin. Finish includes any required retirement proof. Margin is the remaining time before that interval's right boundary. Service covers admission through native confirmation.

| Interval | Sample | Work start | Finish | Margin | Service |
|---:|---:|---:|---:|---:|---:|
| 1 | 130 | 223 | 3193 | 1807 | 617 |
| 2 | 5147 | 5199 | 7866 | 2134 | 521 |
| 3 | 10128 | 10190 | 13404 | 1596 | 775 |
| 4 | 15180 | 15243 | 18072 | 1928 | 640 |
| 5 | 20134 | 20284 | 23118 | 1882 | 617 |
| 6 | 25183 | 25255 | 27897 | 2103 | 659 |
| 7 | 30127 | 30175 | 32487 | 2513 | 476 |
| 8 | 35118 | 35169 | 37890 | 2110 | 635 |
| 9 | 40102 | 40215 | 42441 | 2559 | 470 |
| 10 | 45101 | 45142 | 47106 | 2894 | 512 |
| 11 | 50123 | 50169 | 52810 | 2190 | 593 |
| 12 | 55133 | 55192 | 58116 | 1884 | 778 |

Worst time from scheduled start through proof was 3,404 ms. Least margin was 1,596 ms. Recorded 78 decisions, at most 13 in any generation, peak backlog one, zero capacity refusals and 4,259,184,640 bytes summed cgroup high-water marks. Concurrent memory usage was not measured by that sum. The trial reported 58,084 ms setup, 736 ms terminal verification, 4,091 ms removal and 122,911 ms overall including other overhead. The complete command with clock gate, independent checks and repeated builds took 293.23 seconds. Confirmed cleanup and no remaining scoped processes or containers.

### Qualification replay and outstanding work

On those exact three revisions the offline builds reproduced writer digest `afd77cfaaa1c380ff951cf83e9dba1d6320f00bad159d28a20eec727f2797a95`. The standard qualification runner passed 126 isolated tests (29 controls, 47 evidence, 41 fast, six trial signer, stop, deadline and retry) and seven installed drills. The drills verified commitment and fresh review, lost reply, revocation during preparation, recovery of the original receipt, authorized retry after proven absence, cold restore and replacement. Measured 2,651 ms and 31,615 ms to verified pause respectively. All 40 separate host checks passed (14 simulation, eight trial, five boundary, five clock, four in-flight clock and four response cases). The response suite took 45.181 seconds. Afterward the supplemental service remained disabled and inactive. Hyper-V was still synchronized. No scoped containers or holder processes survived.

The previous clock hold is cleared on this boot. Mark only amendment task 2.5 for this exact timing trial. Keep T009 and T010 open. Evidence-only updates change the spec revision, so retain the frozen input identifiers above and recheck the exact candidate before any later qualification. The 60-second result cannot authorize the uninterrupted 1,440-second body.

The installed trial is limited to twelve intervals. The current fixture allocates 17 visits per pair and its peer containers have a 600-second cutoff. The isolated writer target has a 350-second timeout. The measured removal alone cost 4,091 ms. No evidence establishes that a replacement set can be reconciled, fenced, fully destroyed, independently checked and succeeded by a freshly authorized set within the uninterrupted cadence. Measure that turnover before crediting any continuous run. Do not extend these deadlines or skip observations. The preflight checks of the 24-hour and 30-day bounds use fixture offsets. Independent real-deadline and abandonment proof for the amended disposal and export scenarios remains open. Preserve the separate response, recovery and authorization gates. No full simulation, actual day, human competence, site readiness, release admission, publication or deployment follows.

## T010 · Installed turnover and real deadline checks · 18–19 December 2026 UTC

Brett requested completion of safe turnover, expiry and abandonment checks followed by the full automated run. The ratified amendment at `09949cb2ee0f32c92348c8d60dfc76ba7dcee091` remains the authority. No human roster, attended control, clock adjustment, QA change, deployment or merge. The 015 checkout exception remains scoped to this work.

Rechecked 002 preservation, verified mains and pinned 014 baseline, exact 015 triad, selected feature, owner decision, complete artifacts and checklists, core hashes, six images, upstream revisions, manifest, pins and strict OpenSpec. Retained the [1,075 inherited results](#automated-qualification-entry-baseline-on-18-december-2026) on their unchanged inputs. The clock preflight ran 90,004 ms. Pinned target and peer isolation, normal exit, abandonment and cleanup passed before new tests.

### Test-first sequence and holds

| Local revision | Observed failure and disposition |
|---|---|
| `df6c650` | Nine rotation and five lifetime tests failed before the two components existed. The tests cover serial access, incomplete or reused trust, handback and omission of destruction evidence, bounded native work, false qualification, expiry, original age and independent cessation. |
| `6cf6ce7` | The five lifetime tests passed. The first installed exit timed out after independent file checks. The added EOF ordering assertion failed before the correction in `7af248c`. Six tests and normal, disconnected and silent runs then passed with no remaining target. |
| `f8c4229` | All 51 focused checks passed. In the first installed turnover trial the first comparison reached the five-second cutoff. No interval credit. |
| `4494aaf` | Five new isolated roster assertions failed, with 29 existing controls green. The pinned native provider now verifies every synthetic roster signature on fresh requests. Only the provider handle is cached. Action proofs retain separate command verification. The 34 controls passed at `de6918f`. |
| `de6918f` | Six complete intervals and verified removal in the second timing attempt. The successor inherited the expired first window at its pulse. No qualification credit. Regressions for the current window, measured saturation and a missing timing predecessor all failed. |
| `45cd225` | All 12 rotation tests passed. The successor inherits the original current-window limit with no renewal. A separate diagnostic trial ran 60,001 ms with 12 complete intervals, 1,549 ms turnover and 2,957 ms least margin. This trial contributes zero time. |

Every failed attempt stopped. Inventory was empty before each new candidate. No uncertain delivery was retried to recover a missed interval. A fresh installation uses new synthetic work.

### First attempt inputs and separate qualification drills

| Input | Value |
|---|---|
| Assembly | `2b5c552c544a224f56ffbf4af8c5bc80f1a952c9` |
| Specification before this evidence record | `234c8b60f4a83994c25197e5525eb5f5460687e1` |
| Code | `45cd225cfbc996bfc799246b02cf104cc2b2a8d4` |
| Repeated offline writer SHA-256 | `afd77cfaaa1c380ff951cf83e9dba1d6320f00bad159d28a20eec727f2797a95` |

The qualification command independently reran 131 isolated checks (34 controls, 47 evidence, 41 fast, six signing, one stop, one deadline and one retry), all seven installed cases and four automated response tests. The installed cases verified native commit and fresh review, lost reply, revocation during preparation, recovered reply, explicit retry, cold restoration and failover. Observed recovery times were 1,373 and 25,834 ms. Automated response tests ran 45.094 s. The combined preparation and drills through expiry took 575,723 ms.

The disposable target kept the first creation time through ledger, backup, replica and restored copy. A separate process verified the initial inventory, only a sanitized count export at the four-real-second data deadline and an empty directory at seven real seconds. The target enforces deletion before each deadline. The independent watcher fenced abandoned targets on supervisor disconnect and silence. Checked the exit status and absence by both exact name and immutable container identity. Normal, disconnect and silence drills took 8,344, 1,730 and 6,633 ms respectively including launch and removal. These are earlier actual deadlines. The 86,400-second and 30-day maxima were separately checked as boundary cases. No day or month of elapsed aging is claimed.

### First simulation hold and independent observer correction

The fresh timing gate on `45cd225` used candidate `d40fa08c0b58c0b153936694e328f6f55c37fa5443b9c59170d727dda836bca9`. All 12 intervals passed with 3,216 ms least margin and 1,770 ms set transition. In the simulation, the observer stopped at interval nine during final journal verification. The stage had occupied 2,264 ms when the slot expired. The independent stop channel also timed out. The next set was still being prepared. Inventory found zero scoped containers or control processes. Treat the unverified interval as unresolved. No inference of a successful transaction, no resend, no handback credit and no simulation credit. The combined job lasted 927.47 seconds.

At `e9f1999` six observer regressions failed first. The correction at `6310bcc` opens a private independent journal observer alongside each writer. Every query has a unique nonce and a fresh PostgreSQL client that checks exclusive lock ownership and reads only a sealed journal digest. The independent database client never receives the expected digest. No result cache, clock change or longer deadline. This removes repeated container command launches from the active journal check. Preserve both exceptions when a stop fails after a primary failure. Independently check all 15 peer trust values for reuse across sets before allowing work. All 60 focused host checks passed.

### Second simulation hold and preparation ordering

Code `6310bccfea37643129b7c0f06d4da9b8e133a1dd` repeated all 131 isolated checks, seven installed drills, four response checks and three destruction drills. Recovery took 2,259 and 26,363 ms. The new candidate `45283152739a75b23dac5a0b03dfba6af2f1dc9e29e5a6135229d268eb3ef029` passed the 60,000 ms zero-credit trial with 2,847 ms least margin. The simulation completed 192 intervals and eight reconciled removals. At the second handoff, outgoing removal took 2,705 ms after reconciliation. Interval 193 expired 1,046 ms into comparison while the following set was starting. The whole result was invalid. No inferred closure or resume. The job lasted 2,093.98 s. Verified zero scoped targets, holders or supervisors afterward.

Three assertions failed before changing the ordering. At `9502eb0` all 63 focused tests passed. Inert preparation now waits for the first writer generation to complete and fence. The journal observer closes while the seven cgroup peaks are sampled. Both must finish before independent removal confirmation. Reject reused identities after each verified interval and again over the complete report. The 5,000 ms slots, service cutoffs and safety deadlines are unchanged.

### Third preflight and simulation disposition

Code `9502eb0c64b6764632164c327810d990dd5150ca` first stopped in the separate installed failover case after 949.27 seconds. The fast group had no positive result. The original assertion location is unavailable. Elevated I/O pressure was observed, but causation is unproven. Independent isolated reruns passed failover with a 31,460 ms recovery and all 41 fast cases. A new full sequence repeated all 131 checks, seven drills, four responses and all three removal drills successfully. The two recovery measurements were 2,466 and 32,104 ms. The candidate digest was `82735f0258f4394a8d6a0865453e6a2f778ca7e97cbe596f84ce825ec436c632`. Its trial ran 60,001 ms with a 2,006 ms minimum margin.

The third simulation completed both shift changes, 264 intervals and 11 removals. The last outgoing removal took 3,021 ms after reconciliation. Interval 265 expired during comparison. Retain the unresolved result without inferring the comparison outcome. The job lasted 2,445.85 seconds. Verified no remaining target or control process. Zero credit. No simulation results were joined.

At `4ff4589` six terminal and read-group tests failed before implementation. Prepare independent memory observers during disabled setup. Challenge each only at final measurement, after reconciliation. Require seven successful reports of peak, maximum-limit events and out-of-memory events. Issue the same read-only requests on disjoint site pipes before collecting every answer in fixed order. Leave all writes, per-operation checks, journal observations, signatures, actual deadlines and removal checks in force.

### Passing T010 run on 19 December 2026 UTC

**Local synthetic qualification passed.** One continuous body completed 288 of 288 five-second intervals in 1,440,001 measured milliseconds. The modeled schedule ends at 1,440,000 ms. The terminal check observed that boundary one millisecond later. No work, grant, lease or writer gained that millisecond. No earlier interval, trial, drill or failed attempt contributed time.

| Frozen input | Revision or SHA-256 |
|---|---|
| Assembly | `2b5c552c544a224f56ffbf4af8c5bc80f1a952c9` |
| Specification at execution | `234c8b60f4a83994c25197e5525eb5f5460687e1` |
| Code | `07cd1f1aefcd62df75f98e1845a04aee8acfb977` |
| Repeated offline writer | `afd77cfaaa1c380ff951cf83e9dba1d6320f00bad159d28a20eec727f2797a95` |
| Candidate shared by timing trial and simulation | `f500ab5418df48c96a5a58300847ce8679dc8bb5502939f4907cd9ab79e13dfd` |

The old opening fixture needed a dormant observer after `4db2f98`. Its updated assertion at `07cd1f1` verifies attachment without an early read. All 69 focused host checks passed across terminal sampling, journal, rotation, expiry, trial, boundaries, simulated authority and clocks. The approved original 1,075-check baseline remains a separate entry result on unchanged inherited inputs.

#### Separate gates

- The fresh job ran 131 isolated checks without skips and all seven installed drills. They covered the original commit and fresh review, lost reply, revocation while prepared, recovered reply, explicit retry after proven absence, cold restore and failover including interrupted upgrade and handback. The measured recoveries were 1,402 ms and 25,896 ms to verified pause, each under the 3,600-second ceiling. No lost acknowledged effect or duplicate was observed.
- Four automated response cases passed in 45.107 seconds. These four storage-response cases exercised primary handling, backup escalation, invalid and stale responses, escalation failure and two healthy observations without automatic resume. Separate evidence covers two missing five-second samples in `standby.py` and a 30-second eligible stall in `test_exchange.py`. Independent stop, pause, exclusive writer and reconciliation remained required.
- Independent removal with early real deadlines, supervisor disconnect and silent supervisor passed in 8,732, 1,811 and 6,876 ms respectively. Fresh trust, original age, 24-hour and 30-day policy boundary checks ran separately from the early actual expiry checks. Control loss did not grant settlement authority. All drills through expiry took 737,511 ms including preparation.

#### Zero-credit timing gate on the same inputs

All times in the following table are real milliseconds. Sample, begin and completion are offsets from the trial origin. Completion includes any required retirement. The smallest margin was 1,717 ms. Worst scheduled cost was 3,283 ms. The two sets transferred in 2,120 ms after reconciliation. The three independent windows began at offsets 0, 20,000 and 40,000 ms and expired after 20,000 ms each.

| Interval | Sample | Begin | Completion | Margin |
|---:|---:|---:|---:|---:|
| 1 | 27 | 136 | 2274 | 2726 |
| 2 | 5020 | 5082 | 6183 | 3817 |
| 3 | 10023 | 10098 | 11702 | 3298 |
| 4 | 15023 | 15095 | 16811 | 3189 |
| 5 | 20033 | 20253 | 22213 | 2787 |
| 6 | 25037 | 25142 | 27250 | 2750 |
| 7 | 30040 | 30142 | 33283 | 1717 |
| 8 | 35023 | 35100 | 36963 | 3037 |
| 9 | 40042 | 40272 | 42052 | 2948 |
| 10 | 45033 | 45105 | 46644 | 3356 |
| 11 | 50022 | 50093 | 51817 | 3183 |
| 12 | 55026 | 55098 | 56776 | 3224 |

The trial had 12 verified samples, commits, receipts, separately authorized reads and independent direct comparisons. It used 78 decisions, three within-window successions and two handoffs. Maximum service was 507 ms. Setup took 56,263 ms, the body 60,000 ms, terminal verification 778 ms and final removal 1,230 ms. Total trial time including orchestration was 118,330 ms. The trial granted zero modeled seconds.

#### Continuous installed simulation

The raw monotonic observer used one origin throughout. UTC and suspension checks remained active. Only the schedule maps one real minute to one modeled hour. Fresh synthetic source, destination, approver, operator, observer, stop and backup controls were checked in each window. Approval used 21 distinct isolated synthetic holder keys. No external participant or human credential was used.

| Real window in seconds | Modeled hours | Intervals | First sample in ms | First work in ms | First completion in ms |
|---|---|---|---:|---:|---:|
| [0, 480) | [0, 8) | 1–96 | 21 | 126 | 1,875 |
| [480, 960) | [8, 16) | 97–192 | 480,033 | 480,262 | 483,507 |
| [960, 1440) | [16, 24) | 193–288 | 960,025 | 960,164 | 962,018 |

| Outcome | Verified value |
|---|---|
| Independent health samples, committed native effects, settled receipts, fresh authorized reads and disjoint direct comparisons | 288 of each |
| Simulated approvals and handoffs | Three openings and two handoffs |
| Successions within windows, signed fences and stale-operation denials | 141 successions and 144 retirements with 144 denials |
| Accepted decisions including returns | 1,872 total, at most 13 per writer against a limit of 64 |
| Peak backlog, peak completed per observed boot-clock second and capacity refusals | One, one and zero |
| Throughput | 12 complete sequences per real minute over the fixed body |
| Worst time from scheduled start to proof, smallest margin and maximum admission-to-confirmation service | 3,507 ms, 1,493 ms and 584 ms |
| Largest sum of seven cgroup peaks for one set | 4,228,259,840 bytes |
| Conservative maximum of adjacent sums during preparation | 8,447,762,432 bytes. These high-water marks bound the two sets without measuring simultaneous RSS. Zero observed memory limit or OOM events. |
| Setup, terminal verification and final removal | 58,692 ms, 974 ms and 1,664 ms |
| Full simulation including orchestration and disposal | 1,501,426 ms |
| Complete job including separate builds, drills, preflight, trial and simulation | 2,503,578 ms on the independent raw clock |

Each of the 12 sets served 24 distinct native intervals. Only inert setup could overlap active work. The 11 elapsed costs from reconciliation to verified removal before succession were 1522, 1658, 1357, 1476, 1180, 1102, 1450, 1163, 1066, 1312, 1525 ms in order. Each predecessor had to reconcile both histories and the journal, verify signed pause and fencing and reject stale work. The guardian checked absence of the original eight targets per set by name and container identity, including setup approval. A successor needed fresh disjoint trust. Terminal closure included set 12. The post-run inventory found no scoped containers, holders, live supervisors or guardians.

**Limits and remaining work.** This is one fully automated synthetic simulation. It supplies no staffed or 24-hour endurance proof, long-duration leak or drift measurement, real operator competence, elapsed day-30 aging, participant policy approval or site readiness. Retain only bounded aggregate test records. The subsequent evidence-only specification revision is distinct from the frozen inputs. Revalidate changed inputs at the appropriate gate. Final feature reviews, independent security assessment, hosted validation, final pins and admission remain separate. No change to QA, the direct path, released pins or deployment. The parent and companion remain open. Strict validation reports the existing archive dependency on the unarchived parent.

On the frozen inputs, 42 qualification, 55 day-control and eight handoff tests passed separately from the 69 focused and four response tests. All 49 specification checks passed. Trace coverage mapped 17 requirements and criteria, 17 tasks and five stories. Both changes and all 13 OpenSpec items passed strict validation. Manifest, component pins, naming and 10 Spec Kit core hashes passed. This closes the local T009–T010 evidence for the measured synthetic scope. The owner admission gate remains open.

## 015 release responsibilities and control evidence

| Responsibility | Holder |
|---|---|
| Sponsor | Brett |
| Operations coordinator | Opensoft |
| Nominating authority | Each participant for its own decision makers |

This register supersedes the 31-scenario inventory for current qualification. The [reviewed plan](matrix.md) stays fixed. Local means a named local exercise or assertion exists. Open indicates a dependency beyond that exercise. Neither is a release pass. Use the run-specific records below for exact revisions, executions and limitations. All test paths are relative to `code/persistent/` unless specified.

| Scenario | Evidence boundary | Exercise or remaining requirement |
|---|---|---|
| PD1.1 | Local | test_profile.py and enrollment.py check disabled intake, inventory and separate installed controls |
| PD1.2 | Local | test_profile.py and test_review.py reject foreign targets and changed stores |
| PD1.3 | Local | test_profile.py rejects substituted profiles, signers and guide bytes |
| PD2.1 | Local | test_custody.py and native_case.py exercise rotation and stale worker denial |
| PD2.2 | Local | test_roster.py and test_trial_signer.py exercise reader failure and prohibited roster change |
| PD2.3 | Local | test_custody.py checks role conflicts. custodians.py isolates synthetic role signers |
| PD3.1 | Local | test_exchange.py checks the 240-second and 64-decision limits separately |
| PD3.2 | Local | test_rotation.py and native_case.py require verified handback and exclusive start |
| PD3.3 | Local | test_trial.py and test_review.py reject retired workers and missing authority |
| PD3.4 | Local | native_case.py revokes between preparation and commitment |
| PD4.1 | Local | peer_case.py compares both native histories, direct deltas and a foreign pair |
| PD4.2 | Local | native_case.py distinguishes held uncertainty from independently confirmed committed evidence |
| PD4.3 | Local | native_case.py requires native absence and explicit retry. test_exchange.py bounds attempts |
| PD4.4 | Local | exchange.py and peer_case.py require fresh decision, nonce and matching revisions on release |
| PD4.5 | Local | history.py and native_case.py check the exact prior, peer revocation, hold and preservation |
| PD4.6 | Local | test_exchange.py and test_profile.py enforce the eligible source and version pins |
| PD5.1 | Local | rotation.py checks all 288 intervals and three windows on one uninterrupted clock |
| PD5.2 | Local | test_simulation.py and test_rotation.py reject invented intervals and incomplete sets |
| PD5.3 | Local | simulated_roles.py and test_review.py require current independent role holders |
| PD5.4 | Local | rotation.py requires a separate 12-interval trial on the same input tuple |
| PD5.5 | Local | test_trial_boundary.py and test_simulation.py separate real safety clocks from modeled time |
| PD5.6 | Local | test_response.py and response_gate.py check alert responses and escalation |
| PD5.7 | Local | standby.py and native_case.py require verified pause, reconciliation and separate return |
| PD5.8 | Local | test_rotation.py and expiry.py check closure, removal and abandonment |
| PD5.9 | Local | test_readiness.py separates simulation, site attendance and authority |
| PD6.1 | Local | standby.py checks two missing observations independently of the response fixtures |
| PD6.2 | Local | test_exchange.py and test_day.py check the real eligible stall and stop |
| PD6.3 | Local | test_response.py and test_recovery.py exercise primary, backup and external fence |
| PD7.1 | Local | native_case.py, peer_case.py and standby.py require live measured recovery to pause |
| PD7.2 | Local | test_recovery.py and test_review.py reject late evidence and cached state |
| PD7.3 | Local | standby.py and test_qualification.py check separate return and aborted upgrade |
| PD8.1 | Open | test_endurance.py exercises synthetic policies in test_synthetic_policy_never_confers_site_authority and test_fact_storage_and_expired_or_mixed_policy. Each site still owes approved class records |
| PD8.2 | Local | expiry.py and guardian.py check oldest-copy deadlines and independent disappearance |
| PD8.3 | Local | recovery.py and qualify.py check fixed synthetic markers. test_endurance.py checks redaction |
| PD9.1 | Open | test_readiness.py checks candidate changes. Independent assessment and hosted results remain distinct |
| PD9.2 | Open | test_readiness.py checks optional-provider evidence. Actual results and any equivalent are pending |
| PD9.3 | Open | test_readiness.py separates site acceptance, disabled installation, attendance and activation |

## T011–T015 · Local reconciliation · 19 December 2026 UTC

### Exact inputs and entry checks

The original 014 baseline recorded in T004 remains distinct from the 015 candidate. The approved checkout exception was used after preserving 002. The approved placement check, explicit branch and directory, Spec Kit prerequisite and ten core hashes, constitution, owner decisions, pinned peers and mapping, protected releases, images, dependency inventory and isolation gates were checked first. The independent clock probe measured 90,009 ms. Both normal removal and the abandonment probe were verified. The two changes and the complete 13-change set passed locked strict validation. The informational archive dependency still applies until the parent is archived. No archive is authorized here.

The inherited run started at 01:26:55 UTC before writing any fixes. The original code main was selected without moving its branch. The original specification was verified from its Git archive. All 1,075 distinct inherited checks passed using the T004 counting rules above (740 + 107 + 137 + 91). These are the 14 execution groups, with the SHA-256 of each group's captured output. The hashes identify this execution only. No raw clinical data or test payload is retained here.

| Group | Completed UTC | Output SHA-256 |
|---|---|---|
| spec | 01:26:58 | `c2307b92c024f940ca6d25877fabbc84f5c003aa8159e5c552b389cd80c0924e` |
| trace | 01:27:34 | `4b45f70d368d50e2888cb7e845bb69255643183f2066e5e8073fbba355baaed2` |
| foundation | 01:28:23 | `5a987aa2254e4e02b6c2f68819e522fa0746ae6b5b4f10891abd6f9289b11374` |
| queues | 01:33:26 | `e4fb0e3501c1c22ff0bce58a589ce508087cbd05ef56ee62a0bf2f8753d693fb` |
| assess | 01:36:14 | `29eea22f3526e08746b478b1679993f29c222872c38c3867fbc5844b77c98df0` |
| participant | 01:41:29 | `9deb7ae12586de15a34dc89005d92b1ea3205a51680598b63a245033bfe4c1d3` |
| screens | 01:47:11 | `d63b1c280fa62135b5f2d1c5c89acc46d27835787a91e4c14c688741f9ae2b90` |
| service | 01:53:39 | `ae0f309c0d8a8058b5b2d03696cfb21aa43b04011becd7abbdbc5b9890ad0a1c` |
| migrate | 01:53:42 | `f2cd31352e0787cdad18c460e4cc1f06d1b6c54c7bdf2db05569d0d9a35c0906` |
| fourVerified | 02:03:31 | `e7d8f9469d706963d288561b29bde16ee6d1750a7793facc4f7c4bd5d4324859` |
| independent | 02:17:20 | `7d6c402110fddc922886accbea91931ba4324f098694f75cf9ec3cea42a893c8` |
| build12 | 02:24:43 | `ee91f86aaefdb7522375cc8a851a7f7584683a44ba42c6340026444b18879943` |
| build13 | 02:30:03 | `2bde2038db5be8b600ecc23c4b958e29a56c989f7a85a0e271cb7b69419eb6ce` |
| live | 02:34:32 | `21995a68f609e42d6ea27d6f5954762f86a7171f74314a4f37cdf9e78b20b3d3` |

The 012 and 013 double builds matched their original approvals. For 014 the two independently compiled copies, approved keys, both predecessors, 9,216,000-byte archive and four installed incidents were verified. The inherited main pins remain unchanged throughout this review.

### Test-first corrections and panel

The local pre-PR panel examined architecture, performance, security controls, test strategy, static quality, API and integration, data integrity, reliability and maintainability. The comparison began at code `07cd1f1` and spec `62ce344`. Follow-up passes checked findings at their corrected revisions. This is local review evidence only.

- Code `3e30f6b`, `49104db` and `8b11f19` reproduced 28 host assertion failures without skips or errors. The installed target also held in test_trial_signer.py before separate custody existed. `72dcfaa` failed on the retained Windows prompt. `d3941fd` reproduced the boot/raw deadline mix during correction. The reader now uses the originating clock and an absolute budget. The historical contact and attended entry points cannot start the exercise.
- The standalone drills now verify the clean triad and pass one frozen build forward. The response child checks all four success identities. The observer refuses a retired worker before start, checks authority while an unfenced writer waits, and requires disappearance of retained container IDs. The installed historical case requires the exact prior publication, separate native authority, withdrawal advice for submitted work and preservation of evidence, and no ordinary read or implicit retry.
- Follow-up test commits `f376dae`, `fd0ec94`, `281d134`, `1abbc0e`, `99cf53b`, `fb0a54e` and `3458606` exposed stale resource readings, co-located failover roles, release expectations derived inside the target, incomplete direct deltas, premature recovery credit, receipt substitution, a distinct continuous journal query, late heartbeat waits, ordinary grants under revoked authority and unknown site input. The final checks require current native sources and matching committed bindings, external release identity, distinct signer processes and a verified paused replacement. A failed recovery retains no success duration.
- Spec `b3785ab` required the sponsorship and scenario record before implementation. `4ecd28a` reproduced both a wrong policy reference and an otherwise well-formed substitution. The corrected trace checks bind all 37 reviewed scenario-to-file associations. Test fixtures cannot create a site, installation or route grant.
- The early installed pass at `9fd1561` measured 1,446 ms and 25,698 ms for cold restore and failover. The focused replay at `f39e74f` measured 25,844 ms for failover. These results are historical and separate from the final measurements below.

### Frozen candidate and installed outcomes

The operative synthetic evidence is for this exact tuple. Later changes to this record cannot silently transfer the results to another revision.

| Input | Revision or SHA-256 |
|---|---|
| Assembly | `2b5c552c544a224f56ffbf4af8c5bc80f1a952c9` |
| Specification | `e8e88e99cb04f9bd922dd3278d496653ea0aeda5` |
| Code | `6f635d503a198ea9e68a586dac65749d712334df` |
| Offline writer built twice identically | `afd77cfaaa1c380ff951cf83e9dba1d6320f00bad159d28a20eec727f2797a95` |
| Installation and control scope | `a4434e71e7bb8e5133a3e93403151888bc478a08ad17d300f5cee5607951ec23` |

The isolated runner passed 137 checks. These comprised 34 controls, 51 evidence cases, 41 short writer checks, eight signer checks and one each for the real deadline, retry and stop. All eight installed drills passed. The original commit with fresh review, lost reply, revocation during preparation, independent confirmation of a committed response, explicit retry after established absence, cold restore, failover and historical withdrawal each had separate test and observer completion. No uncertain delivery was retried. A lost response stays unresolved unless the disposable practice's own committed row and original identity support the read-only confirmation. No upstream or schema changes were made.

The independent clock measured 1,529 ms to verified pause in cold recovery and 25,724 ms in the separate failover exercise. Each was below 3,600,000 ms. The checks covered authenticated pause and fence, an interrupted upgrade, exclusive ownership, retained histories, exact journal state, fresh response from the new writer, stale process denial and separate authority before reversal. No acknowledged effect was lost or duplicated in these drills. The replacement ran on the same kernel. No physical reboot or cross-kernel recovery was measured.

All four response tests passed with exact successful identities. Independent removal probes completed in 8,560 ms for normal expiry, 1,755 ms on disconnect and 6,749 ms on silence. These are elapsed job costs. The shorter probe deadlines belong only to the fixtures. The full preliminary phase took 616,430 ms.

| Measurement | Zero-credit trial | Uninterrupted synthetic run |
|---|---:|---:|
| Real measured milliseconds | 60,001 | 1,440,001 |
| Modeled seconds | 0 | 86,400 |
| Five-second samples and complete intervals | 12 | 288 |
| Mediated commits, corresponding receipts, separate fresh reads and direct commits, each | 12 | 288 |
| Decisions | 78 | 1,872 |
| Simulated window approvals and handovers | 3 and 2 | 3 and 2 |
| Disposable sets and stale denials | 2 and 6 | 12 and 144 |
| Worst interval cost and least remaining margin in milliseconds | 1,838 and 3,162 | 2,123 and 2,877 |
| Maximum service time in milliseconds | 268 | 479 |
| Peak decisions per generation out of 64 | 13 | 13 |
| Peak backlog and refused work | 1 and 0 | 1 and 0 |
| Largest set memory high-water sum in bytes | 4,393,799,680 | 4,423,524,352 |
| Conservative adjacent-set memory upper bound in bytes | 8,778,551,296 | 8,821,100,544 |
| Setup, terminal verification and final removal in milliseconds | 54,698 / 967 / 327 | 43,471 / 856 / 343 |
| Total stage time in milliseconds | 116,020 | 1,484,694 |

The trial handed over at 20 and 40 real seconds. Only the full run received synthetic credit. Its window boundaries were 0, 480, 960 and 1,440 real seconds. The first sample, start and completion offsets for each window in real milliseconds were (15, 78, 1405), (480017, 480114, 481467) and (960020, 960122, 961588). The 11 transitions took 1084, 1317, 1261, 1345, 1128, 1102, 1184, 1119, 1122, 1197 and 1454 ms. All 12 sets reconciled and were removed. The full job, including earlier phases, took 2,277,202 ms on the independent clock. The post-run inventory found no scoped containers, guardians, synthetic custodians or role processes. This simulation establishes no real-day endurance, human attendance, operator competence, site readiness or operational authority.

### Disposition of retention requirements

The synthetic custodian uses first creation as the age origin. The tests in `code/persistent/test_endurance.py` require the policy fields, reject expiration and prevent a disposable policy from passing as a site policy. The following classes still require site-specific approval, scope, owner, purpose, clock, storage, retention duration, deletion procedure, verification record and exception disposition.

| Class | Synthetic boundary and evidence | Site status |
|---|---|---|
| Facts | Transient peer review only. Fixed encounter, diagnosis and fact markers checked in the hub journal, physical archive and output paths | Open |
| References | Private ledger. Preserve identities and holds through writer succession within one ledger. Unresolved work blocks set turnover. Require reconciliation, fencing and removal before a fresh set can act. | Open |
| Receipts | Private ledger. Reconcile native commitments and replay evidence before settlement. Remove disposable copies on closure | Open |
| History | Independent source and destination records verify prior publication and withdrawal | Open |
| Audit | Redacted aggregates. Reject unknown labels and verify absence on disposal | Open |
| Trust | Separate short-lived synthetic signing roles, with externally held release key and separate replacement roles | Open |
| Recovery | Sealed checkpoint and private stopped copy. Preserve oldest age through restore | Open |
| Exports | Redacted aggregates only. Verify expiration separately from the source copy | Open |

Disposable data is due at teardown or 24 hours from first creation, whichever is earlier. Redacted exports must expire within 30 days. Independent early-expiry and abandonment probes, negative boundary tests and the live teardown inventory cover these rules. No 24-hour or 30-day wall-clock soak is claimed. Marker testing uses known synthetic indicators. It cannot prove universal absence of every possible sensitive value.

### Validation and independent assessment handoff

For the frozen candidate the host passed 226 Python tests with zero skips. This includes 42 qualification, 55 day, ten handoff and 119 further tests (expiry, journal, retired live and profile fixtures, role controls, review, rotation, simulation, terminal, trial, boundaries and clocks). The pinned Node 24.11.1 fixture runner passed seven local contact cases and the separate historical desk assertions. These used no real enrollments or live prompts. No historical fixture contributes simulation time. All 51 spec checks passed. Trace validation found 17 requirements and outcomes, 17 tasks, five stories and 37 mapped scenarios while preserving the 204 prior evidence references. The assembly gate, shape hashes, repository naming, ten Spec Kit core hashes and both strict changes and all 13 strict items passed. The assembly gate verifies the existing 014 pins only.

The separate AI assessor started without implementation context, reviewed PD1–PD9 independently of the nine-member local panel and checked the clean revisions, explicit feature prerequisite, upstream and mapping hashes. The first run of 165 offline checks was at `f39e74f`. After corrections the assessor rechecked the changed files and repeated 168 offline tests on the exact tuple above. There were zero skips and no further actionable conformance findings in that scope. Its test groups were review 27, qualification 42, simulation 14, profile 11, custody 18, recovery 8, readiness 15, retention 5, expiry 6, alerts 13, response 3 and rotation 6. These repeat existing coverage and are never added to the distinct totals.

**Open Q7 requirement.** The assessor was a separately executed AI reviewer sharing the same infrastructure. It did not independently witness the installed or timed sequence. Its execution cannot establish qualified assessor independence, separate control of evidence or equivalent analysis for an unavailable provider. No verified independent assessor appointment or signed report was available. No self-certification is allowed.

For an independent assessment, use the exact assembly, component revisions, control scope and writer digest above. Confirm the reviewed sources and repeat the [entry gates and synthetic procedure](quickstart.md) in a separately controlled disposable environment. Review actual release and role custody, original and replacement inventory, independent stop, exclusive writer, native effect and withdrawal identity, constrained read and retry authority, real timing and turnover, recovery, privacy, expiry, cleanup and separation of dispositions. Identify the assessor, basis of qualification and independence, reviewed revisions, methods, tools, coverage, results, limitations, proof references and any unresolved findings. Supply only redacted evidence. Changed inputs must be revalidated. No clinical access, QA, installation or deployment is part of that handoff.

| Decision | Disposition |
|---|---|
| T011–T012 | The earlier failing recovery cases at `04641bc`, corrected controls, independent failure drills and current live recovery checks support local completion |
| T013–T014 | The earlier failing readiness and trace cases, the new substitutions and the current reducer, policy and trace checks support local completion |
| T015 | Local and synthetic checks passed on the stated tuple. Qualified independent assessment remains open. The subsequent evidence and task record is a separate spec revision |
| T016 | Held. No publication, private fetch or hosted check for this candidate. No provider exception was applied |
| T017 | Held. The conditional decision has no effect until every prerequisite passes on the reviewed heads |
| Site | Region, target, participant nominations, custodians, operational approvals, policies, reversal, attendance, site acceptance, disabled installation and route activation remain unapproved. The direct path, QA, released pins and upstreams are unchanged |

## T015 · Specification reconciliation · 19 December 2026 UTC

The [review handoff](assessment.md) identifies the original measured scope and the separate evidence revision. The three main branches matched the recorded 014 commits. Checked 002 preservation, the explicit 015 selection, required-task prerequisite, 16 checklist entries, core and shape hashes, assembly gate, six image references, the upstream gitlinks and the schema and mapping hashes. The code revision stayed at `6f635d503a198ea9e68a586dac65749d712334df`.

At spec `9680a8fe75d35b54c4d13632fba7338812a2c34b` all 51 existing specification tests passed. With the two added tests, the following command from the spec leg produced three assertion failures before the corrections.

```sh
python3 -IB ci/test_persistent.py PersistentTrace.test_current_scenario_totals PersistentTrace.test_retention_disposition_per_class
```

Both current scope references counted 31 instead of 37. The disposition table combined two independently tracked classes. The corrected documents count the amended scenarios and distinguish references from receipts, with all eight site policies still open. Separate pre-edit checks found stale proposal status, missing Q11 references at T017 and governance task 5.3, and no linked assessment handoff. Rechecked each after correction. The original decisions and approved requirement texts are unchanged.

The same focused tests passed. From the spec leg, `python3 -IB ci/test_trace.py` passed 53 tests without skips. `python3 -IB ci/trace.py` verified 204 inherited references and 37 current scenarios. Locked OpenSpec 1.12.0 in isolated Node 22 verified both changes and all 13 items in strict mode. Its archive dependency on the open parent remains. No new installed or timed result follows from these specification checks. The independent assessment, hosted checks and exact-revision admission remain open.

### Local review of the T015 handoff

Reviewed the specification change from `9680a8f` to `c8dda7f` across architecture, QA, policy boundaries, integration, data integrity, reliability, performance, static quality and maintainability. These are local checks only. At `c8dda7f`, 226 host checks passed after a 90,042 ms clock probe and verification of the original control inventory, private target, peer inputs and removal on normal exit and abandonment. No scoped processes or containers remained.

From the specification leg the two review regressions initially reported seven assertion failures.

```sh
python3 -IB ci/test_persistent.py PersistentTrace.test_assessment_matches_measured_inputs PersistentTrace.test_retention_disposition_per_class
```

The trace now rejects a substituted installation digest in either record, an unapproved change of site status, a duplicate class, blank evidence, a malformed row or a missing table header. The focused tests passed unchanged. The first complete pass exposed a parser that included the timing table with the candidate inputs. Restricting it to the input table restored the valid case. All 54 tests passed together. Both changes and all 13 strict items passed.

The handoff now distinguishes the security assessor from both implementation and primary review, separates the installation digest from the release fingerprint and keeps closing evidence outside the reviewed commits. Within a ledger, writer succession preserves holds. Pending obligations prevent successful set turnover. These clarifications confer no assessment, publication, admission or site credit.

## Local Formen findings and red-first corrections · 19 December 2026

Brett selected Formen for Q7 and clarified that sharing infrastructure does not remove independence. The local Lead Security seat is separate from implementation and primary review. Require its own execution and attributed report on the actual candidate. The Dashboard pilot for openPractice has no role in this assessment. No provider approval or enrollment is implied.

The council inspected assembly `2b5c552`, spec `f3a915d` and code `6f635d5`. On those inputs the original writer passed the 137 isolated cases, eight installed drills and four automated response checks. The 12-interval trial took 60,001 ms with a minimum 2,083 ms margin. The coordinator did not retain a complete result for the subsequent simulation. Give that attempt zero credit. Verified restoration of 002 and absence of scoped workloads. Keep the distinct inherited checks on the frozen 014 inputs separate.

The runbook omitted 88 host cases, both historical Node fixtures and the correct build order. The missing-role test stopped at the measurement precondition. The installed stall test used the external fence directly. Reports omitted most interval offsets and the inputs needed to reconcile changing synthetic control identities. Before correction, the focused reproduction assertions failed three times, the role probe failed once and the six focused collection assertions failed. The corrected checks require actual availability checks, each role's independent withdrawal, a real unanswered pause before external fencing, all measured interval offsets, responder timelines, separate recovery milestones and a redacted installation record. Recheck on the exact candidate using the [reproduction procedure](quickstart.md) and retain the [detached assessment](assessment.md). No pass transfers between attempts.

### Follow-up on measurement and closure

On `ed5d2ee` and `e377f3f` all 55 specification tests and the 231 host methods passed. A separate operator check expected 232 methods because it counted an extended test as new. Verified the selected inventory and ran the verbose suite again. Use the actual method identities. The real signed pause drill and the three operator timelines require separate successful receipts.

Before the next corrections, the review checks reproduced a failed peer exit receiving closure, concurrent writes splitting evidence records, ambiguous stage labels, the absence of a final post-reconciliation pause check, a rejected control operation even with healthy holders and incomplete host instructions. Revalidate the fixes with the same assertions, the installed drills and a new continuous run. Keep all disposition evidence detached from the measured revisions.

### Cross-stage trust comparison

The integration reviewer and Formen Lead Security identified missing comparisons on `feb76b4` and `8ce2410`. The independent entry checks passed through all 234 host methods. The assessor held the installed run before launch. Six reuse cases and three omitted peer groups were accepted by the old coordinator and a clean result lacked the required count. All ten assertions failed before correction. The new checks compare individual peer trust across 22 groups including concurrent trial setup. Use a fresh inventory per run and recheck the two additional host methods and the full installed sequence. The replacement writer retains the same peers and release holder. Keep the [assessment](assessment.md) and conclusion separate from these implementation records.

### Review of recovery and comparison evidence

On `b542065` and `0a23252` both reviewers confirmed 236 host methods. The coordinator stopped before the installed stage for additional review. The pinned Rust 1.93.1 builder reproduced an unused import with all-target Clippy and denied warnings. The corrected source passed formatting and the same offline check. Interrupted probes skipped cleanup. The old removal test reached zero eligible receipts and the reconciliation negatives never isolated the intended conditions. A focused check failed for incomplete interval identities. The comparison and recovery checks reproduced incorrect read histories, unexamined direct source or delivery identities and unverified evidence or encounter changes.

Require one consumed request matching the independent source before recovery, seven distinct identifiers per interval across both paths and the separate read, one fresh encounter and two review evidence rows on the mediated path, and no review evidence on the direct control. Preserve the separate withdrawal outcome. Recheck the exact hosted compiler inputs and require complete probe removal after interrupted and normal launches. The corrected turnover fixtures must reach valid reconciliation and vary each missing prerequisite independently. Record the fresh installed outcome separately.
