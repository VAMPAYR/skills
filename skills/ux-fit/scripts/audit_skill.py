from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path
from typing import Any, Iterable, Mapping

from context_router import (
    RouteError,
    build_route,
    load_json,
    render_request,
    requests_from_entries,
)


PROHIBITED_SOURCE_SUFFIXES = {".pdf", ".epub", ".mobi", ".azw", ".azw3", ".txt"}
TEXT_SUFFIXES = {".md", ".json", ".yaml", ".yml", ".py"}
PERSONAL_PATH_RE = re.compile(
    r"(?:[A-Za-z]:[\\/](?:Users|Documents and Settings)[\\/][A-Za-z0-9._-]+"
    r"|/Users/[A-Za-z0-9._-]+|file://(?:/[A-Za-z]:|/))",
    re.IGNORECASE,
)
MARKDOWN_LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")


class Audit:
    def __init__(self) -> None:
        self.errors: list[str] = []
        self.notes: list[str] = []

    def check(self, condition: bool, message: str) -> None:
        if not condition:
            self.errors.append(message)

    def note(self, message: str) -> None:
        self.notes.append(message)


def skill_root_from_script() -> Path:
    return Path(__file__).resolve().parent.parent


def iter_entries(route_manifest: Mapping[str, Any]) -> Iterable[tuple[str, Any]]:
    yield "common", route_manifest.get("common", [])
    for group in ("phases", "engagements", "triggers"):
        values = route_manifest.get(group, {})
        if isinstance(values, dict):
            for key, entries in values.items():
                yield f"{group}.{key}", entries
    yield "tail", route_manifest.get("tail", [])


def audit_routes(root: Path, audit: Audit) -> None:
    try:
        routes = load_json(root / "core" / "context-routes.json")
        contracts = load_json(root / "core" / "engagement-contracts.json")
    except RouteError as exc:
        audit.errors.append(str(exc))
        return

    audit.check(routes.get("format") == 1, "context-routes.json format must be 1")
    audit.check(contracts.get("format") == 1, "engagement-contracts.json format must be 1")
    phases = routes.get("phases")
    engagements = routes.get("engagements")
    triggers = routes.get("triggers")
    contract_map = contracts.get("engagements")
    if not all(isinstance(value, dict) for value in (phases, engagements, triggers, contract_map)):
        audit.errors.append("route and contract maps must be objects")
        return
    assert isinstance(phases, dict)
    assert isinstance(engagements, dict)
    assert isinstance(triggers, dict)
    assert isinstance(contract_map, dict)
    audit.check(set(engagements) == set(contract_map), "route and contract engagement names differ")

    for owner, entries in iter_entries(routes):
        try:
            requests = requests_from_entries(entries, owner)
            for request in requests:
                render_request(root, request)
        except RouteError as exc:
            audit.errors.append(str(exc))

    maximum_base = 0
    maximum_label = ""
    for engagement in sorted(contract_map):
        contract = contract_map[engagement]
        if not isinstance(contract, dict):
            audit.errors.append(f"engagement contract is not an object: {engagement}")
            continue
        phase_sequence = contract.get("phases", [])
        optional = contract.get("optional_phases", [])
        if not isinstance(phase_sequence, list) or not isinstance(optional, list):
            audit.errors.append(f"phase lists are invalid for {engagement}")
            continue
        for phase in [*phase_sequence, *optional]:
            audit.check(phase in phases, f"{engagement} references unknown phase {phase}")
        for phase in sorted(phases):
            try:
                bundle = build_route(root, engagement, phase)
            except RouteError as exc:
                audit.errors.append(f"base route {engagement}/{phase}: {exc}")
                continue
            if bundle.estimated_tokens > maximum_base:
                maximum_base = bundle.estimated_tokens
                maximum_label = f"{engagement}/{phase}"

    if contract_map and phases:
        first_engagement = sorted(contract_map)[0]
        for trigger in sorted(triggers):
            try:
                build_route(root, first_engagement, "discover", (trigger,))
            except RouteError as exc:
                audit.errors.append(f"single-trigger route {trigger}: {exc}")

    relevant = {
        "motion": "system",
        "domain": "domain",
        "ai-product": "ai-product",
        "critique": "critique",
        "rendered-verification": "critique",
    }
    first_engagement = sorted(contract_map)[0] if contract_map else "new-product"
    for trigger, phase in relevant.items():
        if trigger not in triggers or phase not in phases:
            continue
        try:
            build_route(root, first_engagement, phase, (trigger,))
        except RouteError as exc:
            audit.errors.append(f"relevant route {phase}+{trigger}: {exc}")

    audit.note(f"largest base route: {maximum_label} at about {maximum_base} tokens")


