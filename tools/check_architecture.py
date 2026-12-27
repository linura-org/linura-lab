#!/usr/bin/env python3
"""Validate target-plan structure and local docs; never certify runtime readiness."""
from __future__ import annotations

import re
import sys
import tomllib
from pathlib import Path
from typing import Any
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
LEDGER = "contracts/roadmap.toml"
FOUNDATION = "contracts/foundation.toml"
QUALIFICATION = "docs/QUALIFICATION.md"
MANDATORY = (
    "README.md", "ARCHITECTURE.md", "ROADMAP.md", "SECURITY.md", "AGENTS.md",
    "docs/BOUNDARIES.md", "docs/ENGINEERING.md", QUALIFICATION,
    "docs/OPERATIONS.md", "docs/CONTROL.md", "docs/FIXTURES.md", "docs/EVIDENCE.md",
    "docs/ARTIFACTS.md",
    "docs/adr/0001-foundation.md", "docs/reviews/L00-internal-review.md",
    LEDGER, FOUNDATION, "LICENSE",
    "tools/check_architecture.py", "tests/tooling/test_check_architecture.py",
    ".github/workflows/architecture.yml",
)
MILESTONES = ("v0.0", "v0.1", "v0.2", "v0.3", "v0.4", "v1.0")
STAGE_IDS = tuple(f"L{i:02d}" for i in range(21))
FAMILIES = {f"LAB-Q{i:02d}" for i in range(1, 16)}
INVARIANTS = tuple(f"LAB-I{i:02d}" for i in range(1, 19))
MAX_DOC_BYTES = 1024 * 1024
STATUS_AUTHORITY = "separate-reviewed-evidence-records"
# Minimal safety ancestry, not a second implementation schedule. Transitive
# requirements are permitted; changing these cutpoints needs reviewed scope change.
CRITICAL_ANCESTRY = {
    "L04": {"L02", "L03"},
    "L05": {"L04"},
    "L06": {"L04"},
    "L07": {"L05", "L06"},
    "L08": {"L04", "L06", "L07"},
    "L09": {"L05", "L06", "L08"},
    "L10": {"L04", "L06"},
    "L11": {"L05", "L06", "L10"},
    "L12": {"L10", "L11"},
    "L13": {"L06", "L11", "L12"},
    "L14": {"L06", "L07", "L13"},
    "L15": {"L07", "L09", "L13"},
    "L16": {"L04", "L15"},
    "L17": {"L06", "L16"},
    "L18": {"L15", "L17"},
    "L19": {"L16", "L17", "L18"},
}
# Preserve the existing minimum ownership and qualification coverage for
# acquisition and custody even when another stage covers the same family.
ARTIFACT_COVERAGE = {
    "LAB-I06": ({"L05", "L06"}, {"LAB-Q05", "LAB-Q06"}),
    "LAB-I13": ({"L06", "L17"}, {"LAB-Q04", "LAB-Q06", "LAB-Q13"}),
}
# Guard the agreed first-release target scope and each role's owning stage, not
# its actual status. A reviewed ADR + contract/validator revision can change it.
TARGETS = {
    "lab-automated-vm": ("lab", "L07"),
    "lab-interactive-vm": ("lab", "L09"),
    "lab-physical-workstation": ("lab", "L13"),
    "linura-a": ("consumer", "L07"),
    "linura-b": ("consumer", "L09"),
    "linura-c": ("consumer", "L14"),
    "lab-generic-hybrid": ("lab", "L15"),
    "lab-distributed": ("lab", "L16"),
    "lab-isolated-tenancy": ("lab", "L17"),
    "lab-provider-portability": ("lab", "L18"),
    "lab-resilience-performance": ("lab", "L19"),
    "lab-release-closure": ("lab", "L20"),
}
TARGET_ANCESTRY = {
    "lab-interactive-vm": {"lab-automated-vm"},
    "linura-a": {"lab-automated-vm"},
    "linura-b": {"lab-interactive-vm", "linura-a"},
    "linura-c": {"lab-physical-workstation", "linura-a"},
    "lab-generic-hybrid": {"lab-automated-vm", "lab-interactive-vm", "lab-physical-workstation"},
    "lab-distributed": {"lab-generic-hybrid"},
    "lab-isolated-tenancy": {"lab-distributed"},
    "lab-provider-portability": {"lab-generic-hybrid", "lab-isolated-tenancy"},
    "lab-resilience-performance": {"lab-generic-hybrid", "lab-distributed", "lab-isolated-tenancy", "lab-provider-portability"},
}
LEDGER_KEYS = {
    "schema_version", "ledger_kind", "status_authority", "requires_semantics",
    "release_target", "qualification_namespace", "complete_release_stage",
    "no_automatic_support_promotion", "stage",
}
STAGE_KEYS = {
    "id", "title", "milestone", "requires", "qualification_families",
    "scope", "deliverables", "exit_criteria", "real_prerequisites",
}
FOUNDATION_KEYS = {
    "schema_version", "kind", "status_authority",
    "no_automatic_support_promotion", "invariant", "readiness_target",
}
INVARIANT_KEYS = {"id", "title", "established_by", "qualification_families", "obligation"}
TARGET_KEYS = {
    "id", "title", "kind", "stage", "requires", "qualification_families",
    "mandatory_for_planned_release", "proof",
}


