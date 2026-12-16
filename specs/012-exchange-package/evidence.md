# Offline distribution evidence · 16 December 2026

## T001 and T002 · Before qualification

Checked [owner authority](../../openspec/changes/package-exchange-runtime/decision.md)
and the [011 decision](../../openspec/changes/recover-exchange-service/decision.md).
The exact 012 proposal, handoff, design and all eleven scenarios matched
the ratified ancestor. Verified the three GitHub and local main commits,
parents and reviewed trees, both gitlinks and sorted tree digests, workflow
references, all 11 protected files, neutral naming, manifest and ten
Spec Kit core files before selection and implementation.

| Repository | Main | Validation |
|---|---|---|
| Spec | `17e568e09528976eedd921d689b604a70b926c1a` | [PR-only workflow on identical tree](https://github.com/opensoft/openHealthHub-spec/actions/runs/49873270837), 22 trace checks and 11 strict changes |
| Code | `23bec1b98d765315437eb635a789f24f720933dc` | [Five jobs on main](https://github.com/opensoft/openHealthHub-code/actions/runs/49873801881) |
| Assembly | `83b1d50f74c7bd942454aff017fad282c693eaa6` | [App read-only fetch of exact merged components](https://github.com/opensoft/openHealthHub/actions/runs/49874213369) |

The specification digest is `b998a256918c821676490c0b121e627edcc4a5c683fb43fd36a2385910dfb8bb`.
The code digest is `6986b455c43e24893500df71d0876f380413f194f8c6322c1632b2e1475a77d9`.
All 721 local 011 checks passed again after merge, with no local skips
and no remaining qualification runtimes. The hosted offline assessment
omitted the installed class, covered locally. This identifies the baseline.
T004 requires a separate rerun after entry.

### Provider limits on predecessor mains

The [010 code](https://github.com/opensoft/openHealthHub-code/runs/153571030481)
and [010 assembly](https://github.com/opensoft/openHealthHub/runs/153572504447)
main analyses cancelled with zero reported findings. The same occurred
for [011 code](https://github.com/opensoft/openHealthHub-code/runs/153691486984)
and [011 assembly](https://github.com/opensoft/openHealthHub/runs/153692770567).
Inspected the exact checks, individual suites and annotations. Check and
suite retry requests returned HTTP 404 for each. Private diagnostics
required authentication. These quality gates remain unverified.

Specification main passed with an aggregate count of one issue on
[009](https://github.com/opensoft/openHealthHub-spec/runs/153150810151),
[010](https://github.com/opensoft/openHealthHub-spec/runs/153570469595)
and [011](https://github.com/opensoft/openHealthHub-spec/runs/153690739496).
The checks supplied no issue identity or line and the private issue detail
was inaccessible. The count predates both changes. The reviewed 010 and
011 specification PRs reported zero new issues. This is an unresolved
repository-level observation. No issue was dismissed, resolved by count
comparison or waived under Q5.

### Selection and analysis

Used the approved Windows launcher and Ubuntu project filesystem.
Verified 002 branch tips, 13 file identities and modes including local
selection, status bytes, index bytes, staged entries and original stashes.
Protected pending changes under the Q2 exception. Created matching branches
`012-exchange-package` at the verified bases. Set SPECIFY_FEATURE to the
branch and SPECIFY_FEATURE_DIRECTORY to `spec/specs/012-exchange-package`.
No second top-level specs directory or extension hook. Used the assembly
creator, paths-only clarification, setup-plan and setup-tasks in order.
Completed the checklist, both constitution reviews, required prerequisites
and the separate [analysis](analysis.md). No acceptance suite preceded entry.