def audit_contracts(root: Path, audit: Audit) -> None:
    try:
        contracts = json.loads(
            (root / "core" / "engagement-contracts.json").read_text(encoding="utf-8")
        )
    except (OSError, json.JSONDecodeError) as exc:
        audit.errors.append(f"cannot read engagement contracts: {exc}")
        return
    brief_ids = contracts.get("brief_ids", [])
    audit.check(brief_ids == [f"B{index}" for index in range(1, 12)], "brief_ids must be B1 through B11")
    engagements = contracts.get("engagements", {})
    if not isinstance(engagements, dict):
        audit.errors.append("engagements must be an object")
        return
    for name, contract in engagements.items():
        if not isinstance(contract, dict):
            audit.errors.append(f"contract is not an object: {name}")
            continue
        required = contract.get("required_headings", [])
        if not isinstance(required, list):
            audit.errors.append(f"required_headings is not a list: {name}")
            continue
        identifiers: set[str] = set()
        for entry in required:
            if not isinstance(entry, dict):
                audit.errors.append(f"required heading is not an object: {name}")
                continue
            identifier = entry.get("id")
            pattern = entry.get("pattern")
            if not isinstance(identifier, str) or not isinstance(pattern, str):
                audit.errors.append(f"required heading lacks id or pattern: {name}")
                continue
            audit.check(identifier not in identifiers, f"duplicate required heading id {identifier}: {name}")
            identifiers.add(identifier)
            try:
                re.compile(pattern)
            except re.error as exc:
                audit.errors.append(f"invalid heading regex for {name}/{identifier}: {exc}")


def audit_motion_policy(root: Path, audit: Audit) -> None:
    path = root / "core" / "motion-policy.md"
    try:
        text = path.read_text(encoding="utf-8")
    except OSError as exc:
        audit.errors.append(f"cannot read motion policy: {exc}")
        return
    for index in range(1, 8):
        identifier = f"MOTION-{index}"
        count = len(re.findall(rf"^###\s+{re.escape(identifier)}\b", text, re.MULTILINE))
        audit.check(count == 1, f"{identifier} must have one canonical heading; found {count}")
    required_fields = (
        "Surface",
        "Purpose",
        "Trigger",
        "Trace",
        "Content before motion",
        "Reduced variant",
        "No-motion fallback",
        "Effect budget",
        "Verification",
    )
    for field in required_fields:
        audit.check(f"- {field}:" in text, f"motion decision template is missing {field}")


def audit_links(root: Path, audit: Audit) -> None:
    for path in root.rglob("*.md"):
        text = path.read_text(encoding="utf-8")
        for match in MARKDOWN_LINK_RE.finditer(text):
            target = match.group(1).strip().strip("<>")
            target = target.split("#", 1)[0]
            if not target or re.match(r"^(?:https?:|mailto:|#)", target, re.IGNORECASE):
                continue
            candidate = (path.parent / target).resolve()
            if not candidate.exists():
                audit.errors.append(f"unresolved Markdown link in {path.relative_to(root)}: {target}")


def find_repo_root(root: Path) -> Path | None:
    for candidate in (root, *root.parents):
        if (candidate / ".git").exists() or (candidate / ".gitignore").is_file():
            return candidate
    return None


def tracked_repo_files(repo_root: Path) -> list[Path]:
    result = subprocess.run(
        ["git", "ls-files"],
        cwd=repo_root,
        check=False,
        capture_output=True,
        text=True,
    )
    if result.returncode != 0:
        return []
    return [repo_root / line for line in result.stdout.splitlines() if line.strip()]