def nonempty_string(value: Any) -> bool:
    return isinstance(value, str) and bool(value.strip())


def strings(value: Any, minimum: int = 0) -> bool:
    return (
        isinstance(value, list) and len(value) >= minimum
        and all(nonempty_string(x) for x in value)
    )


def keys_error(value: dict[str, Any], expected: set[str], label: str) -> list[str]:
    missing = expected - value.keys()
    unknown = value.keys() - expected
    errors = []
    if missing:
        errors.append(f"{label}: missing fields {sorted(missing)}")
    if unknown:
        errors.append(f"{label}: unknown fields {sorted(unknown)}; plans cannot contain evidence-bearing status flags")
    return errors


def family_set(value: Any, label: str, errors: list[str]) -> set[str]:
    if not strings(value, 1):
        errors.append(f"{label}: missing or malformed qualification families")
        return set()
    out = set(value)
    if len(out) != len(value) or not out <= FAMILIES:
        errors.append(f"{label}: duplicate or undefined qualification family")
    return out


def ancestors_for(
    row: dict[str, Any], label: str, seen: dict[str, set[str]], errors: list[str],
) -> set[str]:
    deps = row.get("requires")
    if not strings(deps):
        errors.append(f"{label}: invalid dependencies")
        return set()
    if len(set(deps)) != len(deps):
        errors.append(f"{label}: duplicate dependency")
    out: set[str] = set()
    for dep in deps:
        if dep == row.get("id") or dep not in seen:
            errors.append(f"{label}: unknown, self or forward dependency {dep}")
            continue
        out.add(dep)
        out.update(seen[dep])
    return out


def qualification_errors(text: str) -> list[str]:
    published = re.findall(r"^\| (LAB-Q\d{2}) \|", text, re.M)
    if set(published) != FAMILIES or len(published) != len(FAMILIES):
        return ["qualification family definitions missing, duplicated or unknown"]
    return []


