"""Check 002 through 015 traceability. This does not grant admission."""
from base64 import b64encode
from hashlib import sha256, sha512
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
PERSISTENT = ROOT / "specs/015-persistent-deployment-profile"
FEATURE = ROOT / "specs/002-route-authorization"
GATE_EXCEPTION = ROOT / "openspec/changes/add-exchange-runtime/002-gate-1.2-exception.md"
# opensoft/openxFactory 0d09ba75110c7cb69ff273926ea4de66b6beb5e0
# contracts/openspec-cli-pin.yaml, lockfile_integrity (OpenSpec 1.12.0)
PIN = "aw5lIN45tQq2WZlltd+NtSaxP9Vg3TrFGP3reqI+3bDoE0YZjW+dPIVgdxQLE+Yn0nqwEequaC3+6ff5nkCORA=="


def require(ok, message):
    if not ok:
        raise SystemExit(message)


def check_cli():
    lock = (ROOT / "ci/package-lock.json").read_bytes()
    require(b64encode(sha512(lock).digest()).decode() == PIN, "OpenSpec lock drift")
    manifest = json.loads((ROOT / "ci/package.json").read_text())
    require(manifest == json.loads(lock)["packages"][""], "OpenSpec package drift")


def check_trace(feature, contract, requirements, criteria, stories):
    for name in ("spec", "plan", "tasks", "data-model", "research", "quickstart",
                 f"contracts/{contract}", "checklists/requirements", "analysis", "evidence"):
        doc = feature / (name + ".md")
        content = doc.read_text(encoding="utf-8")
        require(content.strip(), f"empty {name}")
        local_links = set()
        for url in re.findall(r"\]\(([^)]+)\)", content):
            if not url.startswith(("https://", "#")):
                target = (doc.parent / url.split("#")[0]).resolve()
                require(target.is_relative_to(ROOT) and target.is_file(), f"broken link in {name}")
                local_links.add(target)
        if feature == FEATURE and name in ("analysis", "evidence"):
            require(GATE_EXCEPTION in local_links, f"missing gate 1.2 exception link in {name}")
    spec = (feature / "spec.md").read_text(encoding="utf-8")
    tasks = (feature / "tasks.md").read_text(encoding="utf-8")
    ids = re.findall(r"^- \*\*((?:FR|SC)-\d+)\*\*", spec, re.M)
    expected = [f"{prefix}-{n:03}" for prefix, count in [("FR", requirements), ("SC", criteria)]
                for n in range(1, count + 1)]
    require(ids == expected, "requirement set changed, review traceability")
    rows = re.findall(r"^- \[[ x]\] (T\d+) (.+)$", tasks, re.M)
    require([k for k, _ in rows] == [f"T{i:03}" for i in range(1, 18)], "missing or duplicate task")
    coverage = {key: [] for key in ids}
    for key, text in rows:
        refs = set(re.findall(r"\b(?:FR|SC)-\d+\b", text))
        require(refs and refs <= coverage.keys(), f"unmapped or unknown reference in {key}")
        for ref in refs:
            coverage[ref].append(key)
    for key, tasks_for_key in coverage.items():
        require(tasks_for_key, f"no task for {key}")
        print(key, *tasks_for_key)
    require(all(1 <= int(n) <= stories for n in re.findall(r"\[US(\d+)\]", tasks)),
            "unknown story")
    for story in range(1, stories + 1):
        require(f"### User Story {story} " in spec and f"[US{story}]" in tasks, "missing story")
    print(f"{feature.name} {len(coverage)} covered FR/SC, {len(rows)} mapped tasks, {stories} stories")