def load_private_denylist(repo_root: Path, audit: Audit) -> list[str]:
    path = repo_root / ".private" / "publish-denylist.txt"
    if not path.is_file():
        audit.note("private publication denylist not present; local term scan skipped")
        return []
    try:
        lines = path.read_text(encoding="utf-8").splitlines()
    except OSError as exc:
        audit.errors.append(f"cannot read private publication denylist: {exc}")
        return []
    return [line.strip() for line in lines if line.strip() and not line.lstrip().startswith("#")]


def audit_privacy(root: Path, audit: Audit) -> None:
    distributable = [
        path
        for path in root.rglob("*")
        if path.is_file() and "__pycache__" not in path.parts and path.suffix.lower() != ".pyc"
    ]
    for path in distributable:
        if path.suffix.lower() in PROHIBITED_SOURCE_SUFFIXES:
            audit.errors.append(f"source binary or extract is inside the skill: {path.relative_to(root)}")
        if path.suffix.lower() not in TEXT_SUFFIXES:
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            audit.errors.append(f"distributable text file is not UTF-8: {path.relative_to(root)}")
            continue
        if PERSONAL_PATH_RE.search(text):
            audit.errors.append(f"personal local path found in {path.relative_to(root)}")

    repo_root = find_repo_root(root)
    if repo_root is None:
        audit.note("repository root not found; ignore and tracked-file checks skipped")
        return
    ignore_path = repo_root / ".gitignore"
    ignore_text = ignore_path.read_text(encoding="utf-8") if ignore_path.is_file() else ""
    ignore_lines = {line.strip() for line in ignore_text.splitlines()}
    required_ignores = {
        "*.pdf",
        "*.epub",
        "*.mobi",
        "*.azw",
        "*.azw3",
        "*.txt",
        "sources/",
        ".private/",
    }
    for pattern in sorted(required_ignores):
        audit.check(pattern in ignore_lines, f".gitignore must ignore {pattern}")

    tracked = tracked_repo_files(repo_root)
    tracked_relative = {path.relative_to(repo_root).as_posix() for path in tracked}
    audit.check(
        ".private/publish-denylist.txt" not in tracked_relative,
        "private publication denylist must not be tracked",
    )
    private_terms = [term.casefold() for term in load_private_denylist(repo_root, audit)]
    for path in tracked:
        audit.check(
            path.suffix.lower() not in PROHIBITED_SOURCE_SUFFIXES,
            f"prohibited source format is tracked: {path.relative_to(repo_root)}",
        )
        if not path.is_file():
            continue
        try:
            data = path.read_bytes()
        except OSError as exc:
            audit.errors.append(f"cannot inspect tracked file {path.relative_to(repo_root)}: {exc}")
            continue
        if b"\x00" in data:
            continue
        try:
            text = data.decode("utf-8")
        except UnicodeDecodeError:
            continue
        relative = path.relative_to(repo_root)
        if PERSONAL_PATH_RE.search(text):
            audit.errors.append(f"personal local path found in tracked file {relative}")
        folded = text.casefold()
        if any(term in folded for term in private_terms):
            audit.errors.append(f"private publication term found in tracked file {relative}")


def audit_required_files(root: Path, audit: Audit) -> None:
    required = (
        "SKILL.md",
        "core/workflow.md",
        "core/context-routes.json",
        "core/engagement-contracts.json",
        "core/motion-policy.md",
        "core/rendered-verification.md",
        "core/execution-checklist.md",
        "scripts/context_router.py",
        "scripts/artifact_validator.py",
        "scripts/motion_audit.py",
        "scripts/audit_skill.py",
    )
    for relative in required:
        audit.check((root / relative).is_file(), f"required file is missing: {relative}")


def main() -> int:
    root = skill_root_from_script()
    audit = Audit()
    audit_required_files(root, audit)
    audit_routes(root, audit)
    audit_contracts(root, audit)
    audit_motion_policy(root, audit)
    audit_links(root, audit)
    audit_privacy(root, audit)

    verdict = "PASS" if not audit.errors else "FAIL"
    print(f"ux-fit package audit: {verdict}")
    for note in audit.notes:
        print(f"[NOTE] {note}")
    for error in audit.errors:
        print(f"[ERROR] {error}")
    print(f"summary: {len(audit.errors)} error(s)")
    return 1 if audit.errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
