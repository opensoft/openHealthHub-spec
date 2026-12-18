"""Mutation checks for the Phase 2 handoffs. No repository writes."""
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
import runpy
import unittest
from unittest.mock import patch

TRACE = Path(__file__).with_name("trace.py")
TASKS = TRACE.parents[1] / "specs/003-durable-delivery/tasks.md"


class Trace(unittest.TestCase):
    def check(self, old, new, target=TASKS):
        read = Path.read_text

        def changed(path, *args, **kwargs):
            text = read(path, *args, **kwargs)
            if path == target:
                self.assertIn(old, text)
                return text.replace(old, new, 1)
            return text

        with patch.object(Path, "read_text", changed), redirect_stdout(StringIO()):
            with self.assertRaises(SystemExit):
                runpy.run_path(str(TRACE), run_name="__main__")

    def test_operations_unmapped(self):
        self.check("[FR-001, FR-002, FR-003, SC-001]", "",
                   TRACE.parents[1] / "specs/014-exchange-operations/tasks.md")

    def test_operations_story(self):
        self.check("T010 [US3]", "T010 [US6]",
                   TRACE.parents[1] / "specs/014-exchange-operations/tasks.md")

    def test_operations_missing_criterion(self):
        self.check("**SC-005**", "**SC-009**",
                   TRACE.parents[1] / "specs/014-exchange-operations/spec.md")

    def test_operations_inventory_omission(self):
        self.check("| 001.FR-001 |", "| 999.FR-001 |",
                   TRACE.parents[1] / "specs/014-exchange-operations/matrix.md")

    def test_operations_wrong_evidence(self):
        self.check("../003-durable-delivery/evidence.md", "../004-exchange-api/evidence.md",
                   TRACE.parents[1] / "specs/014-exchange-operations/matrix.md")

    def test_operations_unobserved(self):
        self.check("| installed |", "| skipped |",
                   TRACE.parents[1] / "specs/014-exchange-operations/matrix.md")

    def test_operations_foreign_scope(self):
        self.check("014.FR-008 | installed", "014.FR-008 | local",
                   TRACE.parents[1] / "specs/014-exchange-operations/matrix.md")

    def test_operations_substituted_claim(self):
        self.check("cold operation and four hidden faults", "no evidence collected",
                   TRACE.parents[1] / "specs/014-exchange-operations/matrix.md")

    def test_operations_empty_retrospective(self):
        source = TRACE.parents[1] / "specs/001-exchange-foundation/evidence.md"
        self.check(source.read_text(), "", source)

    def test_upgrade_unmapped(self):
        self.check("[FR-006, FR-007, SC-003]", "",
                   TRACE.parents[1] / "specs/013-exchange-upgrades/tasks.md")

    def test_upgrade_unknown_story(self):
        self.check("T008 [US2]", "T008 [US7]",
                   TRACE.parents[1] / "specs/013-exchange-upgrades/tasks.md")

    def test_upgrade_unknown_criterion(self):
        self.check("**SC-004**", "**SC-088**",
                   TRACE.parents[1] / "specs/013-exchange-upgrades/spec.md")

    def test_package_unmapped(self):
        self.check("[FR-004, FR-005, SC-002]", "",
                   TRACE.parents[1] / "specs/012-exchange-package/tasks.md")

    def test_package_unknown_story(self):
        self.check("T012 [US4]", "T012 [US8]",
                   TRACE.parents[1] / "specs/012-exchange-package/tasks.md")

    def test_package_changed_criterion(self):
        self.check("**SC-003**", "**SC-099**",
                   TRACE.parents[1] / "specs/012-exchange-package/spec.md")

    def test_recovery_unmapped(self):
        self.check("[FR-003, FR-004, FR-005, SC-002]", "",
                   TRACE.parents[1] / "specs/011-exchange-recovery/tasks.md")

    def test_recovery_unknown_story(self):
        self.check("T012 [US4]", "T012 [US5]",
                   TRACE.parents[1] / "specs/011-exchange-recovery/tasks.md")

    def test_recovery_missing_requirement(self):
        self.check("**FR-006**", "**FR-099**",
                   TRACE.parents[1] / "specs/011-exchange-recovery/spec.md")

    def test_installed_unmapped(self):
        self.check("[FR-001, FR-002, FR-003, FR-010, SC-001]", "",
                   TRACE.parents[1] / "specs/010-installed-peer-exchange/tasks.md")

    def test_installed_unknown_story(self):
        self.check("T012 [US4]", "T012 [US5]",
                   TRACE.parents[1] / "specs/010-installed-peer-exchange/tasks.md")

    def test_installed_missing_requirement(self):
        self.check("**FR-005**", "**FR-099**",
                   TRACE.parents[1] / "specs/010-installed-peer-exchange/spec.md")

    def test_participant_unmapped(self):
        self.check("[FR-001, FR-002, FR-003, FR-004, SC-001]", "",
                   TRACE.parents[1] / "specs/009-participant-opt-in/tasks.md")

    def test_participant_unknown_story(self):
        self.check("T012 [US4]", "T012 [US5]",
                   TRACE.parents[1] / "specs/009-participant-opt-in/tasks.md")

    def test_screen_unmapped(self):
        self.check("[FR-003, FR-004, SC-002]", "",
                   TRACE.parents[1] / "specs/008-frappe-administration-screen/tasks.md")

    def test_screen_unknown(self):
        self.check("[FR-010, SC-005]", "[FR-099]",
                   TRACE.parents[1] / "specs/008-frappe-administration-screen/tasks.md")

    def test_screen_invalid_story(self):
        self.check("T011 [US4]", "T011 [US7]",
                   TRACE.parents[1] / "specs/008-frappe-administration-screen/tasks.md")

    def test_frappe_unmapped(self):
        self.check("[FR-001, FR-002, FR-003, SC-001]", "",
                   TRACE.parents[1] / "specs/007-frappe-integration/tasks.md")

    def test_frappe_invalid_story(self):
        self.check("T012 [US4]", "T012 [US5]",
                   TRACE.parents[1] / "specs/007-frappe-integration/tasks.md")

    def test_assessment_unmapped(self):
        self.check("[FR-008, FR-009, SC-004, SC-005]", "",
                   TRACE.parents[1] / "specs/006-openemr-read-assessment/tasks.md")

    def test_assessment_story(self):
        self.check("T009 [US3]", "T009 [US8]",
                   TRACE.parents[1] / "specs/006-openemr-read-assessment/tasks.md")

    def test_management_audit(self):
        self.check("[FR-006, FR-007, FR-008, SC-003]", "[FR-099]",
                   TRACE.parents[1] / "specs/005-exchange-administration/tasks.md")

    def test_management_story(self):
        self.check("T012 [US4]", "T012 [US8]",
                   TRACE.parents[1] / "specs/005-exchange-administration/tasks.md")

    def test_exchange_unmapped(self):
        self.check("[FR-005, FR-006, SC-003]", "",
                   TRACE.parents[1] / "specs/004-exchange-api/tasks.md")

    def test_exchange_story(self):
        self.check("T010 [US3]", "T010 [US5]",
                   TRACE.parents[1] / "specs/004-exchange-api/tasks.md")

    def test_unmapped_task(self):
        self.check("[FR-001, FR-002, FR-003, SC-001]", "")

    def test_unrecognized_reference(self):
        self.check("[FR-010, SC-005]", "[FR-099, SC-005]")

    def test_missing_story(self):
        self.check("T009 [US2]", "T009 [US8]")


if __name__ == "__main__":
    # Isolated Python does not add the script directory to the module search path.
    PersistentTrace = runpy.run_path(str(TRACE.with_name("test_persistent.py")))["PersistentTrace"]
    unittest.main()