def check_assessment(record):
    """Keep the original run separate from the current assessment and site decisions."""
    held = "015 site policies"
    section = "### Disposition of retention requirements\n"
    require(record.count(section) == 1, held)
    policy = record.split(section)[1].split("\n##", 1)[0]
    rows = [line for line in policy.splitlines() if line.startswith("|")]
    require(rows[:2] == ["| Class | Synthetic boundary and evidence | Site status |",
                         "|---|---|---|"], held)
    # This historical record predates any site policy approval.
    expected = {"Facts", "References", "Receipts", "History", "Audit", "Trust", "Recovery", "Exports"}
    for row in rows[2:]:
        cells = [cell.strip() for cell in row.split("|")]
        require(len(cells) == 5 and not cells[0] and not cells[4] and cells[1] in expected
                and cells[2] and cells[3] == "Open", held)
        expected.remove(cells[1])
    require(not expected, held)

    reason = "015 assessment inputs"
    section = "### Frozen candidate and installed outcomes\n"
    require(record.count(section) == 1, reason)
    frozen = record.split(section)[1].split("\n##", 1)[0]
    handoff = (PERSISTENT / "assessment.md").read_text(encoding="utf-8")
    header = "| Input | Revision or SHA-256 |\n|---|---|\n"
    require(frozen.count(header) == 1, reason)
    rows = frozen.split(header)[1].split("\n\n", 1)[0].splitlines()
    labels = ("Assembly", "Specification", "Code", "Offline writer built twice identically",
              "Installation and control scope")
    require(len(rows) == len(labels), reason)
    for label, row, length in zip(labels, rows, (40, 40, 40, 64, 64)):
        require(re.fullmatch(rf"\| {label} \| `[a-f0-9]{{{length}}}` \|", row), reason)
        copies = [line for line in handoff.splitlines() if line.startswith(f"| {label} |")]
        require(copies == [row], reason)


def check_release_record(expected):
    record = (PERSISTENT / "evidence.md").read_text(encoding="utf-8")
    check_assessment(record)
    start = "## 015 release responsibilities and control evidence"
    require(record.count(start) == 1, "015 release responsibilities")
    section = record.split(start)[1].split("\n## ")[0]
    responsibilities = [
        "| Sponsor | Brett |",
        "| Operations coordinator | Opensoft |",
        "| Nominating authority | Each participant for its own decision makers |",
    ]
    rows = [line for line in section.splitlines() if line.startswith("|")]
    require(rows[2:5] == responsibilities, "015 release responsibilities")
    records = rows[7:]
    matched = [re.fullmatch(r"\| (PD\d+\.\d+) \| (Local|Open) \| ([^|]+) \|", row)
               for row in records]
    require(all(matched) and [m[1] for m in matched] == [key for key, _ in expected]
            and all(".py" in m[3] for m in matched), "015 release coverage")
    # Bind reviewed scenario-to-file associations without depending on a local code leg.
    references = []
    for row in matched:
        tokens = re.findall(r"[a-z_0-9]+(?:\.py)?", row[3])
        files = [token for token in tokens if token.endswith(".py")]
        references.append(row[1] + " " + ",".join(files))
    approved = "7b916d31bcde23cfffd5ffce12b299e57bbbe72b574c3a5b4dae0a451050dcfb"
    require(sha256("\n".join(references).encode()).hexdigest() == approved, "015 release coverage")


def check_persistent():
    archive = ROOT / "openspec/changes/archive"
    source = archive / "2026-12-19-add-persistent-deployment-profile/specs"
    delta = (source / "persistent-deployment-profile/spec.md").read_text(encoding="utf-8")
    companion = archive / "2026-12-19-amend-015-synthetic-qualification/specs"
    overlay = (companion / "persistent-deployment-profile/spec.md").read_text(encoding="utf-8")
    ratified = "8a5cd46fe21c6aa98a62159b892734a6ac72c3ac243f31b8fd1a5f416224bab7"
    require(sha256(overlay.encode()).hexdigest() == ratified, "changed 015 amendment")
    approved = "ed7bcdc6b2ef88d06e6c992e0bc94977c394100554434d03088c003f8be87be3"
    require(sha256(delta.encode()).hexdigest() == approved, "changed 015 source")
    current = ROOT / "openspec/specs/persistent-deployment-profile/spec.md"
    # The admitted source already incorporates the ratified PD5 amendment.
    canonical = "# Persistent deployment profile\n\n" + delta.replace(
        "## ADDED Requirements", "## Requirements")
    require(current.read_text(encoding="utf-8") == canonical, "changed 015 canonical profile")

    expected = []
    for group in delta.split("### Requirement: ")[1:]:
        key = group.split()[0]
        titles = re.findall(r"^#### Scenario: (.+)$", group, re.M)
        expected.extend((f"{key}.{n}", title) for n, title in enumerate(titles, 1))

    matrix = (PERSISTENT / "matrix.md").read_text(encoding="utf-8")
    rows = re.findall(r"^\| (PD\d+\.\d+) \| ([^|]+) \| ", matrix, re.M)
    require(len(rows) == 37 and rows == expected, "015 scenario inventory")
    # Changes to assignments or status need explicit review alongside new evidence.
    planned = "c8c199ee5351f73eb5a04e0371713841589efe606b53f40945712b460ad0fbcd"
    require(sha256(matrix.encode()).hexdigest() == planned, "changed 015 mapping")
    check_release_record(expected)
    print("37 mapped scenarios, no qualification inferred")


