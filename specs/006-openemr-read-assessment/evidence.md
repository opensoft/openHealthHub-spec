# Local qualification · 006

## Entry order on 2026-12-14

1. Verified the [three main commits and checkout authority](../../openspec/changes/assess-openemr-read-only/owner-ratification.md) after the PowerShell placement check. Preserved all original 002 changes before establishing clean base trees. Verified both assembly gitlinks, recomputed both recursive tree hashes and all 11 shape hashes with `python3 -B scripts/validate-pins.py`. Continued the approved proposal on the matching spec branch.
2. Confirmed constitution 1.0.0, all 10 Spec Kit manifest hashes and explicit [006 selection](quickstart.md). Ran specify, clarify, plan, tasks and [read-only analysis](analysis.md) in order. Rechecked prerequisites including tasks and the requirements checklist. Locked OpenSpec 1.12.0 strict checks passed for the change and all three changes.
3. Recomputed the [input review](../../openspec/changes/assess-openemr-read-only/input-review.md) values against the selected checkout. Both tree hashes, shape, lock and mapping matched. All six private bare heads, four peer gitlinks and four packaged schema comparisons against two canonical digests passed. No alternate object stores.
4. Rehashed the 231252857-byte OpenEMR release before reading it. Verified 8.6.0, Composer lock and installed inventory digests, all 187 production package identities and references. The autoloader platform check and 40 non-development Composer checks passed, with 33 root extensions declared. Debian trixie amd64 base `sha256:ab3b3c8c5159eebfca4376430132d53c4d425f869c765ecbe47177a030da575d`, PHP 8.4.28, MariaDB 11.8.9 and Composer 2.8.8. Local dependency image `sha256:e6694f17bc6597c9168a9b6f816c10c7a76cb9ae714aa6b16dc6f39fed6c2680`. SHA-256 of `dpkg-query -W` across 229 packages is `eee48bc4c2b755788c933063d5b5b5cc5f4df2247f1f3d054609d11193aa1868`.
5. Before any suite, `python3 -IB code/ci/delivery.py --preflight` passed. Repeated the preflight and retention probes in the exact source image. Docker's default init initially prevented PID 1 watchdog verification. Stopped and specified `--init=false` as in the delivery launcher. Both runs then verified loopback, absent IPv4/IPv6 egress, read-only root, unprivileged execution, fresh trust rejecting old signatures, tmpfs, 24-hour and day-30 boundaries. Abandonment exited 137 at the independent five-second deadline, normal teardown exited 0 and both namespaces were absent. No acceptance cases preceded this correction.

## Baseline before new tests

Ran [the 005 procedure](../005-exchange-administration/quickstart.md) on unchanged code
9a69fe0 after entry commit 7d270bc. Private profile 1 + 45 + 8, locked Rust
4 + 31 + 4 and delivery 44 passed. The native exchange launcher passed with
no skips permitted. The initial output filter omitted its lowercase count lines.
Counted 19 protocol, 11 native and 31 + 3 administration cases directly in the
selected test classes. Total 201. Both one-case launcher checks passed separately.

## Tests first

Before production edits, set OPENEMR_ARCHIVE to the verified release and ran
`python3 -IB -m unittest discover -s code/assessment -v`. Each of 35 cases
failed separately at the missing assess or source module, including the instance
case. This establishes missing implementation only. Per-behavior checks require
the actual assertions to run. In spec, `python3 -IB ci/test_trace.py` showed
seven prior passes and two new failures because the invalid story and unmapped
task for 006 were silently accepted.

## Comparison and review controls

The 15 observer, ten comparison and five report cases passed after implementing
the first comparison boundary. The remaining five were still red for the source
launcher. Then 34 standalone cases passed. All nine trace mutations passed.
Local review added three regressions before correction. One unverified provenance
target and generic verdict combinations were accepted, and a failed grant lookup
escaped unsanitized. Two failures and one error turned green after requiring a
fresh same-subject versioned target, typed result combinations and bounded errors.
The standalone suite now passes 37 cases. No synthetic comparison qualifies the
source. The hosted command excludes the opt-in release exercise.
