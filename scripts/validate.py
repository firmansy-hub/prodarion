#!/usr/bin/env python3
"""Validate repository format and structural traceability. No third-party dependencies."""
import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIELDS = ("objectives", "business_requirements", "requirements", "acceptance_criteria", "sessions")
PREFIXES = ("OBJ", "BR", "(?:FR|NFR)", "AC", "SESSION")
LEVEL = {"discovery": 0, "brd": 1, "prd": 3, "plan": 4}
SKILLS = ("prodarion-core", "prodarion-discover", "prodarion-brd",
          "prodarion-prd", "prodarion-verify", "prodarion-build")

def check_repository(root=ROOT):
    errors = []
    for name in SKILLS:
        path = root / "skills" / name / "SKILL.md"
        if not path.is_file():
            errors.append(f"Missing skill: {name}")
            continue
        content = path.read_text(encoding="utf-8")
        if not re.match(r"^---\nname: " + re.escape(name) + r"\ndescription: .+\n---\n", content):
            errors.append(f"Invalid frontmatter: {name}")
        for section in ("Inputs", "Execution steps", "Output", "Quality gate", "Handover"):
            if f"## {section}\n" not in content:
                errors.append(f"{name}: missing {section}")
        for link in re.findall(r"\]\(([^)]+)\)", content):
            if not (path.parent / link.split("#")[0]).exists():
                errors.append(f"{name}: broken reference {link}")
    return errors

def validate_registry(data):
    errors = []
    if not isinstance(data, dict):
        return ["Registry must be an object"]
    if not isinstance(data.get("project_id"), str) or not data["project_id"].strip():
        errors.append("Missing project_id")
    stage = data.get("stage")
    if not isinstance(stage, str) or stage not in LEVEL:
        return errors + ["Invalid stage"]
    groups, seen = [], set()
    for field, prefix in zip(FIELDS, PREFIXES):
        items = data.get(field)
        if not isinstance(items, list):
            errors.append(f"{field}: must be an array")
            items = []
        active = {}
        for item in items:
            if not isinstance(item, dict):
                errors.append(f"{field}: invalid item")
                continue
            ident = item.get("id")
            if not isinstance(ident, str) or not re.fullmatch(prefix + r"-\d{3,}", ident):
                errors.append(f"{field}: invalid id {ident!r}")
                continue
            if ident in seen:
                errors.append(f"Duplicate ID: {ident}")
            seen.add(ident)
            if not isinstance(item.get("title"), str) or not item["title"].strip():
                errors.append(f"{ident}: missing title")
            status = item.get("status")
            if status == "active":
                active[ident] = item
            elif status == "excluded":
                if not isinstance(item.get("reason"), str) or not item["reason"].strip():
                    errors.append(f"{ident}: excluded without reason")
                if not isinstance(item.get("decision_id"), str) or not re.fullmatch(r"DEC-\d{3,}", item["decision_id"]):
                    errors.append(f"{ident}: excluded without decision_id")
            else:
                errors.append(f"{ident}: invalid status")
        groups.append(active)
    for i, group in enumerate(groups):
        if i <= LEVEL[stage] and not group:
            errors.append(f"{FIELDS[i]}: no active items at completed stage {stage}")
        if i == 0:
            continue
        covered = set()
        for ident, item in group.items():
            ups = item.get("upstream_ids")
            if not isinstance(ups, list) or not ups or not all(isinstance(x, str) for x in ups):
                errors.append(f"{ident}: upstream_ids must be nonempty string array")
                continue
            if len(ups) != len(set(ups)):
                errors.append(f"{ident}: duplicate upstream IDs")
            for upstream in ups:
                if upstream not in groups[i-1]:
                    errors.append(f"{ident}: missing/inactive upstream {upstream}")
                else:
                    covered.add(upstream)
        if i <= LEVEL[stage]:
            for orphan in sorted(groups[i-1].keys() - covered):
                errors.append(f"Orphan {orphan}: no active {FIELDS[i]} coverage")
    graph = {}
    for ident, item in groups[-1].items():
        deps = item.get("depends_on")
        if not isinstance(deps, list) or not all(isinstance(x, str) for x in deps):
            errors.append(f"{ident}: depends_on must be a string array")
            deps = []
        if len(deps) != len(set(deps)):
            errors.append(f"{ident}: duplicate dependencies")
        graph[ident] = set(deps) & groups[-1].keys()
        for dep in deps:
            if dep not in groups[-1]:
                errors.append(f"{ident}: missing/inactive dependency {dep}")
    # Kahn's algorithm avoids recursive depth failures.
    pending = dict(graph)
    while pending:
        ready = {node for node, deps in pending.items() if not deps}
        if not ready:
            errors.append("Session dependency cycle: " + ", ".join(sorted(pending)))
            break
        pending = {node: deps - ready for node, deps in pending.items() if node not in ready}
    return errors

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--registry", type=Path, help="Path to project's trace-registry.json")
    args = parser.parse_args()
    errors = check_repository()
    if args.registry:
        try:
            errors.extend(validate_registry(json.loads(args.registry.read_text(encoding="utf-8"))))
        except (OSError, ValueError) as exc:
            errors.append(f"Cannot read registry: {exc}")
    if errors:
        print("FAIL (structural validation)")
        for error in errors:
            print("-", error)
        return 1
    print("PASS (structural validation only; not semantic review or approval)")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