def ledger_errors(ledger: Any, qualification_text: str) -> list[str]:
    """Reject structural plan drift; this function cannot accept evidence."""
    if not isinstance(ledger, dict):
        return ["invalid stage ledger"]
    errors = keys_error(ledger, LEDGER_KEYS, "ledger") + qualification_errors(qualification_text)
    if type(ledger.get("schema_version")) is not int or ledger["schema_version"] != 1:
        errors.append("unsupported ledger schema")
    if ledger.get("ledger_kind") != "target-plan" or ledger.get("status_authority") != STATUS_AUTHORITY:
        errors.append("ledger must be target-only; evidence-bearing status records are separate")
    if ledger.get("requires_semantics") != "source-contract-and-applicable-safety-prerequisites":
        errors.append("stage dependency semantics changed")
    if ledger.get("qualification_namespace") != "LAB-Q":
        errors.append("qualification IDs must be namespaced")
    if ledger.get("no_automatic_support_promotion") is not True:
        errors.append("automatic support promotion must be prohibited")
    stages = ledger.get("stage")
    if not isinstance(stages, list) or not stages or not all(isinstance(s, dict) for s in stages):
        return errors + ["missing or malformed stage inventory"]
    ids = [stage.get("id") for stage in stages]
    if tuple(ids) != STAGE_IDS:
        return errors + ["stage IDs must be distinct, contiguous and preserve L00–L20 planned scope"]
    closure: dict[str, set[str]] = {}
    previous_milestone = -1
    pre_release: set[str] = set()
    gates_by_stage: dict[str, set[str]] = {}
    for stage in stages:
        sid = stage["id"]
        errors.extend(keys_error(stage, STAGE_KEYS, sid))
        for key in ("title", "scope", "real_prerequisites"):
            if not nonempty_string(stage.get(key)):
                errors.append(f"{sid}: missing {key}")
        for key in ("deliverables", "exit_criteria"):
            if not strings(stage.get(key), 2):
                errors.append(f"{sid}: expected at least two scoped {key}")
        milestone = stage.get("milestone")
        if milestone not in MILESTONES:
            errors.append(f"{sid}: unknown milestone")
        else:
            idx = MILESTONES.index(milestone)
            if idx < previous_milestone:
                errors.append(f"{sid}: milestone order regressed")
            previous_milestone = idx
        closure[sid] = ancestors_for(stage, sid, closure, errors)
        if sid != "L00" and "L00" not in closure[sid]:
            errors.append(f"{sid}: missing foundation predecessor")
        missing = CRITICAL_ANCESTRY.get(sid, set()) - closure[sid]
        if missing:
            errors.append(f"{sid}: missing critical safety ancestry {sorted(missing)}")
        gates_by_stage[sid] = family_set(stage.get("qualification_families"), sid, errors)
        if sid != "L20":
            pre_release.update(gates_by_stage[sid])
    if ledger.get("complete_release_stage") != "L20" or closure["L20"] != set(STAGE_IDS[:-1]):
        errors.append("release stage must depend transitively on every predecessor")
    if stages[-1].get("milestone") != ledger.get("release_target") or ledger.get("release_target") != "v1.0":
        errors.append("release stage milestone does not match planned v1.0 release target")
    if gates_by_stage["L20"] != FAMILIES:
        errors.append("release stage must include all defined qualification families")
    if pre_release != FAMILIES:
        errors.append("each family must be addressed before release closure")
    return errors


