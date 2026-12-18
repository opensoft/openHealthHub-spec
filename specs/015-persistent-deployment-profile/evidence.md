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