def check_matrix():
    features = sorted((ROOT/"specs").glob("[0-9][0-9][0-9]-*"))
    require([p.name[:3] for p in features] == [f"{n:03}" for n in range(1, 16)]
            and features[-1] == PERSISTENT, "missing feature inventory")
    # The frozen retrospective ends at 014. The 015 plan is checked separately.
    features = features[:-1]
    matrix = (features[-1]/"matrix.md").read_text(encoding="utf-8")
    expected_hash = "4a8e8fba8b3f99d4d38700514cdacc6975872393fb071920932596383072ade6"
    require(sha256(matrix.encode()).hexdigest() == expected_hash, "review changed observations")
    rows = [line.split(" | ") for line in matrix.splitlines() if re.match(r"^\| \d", line)]
    expected = []
    for folder in features:
        spec = (folder/"spec.md").read_text(encoding="utf-8")
        names = re.findall(r"^- \*\*((?:FR|SC)-\d{3})\*\*", spec, re.M)
        require((folder/"evidence.md").read_text(encoding="utf-8").strip(), "missing observed results")
        expected.extend((folder.name, key) for key in names)
    require(len(rows) == len(expected) == 204, "missing evidence row")
    for cells, (slug, key) in zip(rows, expected, strict=True):
        require(len(cells) == 4, "invalid observation")
        identity, scope, observation, link = cells
        require(identity == f"| {slug[:3]}.{key}", "wrong requirement")
        require(scope in ("local", "installed", "controlled"), "unobserved scope")
        require(len(observation.strip()) >= 10, "missing observation")
        require(link == f"[{slug[4:]}](../{slug}/evidence.md) |", "foreign evidence")
    print("204 distinct evidence references, including retrospective 001")


if __name__ == "__main__":
    check_cli()
    check_trace(FEATURE, "authority", 7, 4, 3)
    check_trace(ROOT / "specs/003-durable-delivery", "delivery", 10, 5, 4)
    check_trace(ROOT / "specs/004-exchange-api", "exchange", 10, 5, 4)
    check_trace(ROOT / "specs/005-exchange-administration", "management", 10, 5, 4)
    check_trace(ROOT / "specs/006-openemr-read-assessment", "assessment", 10, 5, 4)
    check_trace(ROOT / "specs/007-frappe-integration", "session", 10, 5, 4)
    check_trace(ROOT / "specs/008-frappe-administration-screen", "screen", 10, 5, 4)
    check_trace(ROOT / "specs/009-participant-opt-in", "participant", 10, 5, 4)
    check_trace(ROOT / "specs/010-installed-peer-exchange", "installed", 10, 5, 4)
    check_trace(ROOT / "specs/011-exchange-recovery", "recovery", 10, 5, 4)
    check_trace(ROOT / "specs/012-exchange-package", "package", 10, 5, 4)
    check_trace(ROOT / "specs/013-exchange-upgrades", "upgrade", 10, 5, 4)
    check_trace(ROOT / "specs/014-exchange-operations", "operations", 10, 5, 4)
    check_trace(PERSISTENT, "persistent", 12, 5, 5)
    check_matrix()
    check_persistent()