def foundation_errors(foundation: Any, ledger: Any) -> list[str]:
    """Cross-check invariant ownership and explicit, independent readiness graph."""
    if not isinstance(foundation, dict):
        return ["invalid foundation contract"]
    errors = keys_error(foundation, FOUNDATION_KEYS, "foundation")
    if type(foundation.get("schema_version")) is not int or foundation["schema_version"] != 1:
        errors.append("unsupported foundation schema")
    if foundation.get("kind") != "proposed-design-obligations" or foundation.get("status_authority") != STATUS_AUTHORITY:
        errors.append("foundation must be design-only; evidence-bearing status records are separate")
    if foundation.get("no_automatic_support_promotion") is not True:
        errors.append("automatic support promotion must be prohibited")
    # Only build cross-reference indices from a well-formed ledger.
    if not isinstance(ledger, dict) or not isinstance(ledger.get("stage"), list):
        return errors + ["foundation requires a valid stage ledger"]
    stages = ledger["stage"]
    if not all(isinstance(s, dict) for s in stages) or tuple(s.get("id") for s in stages) != STAGE_IDS:
        return errors + ["foundation requires the complete stage inventory"]
    stage_closure: dict[str, set[str]] = {}
    stage_families: dict[str, set[str]] = {}
    for s in stages:
        sid = s["id"]
        stage_closure[sid] = ancestors_for(s, sid, stage_closure, errors)
        stage_families[sid] = family_set(s.get("qualification_families"), sid, errors)

    invariants = foundation.get("invariant")
    if not isinstance(invariants, list) or not all(isinstance(x, dict) for x in invariants) or tuple(
        x.get("id") for x in invariants
    ) != INVARIANTS:
        errors.append("invariant IDs missing, reordered or duplicated")
    else:
        covered: set[str] = set()
        for row in invariants:
            iid = row["id"]
            errors.extend(keys_error(row, INVARIANT_KEYS, iid))
            if not nonempty_string(row.get("title")) or not nonempty_string(row.get("obligation")):
                errors.append(f"{iid}: missing obligation or title")
            owners = row.get("established_by")
            gates = family_set(row.get("qualification_families"), iid, errors)
            covered.update(gates)
            if not strings(owners, 1) or len(set(owners)) != len(owners) or not set(owners) <= set(STAGE_IDS):
                errors.append(f"{iid}: missing, duplicate or unknown invariant owner")
                continue
            if iid in ARTIFACT_COVERAGE:
                required_owners, required_gates = ARTIFACT_COVERAGE[iid]
                if not required_owners.issubset(owners) or not required_gates <= gates:
                    errors.append(f"{iid}: missing artifact owner or qualification family")
            if not gates <= set().union(*(stage_families[s] for s in owners)):
                errors.append(f"{iid}: owner stages do not cover mapped qualification families")
        if covered != FAMILIES:
            errors.append("invariant qualification-family coverage incomplete")

    targets = foundation.get("readiness_target")
    if not isinstance(targets, list) or not all(isinstance(x, dict) for x in targets) or tuple(
        x.get("id") for x in targets
    ) != tuple(TARGETS):
        return errors + ["mandatory planned release readiness target inventory changed"]
    seen: dict[str, set[str]] = {}
    for row in targets:
        tid = row["id"]
        errors.extend(keys_error(row, TARGET_KEYS, tid))
        if (row.get("kind"), row.get("stage")) != TARGETS[tid]:
            errors.append(f"{tid}: owner kind or stage changed")
        if row.get("mandatory_for_planned_release") is not True:
            errors.append(f"{tid}: mandatory readiness target cannot be waived")
        if not nonempty_string(row.get("proof")) or not nonempty_string(row.get("title")):
            errors.append(f"{tid}: absent independently verifiable proof obligation")
        owner = TARGETS[tid][1]
        gates = family_set(row.get("qualification_families"), tid, errors)
        if not gates <= stage_families[owner]:
            errors.append(f"{tid}: owning stage does not cover readiness qualification families")
        ancestry = ancestors_for(row, tid, seen, errors)
        seen[tid] = ancestry
        missing = TARGET_ANCESTRY.get(tid, set()) - ancestry
        if missing:
            errors.append(f"{tid}: missing readiness safety ancestry {sorted(missing)}")
        if any(TARGETS[x][1] != owner and TARGETS[x][1] not in stage_closure[owner] for x in ancestry):
            errors.append(f"{tid}: readiness requires stage outside owner stage ancestry")
        if tid != "lab-release-closure" and TARGETS[tid][0] == "lab" and any(
            TARGETS[x][0] == "consumer" for x in ancestry
        ):
            errors.append(f"{tid}: standalone Lab target cannot depend on consumer readiness")
        if tid == "linura-c" and "linura-b" in ancestry:
            errors.append("linura-c: do not introduce B as a C prerequisite")
        if tid == "lab-release-closure" and (ancestry != set(TARGETS) - {tid} or gates != FAMILIES):
            errors.append("release closure must depend on all mandatory targets and families")
    return errors


