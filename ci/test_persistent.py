"""Mutation checks for the 015 plan and the frozen 014 evidence boundary."""
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
import re
import runpy
import unittest
from unittest.mock import patch

TRACE = Path(__file__).resolve().with_name("trace.py")
ROOT = TRACE.parents[1]
FEATURE = ROOT / "specs/015-persistent-deployment-profile"
CHANGE = ROOT / "openspec/changes/archive/2026-12-19-add-persistent-deployment-profile"
CURRENT = ROOT / "openspec/specs/persistent-deployment-profile/spec.md"
SOURCE = CHANGE / "specs/persistent-deployment-profile/spec.md"


class PersistentTrace(unittest.TestCase):
    def test_reproduction_commands(self):
        text = (FEATURE / "quickstart.md").read_text(encoding="utf-8")
        section = text.split("### Reproduce automatic qualification", 1)[1].split("### ", 1)[0]
        loops = re.findall(r"^for suite in ([a-z_ ]+)$", section, re.M)
        expected = ("qualification day handoff expiry journal live live_roles profile_contact "
                    "review rotation simulation simulation_clock terminal trial trial_boundary trial_clock")
        with self.subTest("complete host inventory"):
            self.assertEqual(len(loops), 1)
            self.assertCountEqual(loops[0].split(), expected.split())
            self.assertIn('echo "Host suite $suite"', section)
            self.assertIn('python3 -IB "code/persistent/test_${suite}.py" -v', section)
        with self.subTest("offline fixtures"):
            self.assertIn("comet_contact", text)
            self.assertIn("live_desk", text)
            self.assertIn("24.11.1", text)
        with self.subTest("build order"):
            self.assertNotIn("repeats the locked input and build checks", section)
            self.assertIn("same frozen inputs", section)

    def test_current_scenario_totals(self):
        expected = SOURCE.read_text(encoding="utf-8").count("#### Scenario: ")
        for name in ("spec.md", "checklists/requirements.md"):
            with self.subTest(name=name):
                text = (FEATURE / name).read_text(encoding="utf-8")
                self.assertEqual(re.findall(r"\b(\d+) acceptance scenarios\b", text),
                                 [str(expected)])

    def test_retention_disposition_per_class(self):
        path = FEATURE / "evidence.md"
        row = next(line for line in path.read_text(encoding="utf-8").splitlines()
                   if line.startswith("| Receipts | Private ledger."))
        for replacement in (row.replace("Open", "Approved"), row.replace("Receipts", "References"),
                            "| Receipts |   | Open |", row + "\n| invalid |"):
            with self.subTest(replacement=replacement):
                self.reject(path, row, replacement, "015 site policies")
        self.reject(path, "| Class | Synthetic boundary and evidence | Site status |",
                    "| Missing |", "015 site policies")

    def test_assessment_matches_measured_inputs(self):
        scope = "a4434e71e7bb8e5133a3e93403151888bc478a08ad17d300f5cee5607951ec23"
        for name in ("assessment.md", "evidence.md"):
            with self.subTest(name=name):
                self.reject(FEATURE / name, scope, "b" + scope[1:], "015 assessment inputs")

    def test_complete_plan(self):
        with redirect_stdout(StringIO()) as out:
            runpy.run_path(str(TRACE), run_name="__main__")
        self.assertIn("204 distinct evidence references", out.getvalue())
        self.assertIn(f"{FEATURE.name} 17 covered FR/SC, 17 mapped tasks, 5 stories", out.getvalue())
        self.assertIn("37 mapped scenarios, no qualification inferred", out.getvalue())

    def reject(self, target, old, new, reason):
        read = Path.read_text

        def changed(path, *args, **kwargs):
            text = read(path, *args, **kwargs)
            if path == target:
                self.assertIn(old, text)
                return text.replace(old, new, 1)
            return text

        with patch.object(Path, "read_text", changed), redirect_stdout(StringIO()):
            with self.assertRaisesRegex(SystemExit, reason):
                runpy.run_path(str(TRACE), run_name="__main__")

    def test_release_policy_control_and_substituted_reference(self):
        path = FEATURE / "evidence.md"
        self.assertIn("| PD8.1 | Open | test_endurance.py", path.read_text())
        self.reject(path, "| PD8.1 | Open | test_endurance.py", "| PD8.1 | Open | test_continuity.py",
                    "015 release coverage")

    def test_release_responsibilities_and_scenario_receipts(self):
        path = FEATURE / "evidence.md"
        # Check the gate first so an absent release section is a real failure.
        with redirect_stdout(StringIO()):
            api = runpy.run_path(str(TRACE))
        self.assertIn("check_release_record", api)
        for role in ("Sponsor | Brett", "Operations coordinator | Opensoft",
                     "Nominating authority | Each participant for its own decision makers"):
            self.reject(path, role, "Reassigned | Other", "015 release responsibilities")
        self.reject(path, "| PD5.9 |", "| PD5.8 |", "015 release coverage")
        self.reject(path, "| PD4.5 |", "| PD4.5 | unverified |", "015 release coverage")
        self.reject(path, "| PD9.3 |", "| PD9.3 | private-marker |", "015 release coverage")

    def test_frozen_predecessor(self):
        self.reject(ROOT / "specs/014-exchange-operations/matrix.md", "| 001.FR-001 |",
                    "| 015.FR-001 |", "review changed observations")

    def test_unmapped(self):
        self.reject(FEATURE / "tasks.md", "[FR-001, FR-012]", "", "unmapped .*T001")

    def test_unknown_story(self):
        self.reject(FEATURE / "tasks.md", "T007 [US2]", "T007 [US6]", "unknown story")

    def test_archived_profile_matches_ratified_requirements(self):
        source = SOURCE.read_text(encoding="utf-8")
        profile = CURRENT.read_text(encoding="utf-8")
        self.assertEqual(profile, "# Persistent deployment profile\n\n"
                         + source.replace("## ADDED Requirements", "## Requirements"))
        self.assertEqual(profile.count("### Requirement: "), 9)
        self.assertEqual(profile.count("#### Scenario: "), 37)

    def test_substituted_canonical_profile(self):
        self.reject(CURRENT, "1,440-second", "60-second", "changed 015 canonical profile")

    def test_substituted_source(self):
        self.reject(SOURCE, "Clean start", "Unapproved start", "changed 015 source")

    def test_substituted_amendment(self):
        path = ROOT / "openspec/changes/archive/2026-12-19-amend-015-synthetic-qualification/specs"
        self.reject(path / "persistent-deployment-profile/spec.md", "1,440-second",
                    "60-second", "changed 015 amendment")

    def test_omitted_simulation_evidence(self):
        self.reject(FEATURE / "matrix.md", "PD5.9", "PD5.8", "015 scenario inventory")

    def test_unreviewed_clock(self):
        self.reject(SOURCE, "480-second windows", "481-second windows", "changed 015 source")

    def test_duplicate_scenario(self):
        self.reject(FEATURE / "matrix.md", "PD9.3", "PD9.2", "015 scenario inventory")

    def test_mismatched_title(self):
        self.reject(FEATURE / "matrix.md", "Clean start", "Boundary violation",
                    "015 scenario inventory")

    def test_wrong_task(self):
        self.reject(FEATURE / "matrix.md", "T005–006", "T011–012", "changed 015 mapping")

    def test_false_claim(self):
        self.reject(FEATURE / "matrix.md", "| Open |", "| Passed |", "changed 015 mapping")


if __name__ == "__main__":
    unittest.main()
