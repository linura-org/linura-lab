"""Regression tests for structural plan checks, not Lab behavior."""
from copy import deepcopy
from pathlib import Path
import sys
import tempfile
import tomllib
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))
from check_architecture import (  # noqa: E402
    INVARIANTS, MANDATORY, STAGE_IDS, TARGETS,
    document_errors, foundation_errors, ledger_errors, safe_regular_file,
)


class ContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.ledger = tomllib.loads((ROOT / "contracts/roadmap.toml").read_text())
        cls.foundation = tomllib.loads((ROOT / "contracts/foundation.toml").read_text())
        cls.qualification = (ROOT / "docs/QUALIFICATION.md").read_text()

    def reject_ledger(self, change, phrase):
        candidate = deepcopy(self.ledger)
        change(candidate)
        self.assertTrue(
            any(phrase in e for e in ledger_errors(candidate, self.qualification)),
            ledger_errors(candidate, self.qualification),
        )

    def reject_foundation(self, change, phrase):
        candidate = deepcopy(self.foundation)
        change(candidate)
        self.assertTrue(
            any(phrase in e for e in foundation_errors(candidate, self.ledger)),
            foundation_errors(candidate, self.ledger),
        )

    def test_baseline(self):
        self.assertEqual(ledger_errors(self.ledger, self.qualification), [])
        self.assertEqual(foundation_errors(self.foundation, self.ledger), [])
        self.assertEqual(document_errors(ROOT), [])

    def test_forward_or_self_dependency(self):
        self.reject_ledger(lambda l: l["stage"][1]["requires"].append("L20"), "forward dependency")
        self.reject_ledger(lambda l: l["stage"][1]["requires"].append("L01"), "self")

    def test_duplicate_stage(self):
        self.reject_ledger(lambda l: l["stage"][2].update(id="L01"), "distinct")

    def test_removed_stage(self):
        self.reject_ledger(lambda l: l["stage"].pop(-2), "scope")

    def test_bad_family(self):
        self.reject_ledger(lambda l: l["stage"][1]["qualification_families"].append("Q99"), "undefined")

    def test_missing_stage_from_release(self):
        self.reject_ledger(lambda l: l["stage"][-1].update(requires=["L01"]), "transitively")

    def test_missing_release_family(self):
        self.reject_ledger(lambda l: l["stage"][-1]["qualification_families"].remove("LAB-Q09"), "include all")

    def test_false_pass(self):
        self.reject_ledger(lambda l: l["stage"][0].update(qualification_status="passed"), "evidence-bearing")
        self.reject_foundation(lambda l: l["readiness_target"][0].update(result="passed"), "evidence-bearing")

    def test_automatic_support_promotion(self):
        self.reject_ledger(lambda l: l.update(no_automatic_support_promotion=False), "prohibited")
        self.reject_foundation(lambda l: l.update(no_automatic_support_promotion=False), "prohibited")

    def test_removed_gate_definition(self):
        self.assertTrue(ledger_errors(self.ledger, self.qualification.replace("| LAB-Q09 |", "| deleted |")))

    def test_missing_real_prerequisites(self):
        self.reject_ledger(lambda l: l["stage"][10].update(real_prerequisites=""), "missing real_prerequisites")

    def test_missing_safety_ancestry(self):
        self.reject_ledger(lambda l: l["stage"][10].update(requires=["L03"]), "critical safety ancestry")

    def test_wrong_ledger_kind(self):
        self.reject_ledger(lambda l: l.update(ledger_kind="live-status"), "target-only")

    def test_malformed_stage_gates(self):
        self.reject_ledger(lambda l: l["stage"][-1].update(qualification_families=[{}]), "malformed")

    def test_malformed_stage_requires(self):
        self.reject_ledger(lambda l: l["stage"][3].update(requires=[[]]), "invalid dependencies")

    def test_malformed_root(self):
        self.assertTrue(ledger_errors([], self.qualification))
        self.assertTrue(foundation_errors([], self.ledger))
        self.assertTrue(foundation_errors(self.foundation, {"stage": [{}]}))

    def test_missing_invariant(self):
        self.reject_foundation(lambda f: f["invariant"].pop(), "invariant IDs")

    def test_orphan_invariant(self):
        self.reject_foundation(lambda f: f["invariant"][0].update(established_by=["L99"]), "unknown invariant owner")

    def test_unmapped_invariant_gate(self):
        self.reject_foundation(lambda f: f["invariant"][0].update(qualification_families=["LAB-Q09"]), "owner stages")

    def test_artifact_ownership_and_family_removal(self):
        for iid in ("LAB-I06", "LAB-I13"):
            row = next(r for r in self.foundation["invariant"] if r["id"] == iid)
            for field in ("established_by", "qualification_families"):
                for value in row[field]:
                    with self.subTest(invariant=iid, field=field, removed=value):
                        def remove_requirement(f):
                            target = next(r for r in f["invariant"] if r["id"] == iid)
                            target[field].remove(value)
                        self.reject_foundation(remove_requirement, "missing artifact owner")

    def test_removed_readiness_target(self):
        self.reject_foundation(lambda f: f["readiness_target"].pop(4), "inventory changed")

    def test_waived_readiness_target(self):
        self.reject_foundation(lambda f: f["readiness_target"][5].update(mandatory_for_planned_release=False), "cannot be waived")

    def test_changed_target_owner(self):
        self.reject_foundation(lambda f: f["readiness_target"][3].update(kind="lab"), "owner kind")

    def test_generic_target_cannot_depend_on_product(self):
        self.reject_foundation(lambda f: f["readiness_target"][6]["requires"].append("linura-a"), "standalone Lab target")

    def test_linura_c_does_not_require_b(self):
        self.reject_foundation(lambda f: f["readiness_target"][5]["requires"].append("linura-b"), "do not introduce B")

    def test_target_requires_unknown_or_future(self):
        self.reject_foundation(lambda f: f["readiness_target"][0]["requires"].append("lab-release-closure"), "forward dependency")

    def test_lost_release_target(self):
        self.reject_foundation(lambda f: f["readiness_target"][-1]["requires"].remove("linura-c"), "depend on all mandatory")

    def test_target_stage_does_not_cover_gate(self):
        self.reject_foundation(lambda f: f["readiness_target"][0].update(qualification_families=["LAB-Q09"]), "owning stage")

    def test_malformed_target(self):
        self.reject_foundation(lambda f: f["readiness_target"][0].update(requires=[{}]), "invalid dependencies")
        self.reject_foundation(lambda f: f["readiness_target"][0].update(proof=" "), "absent independently")

    def test_missing_cross_target_dependency(self):
        self.reject_foundation(lambda f: f["readiness_target"][5].update(requires=["linura-a"]), "readiness safety ancestry")

    def test_scope_mutation_sweep(self):
        for idx, sid in enumerate(STAGE_IDS):
            with self.subTest(stage=sid):
                mutant = deepcopy(self.ledger)
                mutant["stage"].pop(idx)
                self.assertTrue(ledger_errors(mutant, self.qualification))
        for idx, iid in enumerate(INVARIANTS):
            with self.subTest(invariant=iid):
                mutant = deepcopy(self.foundation)
                mutant["invariant"].pop(idx)
                self.assertTrue(foundation_errors(mutant, self.ledger))
        for idx, tid in enumerate(TARGETS):
            for mutation in ("remove", "waive", "fake-pass", "erase-proof"):
                with self.subTest(target=tid, mutation=mutation):
                    mutant = deepcopy(self.foundation)
                    target = mutant["readiness_target"][idx]
                    if mutation == "remove":
                        mutant["readiness_target"].pop(idx)
                    elif mutation == "waive":
                        target["mandatory_for_planned_release"] = False
                    elif mutation == "fake-pass":
                        target["status"] = "passed"
                    else:
                        target["proof"] = ""
                    self.assertTrue(foundation_errors(mutant, self.ledger))


class DocumentTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        for name in MANDATORY:
            p = self.root / name
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text("Fixture for document checking\n")

    def test_contained_relative_link(self):
        (self.root / "docs/CONTROL.md").write_text("[README](../README.md)\n")
        self.assertEqual(document_errors(self.root), [])

    def test_missing_or_absolute_link(self):
        (self.root / "README.md").write_text("[missing](nothing.md)\n[abs](/etc/passwd)\n")
        out = document_errors(self.root)
        self.assertTrue(any("missing or escaped" in e for e in out))
        self.assertTrue(any("unsafe local" in e for e in out))

    def test_escaping_and_encoded_link(self):
        (self.root / "README.md").write_text("[escaped](%2e%2e/out.md)\n")
        self.assertTrue(any("unsafe link" in e for e in document_errors(self.root)))

    def test_symlink_in_path(self):
        (self.root / "symlink").symlink_to(self.root / "docs", target_is_directory=True)
        (self.root / "README.md").write_text("[alias](symlink/CONTROL.md)\n")
        self.assertFalse(safe_regular_file(self.root, self.root / "symlink/CONTROL.md"))
        self.assertTrue(any("unsafe link" in e for e in document_errors(self.root)))

    def test_symlink_mandatory_file(self):
        p = self.root / "docs/CONTROL.md"
        p.unlink()
        p.symlink_to(self.root / "README.md")
        self.assertTrue(any("missing or unsafe required file" in e for e in document_errors(self.root)))

    def test_missing_artifact_contract(self):
        (self.root / "docs/ARTIFACTS.md").unlink()
        self.assertIn("missing or unsafe required file: docs/ARTIFACTS.md",
                      document_errors(self.root))

    def test_unsafe_scheme(self):
        (self.root / "README.md").write_text("[danger](file:///etc/passwd)\n")
        self.assertTrue(any("unsupported link scheme" in e for e in document_errors(self.root)))

    def test_fenced_example_not_link(self):
        (self.root / "README.md").write_text("````markdown\n[example](not-a-file)\n```\n````\n")
        self.assertEqual(document_errors(self.root), [])

    def test_unclosed_fence(self):
        (self.root / "README.md").write_text("```mermaid\nflowchart TD\n")
        self.assertTrue(any("unclosed fenced block" in e for e in document_errors(self.root)))


if __name__ == "__main__":
    unittest.main()
