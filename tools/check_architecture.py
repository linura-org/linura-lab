#!/usr/bin/env python3
"""Validate the initial design ledger and local docs; not runtime qualification."""
from __future__ import annotations

import re
import sys
import tomllib
from pathlib import Path
from typing import Any
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
LEDGER = "contracts/roadmap.toml"
QUALIFICATION = "docs/QUALIFICATION.md"
MANDATORY = (
    "README.md", "ARCHITECTURE.md", "ROADMAP.md", "SECURITY.md", "AGENTS.md",
    "docs/BOUNDARIES.md", "docs/ENGINEERING.md", QUALIFICATION,
    "docs/OPERATIONS.md", "docs/adr/0001-foundation.md", LEDGER, "LICENSE",
    "tools/check_architecture.py", "tests/tooling/test_check_architecture.py",
)
MILESTONES = ("v0.0", "v0.1", "v0.2", "v0.3", "v0.4", "v1.0")
STATUS_FIELDS = {
    "design_status": "proposed",
    "implementation_status": "not-started",
    "qualification_status": "not-run",
    "production_status": "not-qualified",
}


def ledger_errors(ledger: dict[str, Any], qualification_text: str) -> list[str]:
    errors: list[str] = []
    if ledger.get("schema_version") != 1:
        errors.append("unsupported ledger schema")
    if ledger.get("ledger_status") != "proposed":
        errors.append("initial ledger must remain explicitly proposed")
    if ledger.get("qualification_namespace") != "LAB-Q":
        errors.append("qualification IDs must be namespaced")
    if ledger.get("no_automatic_support_promotion") is not True:
        errors.append("automatic support promotion must be prohibited")
    stages = ledger.get("stage")
    if not isinstance(stages, list) or not stages:
        return errors + ["missing stage inventory"]
    if not all(isinstance(stage, dict) for stage in stages):
        return errors + ["stage entries must be tables"]
    published_families = re.findall(r"^\| (LAB-Q\d{2}) \|", qualification_text, re.M)
    families = set(published_families)
    expected_families = {f"LAB-Q{i:02d}" for i in range(1, 16)}
    if families != expected_families or len(published_families) != len(families):
        errors.append("qualification family definitions missing, duplicated or unknown")
    ids = [stage.get("id") for stage in stages]
    if any(not isinstance(sid, str) for sid in ids):
        return errors + ["invalid stage ID"]
    if ids != [f"L{i:02d}" for i in range(len(stages))] or len(ids) != len(set(ids)):
        errors.append("stage IDs must be distinct, contiguous and ordered from L00")
    covered: set[str] = set()
    closure: dict[str, set[str]] = {}
    previous_milestone = -1
    for stage in stages:
        sid = stage["id"]
        for key in ("title", "scope", "real_prerequisites"):
            if not isinstance(stage.get(key), str) or not stage[key].strip():
                errors.append(f"{sid}: missing {key}")
        for key in ("deliverables", "exit_criteria"):
            rows = stage.get(key)
            if not isinstance(rows, list) or len(rows) < 2 or not all(
                isinstance(row, str) and row.strip() for row in rows
            ):
                errors.append(f"{sid}: expected at least two scoped {key}")
        for key, expected in STATUS_FIELDS.items():
            if stage.get(key) != expected:
                errors.append(
                    f"{sid}: {key} is not the initial proposed state; "
                    "introduce a reviewed evidence-bearing status mechanism, not a claimed pass"
                )
        milestone = stage.get("milestone")
        if milestone not in MILESTONES:
            errors.append(f"{sid}: unknown milestone")
        else:
            index = MILESTONES.index(milestone)
            if index < previous_milestone:
                errors.append(f"{sid}: milestone order regressed")
            previous_milestone = index
        deps = stage.get("requires")
        if not isinstance(deps, list) or not all(isinstance(d, str) for d in deps):
            errors.append(f"{sid}: invalid dependencies")
            deps = []
        if len(set(deps)) != len(deps):
            errors.append(f"{sid}: duplicate dependency")
        if sid != "L00" and not deps:
            errors.append(f"{sid}: non-foundation stage missing predecessor")
        ancestors: set[str] = set()
        for dep in deps:
            if dep == sid or dep not in closure:
                errors.append(f"{sid}: unknown, self or forward dependency {dep}")
                continue
            ancestors.add(dep)
            ancestors.update(closure[dep])
        closure[sid] = ancestors
        gates = stage.get("qualification_families")
        if not isinstance(gates, list) or not gates or not all(isinstance(g, str) for g in gates):
            errors.append(f"{sid}: missing qualification family")
            continue
        if len(set(gates)) != len(gates) or not set(gates) <= families:
            errors.append(f"{sid}: duplicate or undefined qualification family")
        covered.update(gates)
    terminal = ledger.get("complete_release_stage")
    if terminal != ids[-1] or not isinstance(terminal, str):
        errors.append("release stage must be last and declared")
    elif closure.get(terminal) != set(ids[:-1]):
        errors.append("release stage must depend transitively on every predecessor")
    if stages[-1].get("milestone") != ledger.get("release_target"):
        errors.append("release stage milestone does not match release target")
    if set(stages[-1].get("qualification_families", [])) != families:
        errors.append("release stage must include all defined qualification families")
    if covered != families:
        errors.append("ledger family coverage incomplete")
    # Nonterminal coverage prevents a release-only placeholder for a needed family.
    pre_release = {g for s in stages[:-1] for g in s.get("qualification_families", [])}
    if pre_release != families:
        errors.append("each family must be addressed before release closure")
    return errors


def document_errors(root: Path) -> list[str]:
    errors = []
    for path in MANDATORY:
        if not (root / path).is_file() or (root / path).is_symlink():
            errors.append(f"missing or unsafe required file: {path}")
    docs = sorted(root.glob("*.md")) + sorted((root / "docs").rglob("*.md"))
    for doc in docs:
        if doc.is_symlink():
            errors.append(f"symlink document: {doc.relative_to(root)}")
            continue
        content = doc.read_text(encoding="utf-8")
        for target in re.findall(r"\]\(([^)\s]+)\)", content):
            parts = urlsplit(target)
            if parts.scheme or parts.netloc or not parts.path:
                continue
            local = (doc.parent / unquote(parts.path)).resolve()
            if not local.is_relative_to(root.resolve()) or not local.exists():
                errors.append(f"{doc.relative_to(root)}: missing or escaped link {target}")
        if content.count("```") % 2:
            errors.append(f"{doc.relative_to(root)}: unclosed fenced block")
    return errors


def main() -> int:
    try:
        ledger = tomllib.loads((ROOT / LEDGER).read_text(encoding="utf-8"))
        qualification = (ROOT / QUALIFICATION).read_text(encoding="utf-8")
        errors = document_errors(ROOT) + ledger_errors(ledger, qualification)
    except (OSError, ValueError, TypeError) as exc:
        errors = [f"cannot validate design: {exc}"]
    if errors:
        for error in errors:
            print(error, file=sys.stderr)
        return 1
    print(f"Design checks passed: {len(ledger['stage'])} stages, 15 qualification families; no runtime or hardware qualification claimed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