def safe_regular_file(root: Path, path: Path) -> bool:
    """A local architecture path is a regular contained file with no symlink component."""
    try:
        rel = path.absolute().relative_to(root.absolute())
        if root.is_symlink() or ".." in rel.parts or not rel.parts:
            return False
        current = root
        for part in rel.parts:
            current /= part
            if current.is_symlink():
                return False
        return current.is_file() and current.resolve().is_relative_to(root.resolve())
    except (OSError, ValueError):
        return False


def bounded_read(root: Path, path: Path) -> str:
    if not safe_regular_file(root, path):
        raise ValueError(f"unsafe or missing regular file: {path}")
    # Design checking is performed on a clean, isolated checkout, not an
    # adversarial concurrent filesystem; actual Lab evidence intake needs
    # independently opened safe file descriptors, no-follow and revalidation.
    with path.open("rb") as stream:
        data = stream.read(MAX_DOC_BYTES + 1)
    if len(data) > MAX_DOC_BYTES:
        raise ValueError(f"oversized design document: {path}")
    return data.decode("utf-8")


def document_errors(root: Path) -> list[str]:
    errors: list[str] = []
    for path in MANDATORY:
        if not safe_regular_file(root, root / path):
            errors.append(f"missing or unsafe required file: {path}")
    docs = sorted(root.glob("*.md")) + sorted((root / "docs").rglob("*.md"))
    for doc in docs:
        label = doc.relative_to(root)
        try:
            content = bounded_read(root, doc)
        except (OSError, ValueError) as exc:
            errors.append(f"{label}: {exc}")
            continue
        fence: str | None = None
        for line in content.splitlines():
            marker = re.match(r"^\s{0,3}(`{3,}|~{3,})(.*)$", line)
            if marker:
                token, tail = marker.groups()
                if fence is None:
                    fence = token
                    continue
                if token[0] == fence[0] and len(token) >= len(fence) and not tail.strip():
                    fence = None
                    continue
            if fence is not None:
                continue
            for target in re.findall(r"\]\(([^)\s]+)\)", line):
                try:
                    parts = urlsplit(target)
                    if parts.scheme:
                        if parts.scheme not in {"https", "http", "mailto"}:
                            errors.append(f"{label}: unsupported link scheme {target}")
                        continue
                    if parts.netloc:
                        errors.append(f"{label}: ambiguous network path {target}")
                        continue
                    if not parts.path:
                        continue  # local heading anchors do not name fixtures or files
                    decoded = unquote(parts.path)
                    if "\x00" in decoded or Path(decoded).is_absolute() or "\\" in decoded:
                        errors.append(f"{label}: unsafe local link {target}")
                        continue
                    # Normalize relative '..' while explicitly checking each existing
                    # path segment before resolution; never resolve away a symlink.
                    current = doc.parent.absolute()
                    for part in Path(decoded).parts:
                        current = current.parent if part == ".." else current / part
                        if not current.is_relative_to(root.absolute()) or current.is_symlink():
                            raise ValueError("escaped or symlinked path component")
                    if not safe_regular_file(root, current):
                        errors.append(f"{label}: missing or escaped link {target}")
                except (OSError, ValueError):
                    errors.append(f"{label}: unsafe link {target}")
        if fence is not None:
            errors.append(f"{label}: unclosed fenced block")
    return errors


def main() -> int:
    try:
        ledger = tomllib.loads(bounded_read(ROOT, ROOT / LEDGER))
        foundation = tomllib.loads(bounded_read(ROOT, ROOT / FOUNDATION))
        qualification = bounded_read(ROOT, ROOT / QUALIFICATION)
        errors = document_errors(ROOT) + ledger_errors(ledger, qualification)
        errors += foundation_errors(foundation, ledger)
    except (OSError, ValueError, TypeError) as exc:
        errors = [f"cannot validate design: {exc}"]
    if errors:
        for error in errors:
            print(error, file=sys.stderr)
        return 1
    print(
        f"Design checks passed: {len(STAGE_IDS)} stages, {len(FAMILIES)} qualification families, "
        f"{len(INVARIANTS)} invariants, {len(TARGETS)} readiness targets; "
        "no runtime or hardware qualification claimed."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
