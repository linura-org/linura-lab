"""Regression tests for the architecture ledger checker, not Lab behavior."""
from copy import deepcopy
from pathlib import Path
import sys
import tomllib
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))
from check_architecture import document_errors, ledger_errors  # noqa: E402


class LedgerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.baseline = tomllib.loads((ROOT / "contracts/roadmap.toml").read_text())
        cls.qualification = (ROOT / "docs/QUALIFICATION.md").read_text()

    def reject(self, change, phrase):
        ledger = deepcopy(self.baseline)
        change(ledger)
        self.assertTrue(any(phrase in err for err in ledger_errors(ledger, self.qualification)))

    def test_baseline(self):
        self.assertEqual(ledger_errors(self.baseline, self.qualification), [])
        self.assertEqual(document_errors(ROOT), [])

    def test_forward_or_self_dependency(self):
        self.reject(lambda l: l["stage"][1]["requires"].append("L20"), "forward dependency")
        self.reject(lambda l: l["stage"][1]["requires"].append("L01"), "self")

    def test_duplicate_stage(self):
        self.reject(lambda l: l["stage"][2].update(id="L01"), "distinct")

    def test_bad_family(self):
        self.reject(lambda l: l["stage"][1]["qualification_families"].append("Q99"), "undefined")

    def test_missing_stage_from_release(self):
        self.reject(lambda l: l["stage"][-1].update(requires=["L01"]), "transitively")

    def test_missing_release_family(self):
        self.reject(lambda l: l["stage"][-1]["qualification_families"].remove("LAB-Q09"), "include all")

    def test_false_pass(self):
        self.reject(lambda l: l["stage"][0].update(qualification_status="passed"), "evidence-bearing")

    def test_automatic_support_promotion(self):
        self.reject(lambda l: l.update(no_automatic_support_promotion=False), "prohibited")

    def test_removed_gate_definition(self):
        self.assertTrue(ledger_errors(self.baseline, self.qualification.replace("| LAB-Q09 |", "| deleted |")))

    def test_missing_real_prerequisites(self):
        self.reject(lambda l: l["stage"][10].update(real_prerequisites=""), "missing real_prerequisites")


if __name__ == "__main__":
    unittest.main()
