# Reproduce 007

1. Select the three matching branches from the recorded main commits. Set
   `SPECIFY_FEATURE=007-frappe-integration` and
   `SPECIFY_FEATURE_DIRECTORY=spec/specs/007-frappe-integration`. Check
   [authority](../../openspec/changes/verify-frappe-sessions/decision.md),
   constitution, all core hashes and
   `bash .specify/scripts/bash/check-prerequisites.sh --json --require-tasks --include-tasks`.
   Require complete read-only analysis and strict OpenSpec validation for this change and all changes.
2. Verify the assembly base with `python3 -B scripts/validate-pins.py`.
   Recompute the [006 inputs](../006-openemr-read-assessment/quickstart.md)
   and [Frappe inputs](research.md). Verify isolated installed versions and
   independent runtime preflights before any test suite. Stop on drift.
3. Follow [006](../006-openemr-read-assessment/quickstart.md) including
   [005 private comparisons](../005-exchange-administration/private-check.md)
   with the selection above. Require 333 runtime cases and two launcher
   checks. Keep private sources out of hosted fixtures.
4. Capture expected failures before implementing each behavior. Exercise
   `python3 -IB code/frappe_qualification/run.py` with no site arguments.
   Require the independent installed results in addition to simulated
   coverage. Verify cleanup before accepting a run.
5. Repeat all suites. From spec run `python3 -IB ci/trace.py` and
   `python3 -IB ci/test_trace.py`. Validate OpenSpec strictly. Check assembly
   naming, manifest, feature paths and component pins. Record local review
   and hosted coverage separately. Leave publication and admission to
   explicit decisions. Restore 002 exactly.

## Pinned offline installation

Use the verified dependency-only Docker archive. It contains the framework
and database packages before any site, user or test exists. Its exact local
image ID is `sha256:70f4af2fbc88f86ea40b1e984c5685a709fe62e06b793f1f688846ae226ef711`. To prepare the archive
on an operator machine with that image, use a new private file and
`docker image save` with the image ID. Never export a running container.
Use only an approved private transfer. Check the OCI index and every
referenced blob digest before loading. The locally retained export has
912912896 bytes and SHA-256
`9f12037345747d6c9a6450b19a8613a7c310f3dddc92789c0f327361ef974763`.

```sh
archive="$HOME/.cache/openhealthhub-007/frappe-15.128.0.tar"
image="sha256:70f4af2fbc88f86ea40b1e984c5685a709fe62e06b793f1f688846ae226ef711"
printf '%s  %s\n' 9f12037345747d6c9a6450b19a8613a7c310f3dddc92789c0f327361ef974763 "$archive" | sha256sum --check - &&
docker image load --input "$archive" &&
test "$(docker image inspect "$image" --format '{{.Id}}')" = "$image"
```

The [entry record](evidence.md) gives exact package versions and inventory
digests. The Dockerfile documents the build origin. Repository updates
can produce a different ID. Stop on a mismatch. No automatic pull or
substitution is permitted. A different installation needs a new input review.

Before running the installed launcher, run both local checks from the
assembly root after the entry gates.

```sh
python3 -IB code/frappe_qualification/test_run.py
python3 -IB code/frappe_qualification/test_quality.py
```

Expect 19 launcher, input and observer checks plus 10 structural checks.
Review the actual hosted annotations separately. The installed launcher accepts no site
arguments. It sends selected files and generated authority over anonymous
pipes to two unprivileged containers. The Rust container has no external
network and the web container shares only that private loopback. Check the
exact installed scenario names, positive count and both removals. A partial
selection is diagnostic only.
