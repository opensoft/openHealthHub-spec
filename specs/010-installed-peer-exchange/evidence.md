# Qualification record for installed peer exchange

## Entry on 15 December 2026 Pacific

Before any suite, checked the [009 admission](../../openspec/changes/add-participant-opt-in/decision.md)
and all three hosted mains against local main, origin/main, both parents
and the reviewed trees. Recomputed the two sorted tree digests.

| Repository | Main | Tree SHA-256 |
|---|---|---|
| Assembly | `2a624f9e20f98ff1db9cba7479a0c410796a97aa` | Both gitlinks, manifest, workflow references and naming passed |
| Spec | `b9a187a7785e15a8e33c56b1a3ac0e47b5d7745d` | `68193bc1f2913f81471fd0c0a78ad31aa50297645a2edaa58a426d0ea9a1f21d` |
| Code | `c7360ea2f78372cfdd7302b5afd83f277f16ec49` | `e192c2f9c4b1154f2099febc1e776de970a92c07d38a3ee04c329597ce4dd617` |

Verified placement, original 002 branches, heads, index bytes, status,
seven changed and five untracked files, selection, hashes, modes and
stashes before the Q2 switch. Preserved the indexes and private snapshot.
The [ratified packet](../../openspec/changes/verify-installed-peer-exchange/decision.md)
is six commits above the spec base. Verified ancestry and the narrow
decision and task changes since ratification. See [Q4–Q6](../../openspec/changes/verify-installed-peer-exchange/standing-directions.md).
Selected matching branches and both variables per [quickstart](quickstart.md).
Completed specify, clarify, plan, tasks and [analysis](analysis.md) in order.
Checked 16/16 checklist items, constitution twice and 10/10 core files.
Added the plan reference manually in the managed block. No update hook.

### Immutable inputs

- Pins, manifest, naming and 11 protected assembly files passed. Verified
  OpenSpec 1.12.0 on Node 22.24.0 with all 80 locked dependencies. Strict
  010 and all 11 changes passed. Verified all six independent bare commits,
  four gitlinks, both canonical hashes and four copies. Verified lock
  e53c186c and mapping b29b3169 against the unchanged contract tree.
- Rechecked the [009 input procedure](../009-participant-opt-in/quickstart.md).
  Matched the 006 archive, packages, extensions and 40 platform requirements.
  OpenEMR remains ineligible. Verified 007 archive and 21 blobs, OS and
  virtualenv inventories, 008 browser binary, driver and profiles. Checked
  13 Rust runtime layers and prior config, PostgreSQL 15.20, Python 3.12.16,
  binary 533696de, seccomp df79d556 and packages c5280853.
- The pinned chart uv.lock SHA-256 is
  `c7148355fc81012fb5d89087ddd44721985a13ed336729d53c6349030ab1c5b8`.
  Verified sizes and hashes of all eight compatible wheels. Built offline
  on the original 19 layers with two new layers and no site or peer input.
  Removing a temporary build tag removed the local base reference. Reloaded
  the verified archive, confirmed the same ID and inventories, then repeated
  the affected preflights. Administration still uses the original image.
- Frozen peer dependency image
  `sha256:7139d3ca7649d265498baba9d8fa470541fc9ec955eecd4d8d389c150291b4e1`.
  Archive frappe-peer.tar, 914141184 bytes, 23 blobs verified, SHA-256
  `eef852b3a757174ea29371f0f4ace0ff99de3a7091d45a294b99878374393726`.
  Ordered layer IDs with trailing LF hash to
  `f5dbfd61b47dad0bb7f37d3b3da04eedc71ebe8c9038dc41fbca6f261c976d2a`.
  Imported Frappe, jsonschema, rfc3339_validator and rpds. Frappe version
  followed by sorted distribution name==version lines hashes to
  `ebf2d11f3654f210880bf1c3363d472a5e5131de9cf6f20d26d79ad9ac774007`.
  Confirmed attrs 26.1.0, jsonschema 4.26.0, jsonschema-specifications
  2025.9.1, referencing 0.37.0, rfc3339-validator 0.1.4, rpds-py 2026.9.1,
  six 1.17.0 and typing_extensions 4.16.0. See [interfaces and migration](research.md).

### Independent preflights

Before the baseline checked the private profile, Rust, delivery, assessment,
exchange, Frappe, Chromium alone and paired with administration and Rust,
and participant process restrictions. Verified blocked file, network and
process access for participant clients. Verified fresh trust and controlled
teardown, 24-hour and day-30 boundaries. Normal exits 0 and independent
abandoned exits 137 with scoped removal. Repeated with six concurrent peer
runtimes using the 007 web bounds and network none. Each bound the same
loopback port in its own namespace. All 24 network, PID, mount and IPC
identities were distinct. Verified nonroot, read-only roots, no added
routes, external IPv4 and IPv6 blocked, no host mounts, published ports or
logs, capped resources, volatile noexec storage and independent timeouts.
Zero scoped runtimes remained. Actual migration and proof of installed
behavior still require test-first execution.

## T004 · Inherited suite

First suite after entry on assembly bb28b1a, spec 40e3c63 and unchanged
code c7360ea. Followed the [009 commands](../009-participant-opt-in/evidence.md)
and private profile with 010 selected. All **535 distinct checks passed**.

| Group | Passed |
|---|---:|
| Private profile, Rust foundation, delivery, exchange, native, administration | 54 + 39 + 44 + 19 + 11 + 34 |
| Assessment and installed Frappe HTTP | 132 + 16 |
| Screen boundaries, structural review, controlled browser, installed browser | 18 + 24 + 30 + 11 |
| Separate inherited launcher, observer and structural checks | 2 + 19 + 10 |
| Participant cases and launcher | 45 + 8 |
| Trace mutations, feature selection, workflow contract | 16 + 2 + 1 |

All seven command groups exited zero. No assessment skips. The separate
installed assessment returned zero eligible targets. The phase-one record,
assembly and prior trace checks passed. Repeated protocol copies, input
probes and the separate assessment were excluded from the count. The
post-run name and label inventories were empty.

## T005 · Trace regressions

At 0785f2a, `python3 -IB spec/ci/test_trace.py` ran 19 checks. All three
new mutations failed as expected with SystemExit not raised. A missing
requirement, unmapped task and fifth story were silently accepted.
After adding the 010 package to `spec/ci/trace.py`, the same 19 passed.
`python3 -IB spec/ci/trace.py` confirmed 15 identifiers, 17 tasks and
four stories for 010.
