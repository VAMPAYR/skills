from __future__ import annotations

import argparse
import json
import math
import re
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Iterable, Mapping, Sequence


class RouteError(RuntimeError):
    """Raised when a requested route cannot be emitted safely."""


@dataclass(frozen=True)
class SourceRequest:
    path: str
    heading: str | None = None
    full: bool = False

    @property
    def key(self) -> tuple[str, str | None, bool]:
        return (self.path, self.heading, self.full)


@dataclass(frozen=True)
class SourceBlock:
    marker: str
    text: str


@dataclass(frozen=True)
class RouteBundle:
    engagement: str
    phase: str
    triggers: tuple[str, ...]
    estimated_tokens: int
    budget_tokens: int
    text: str


HEADING_RE = re.compile(r"^(#{1,6})\s+.+?\s*$")


def skill_root_from_script() -> Path:
    return Path(__file__).resolve().parent.parent


def load_json(path: Path) -> Mapping[str, Any]:
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError as exc:
        raise RouteError(f"required file not found: {path}") from exc
    except json.JSONDecodeError as exc:
        raise RouteError(f"invalid JSON in {path}: {exc}") from exc
    if not isinstance(value, dict):
        raise RouteError(f"expected a JSON object in {path}")
    return value


def resolve_source_path(skill_root: Path, relative_path: str) -> Path:
    root = skill_root.resolve()
    candidate = (root / relative_path).resolve()
    try:
        candidate.relative_to(root)
    except ValueError as exc:
        raise RouteError(f"routed source escapes the skill root: {relative_path}") from exc
    if not candidate.is_file():
        raise RouteError(f"routed source is not a file: {relative_path}")
    return candidate


def heading_level(line: str) -> int | None:
    match = HEADING_RE.match(line.rstrip("\r\n"))
    if match is None:
        return None
    return len(match.group(1))


def extract_section(text: str, heading: str, source: str = "<text>") -> str:
    lines = text.splitlines(keepends=True)
    matches = [index for index, line in enumerate(lines) if line.strip() == heading]
    if not matches:
        raise RouteError(f"heading not found in {source}: {heading}")
    if len(matches) > 1:
        raise RouteError(f"heading is ambiguous in {source}: {heading}")

    start = matches[0]
    level = heading_level(lines[start])
    if level is None:
        raise RouteError(f"route target is not a Markdown heading in {source}: {heading}")

    end = len(lines)
    for index in range(start + 1, len(lines)):
        next_level = heading_level(lines[index])
        if next_level is not None and next_level <= level:
            end = index
            break
    return "".join(lines[start:end])


def requests_from_entries(entries: Any, owner: str) -> list[SourceRequest]:
    if not isinstance(entries, list):
        raise RouteError(f"{owner} must be a list")
    requests: list[SourceRequest] = []
    for index, entry in enumerate(entries):
        label = f"{owner}[{index}]"
        if not isinstance(entry, dict):
            raise RouteError(f"{label} must be an object")
        path = entry.get("path")
        if not isinstance(path, str) or not path.strip():
            raise RouteError(f"{label}.path must be a non-empty string")
        full = entry.get("full", False)
        sections = entry.get("sections", [])
        if not isinstance(full, bool):
            raise RouteError(f"{label}.full must be true or false")
        if not isinstance(sections, list) or not all(
            isinstance(section, str) and section.strip() for section in sections
        ):
            raise RouteError(f"{label}.sections must contain non-empty strings")
        if full and sections:
            raise RouteError(f"{label} cannot request both full and sections")
        if not full and not sections:
            raise RouteError(f"{label} must request full or at least one section")
        if full:
            requests.append(SourceRequest(path=path, full=True))
        else:
            requests.extend(SourceRequest(path=path, heading=section) for section in sections)
    return requests


def normalize_requests(requests: Iterable[SourceRequest]) -> list[SourceRequest]:
    result: list[SourceRequest] = []
    seen: set[tuple[str, str | None, bool]] = set()
    full_paths: set[str] = set()

    for request in requests:
        if request.full:
            if request.path in full_paths:
                continue
            result = [existing for existing in result if existing.path != request.path]
            seen = {existing.key for existing in result}
            result.append(request)
            seen.add(request.key)
            full_paths.add(request.path)
            continue
        if request.path in full_paths or request.key in seen:
            continue
        result.append(request)
        seen.add(request.key)
    return result


def render_request(skill_root: Path, request: SourceRequest) -> SourceBlock:
    source_path = resolve_source_path(skill_root, request.path)
    text = source_path.read_text(encoding="utf-8")
    if request.full:
        marker = request.path
        selected = text
    else:
        if request.heading is None:
            raise RouteError(f"section request has no heading: {request.path}")
        marker = f"{request.path}#{request.heading}"
        selected = extract_section(text, request.heading, request.path)
    if selected and not selected.endswith("\n"):
        selected += "\n"
    return SourceBlock(marker=marker, text=selected)


def render_contract(contract: Mapping[str, Any], engagement: str) -> SourceBlock:
    text = json.dumps(contract, ensure_ascii=False, indent=2, sort_keys=False) + "\n"
    return SourceBlock(
        marker=f"core/engagement-contracts.json#engagements.{engagement}",
        text=text,
    )


def render_blocks(
    engagement: str,
    phase: str,
    triggers: Sequence[str],
    blocks: Sequence[SourceBlock],
) -> str:
    trigger_label = ",".join(triggers) if triggers else "none"
    pieces = [
        f"<!-- ux-fit-route: engagement={engagement} phase={phase} triggers={trigger_label} -->\n"
    ]
    for block in blocks:
        pieces.append(f"\n<!-- ux-fit-source: {block.marker} -->\n")
        pieces.append(block.text)
        pieces.append(f"<!-- /ux-fit-source: {block.marker} -->\n")
    return "".join(pieces)


def estimate_tokens(text: str) -> int:
    return math.ceil(len(text) / 4)


def build_route(
    skill_root: Path,
    engagement: str,
    phase: str,
    triggers: Sequence[str] = (),
    budget_tokens: int | None = None,
    allow_over_budget: bool = False,
) -> RouteBundle:
    route_manifest = load_json(skill_root / "core" / "context-routes.json")
    contracts = load_json(skill_root / "core" / "engagement-contracts.json")

    phases = route_manifest.get("phases")
    engagement_routes = route_manifest.get("engagements")
    trigger_routes = route_manifest.get("triggers")
    contract_map = contracts.get("engagements")
    if not all(isinstance(value, dict) for value in (phases, engagement_routes, trigger_routes, contract_map)):
        raise RouteError("route and contract manifests must define object maps")
    assert isinstance(phases, dict)
    assert isinstance(engagement_routes, dict)
    assert isinstance(trigger_routes, dict)
    assert isinstance(contract_map, dict)

    if engagement not in contract_map or engagement not in engagement_routes:
        raise RouteError(f"unknown engagement: {engagement}")
    if phase not in phases:
        raise RouteError(f"unknown phase: {phase}")

    deduped_triggers: list[str] = []
    for trigger in triggers:
        if trigger not in trigger_routes:
            raise RouteError(f"unknown trigger: {trigger}")
        if trigger not in deduped_triggers:
            deduped_triggers.append(trigger)

    requests: list[SourceRequest] = []
    requests.extend(requests_from_entries(route_manifest.get("common", []), "common"))
    requests.extend(requests_from_entries(phases[phase], f"phases.{phase}"))
    requests.extend(
        requests_from_entries(engagement_routes[engagement], f"engagements.{engagement}")
    )
    for trigger in deduped_triggers:
        requests.extend(
            requests_from_entries(trigger_routes[trigger], f"triggers.{trigger}")
        )

    tail_requests = requests_from_entries(route_manifest.get("tail", []), "tail")
    tail_paths = {request.path for request in tail_requests}
    requests = [request for request in requests if request.path not in tail_paths]
    requests = normalize_requests(requests)
    tail_requests = normalize_requests(tail_requests)

    selected_contract = contract_map[engagement]
    if not isinstance(selected_contract, dict):
        raise RouteError(f"engagement contract must be an object: {engagement}")

    blocks: list[SourceBlock] = []
    for request in requests:
        blocks.append(render_request(skill_root, request))
    blocks.insert(1 if blocks else 0, render_contract(selected_contract, engagement))
    blocks.extend(render_request(skill_root, request) for request in tail_requests)

    rendered = render_blocks(engagement, phase, deduped_triggers, blocks)
    estimate = estimate_tokens(rendered)
    configured_budget = route_manifest.get("default_budget_tokens", 32000)
    if not isinstance(configured_budget, int) or configured_budget <= 0:
        raise RouteError("default_budget_tokens must be a positive integer")
    effective_budget = configured_budget if budget_tokens is None else budget_tokens
    if effective_budget <= 0:
        raise RouteError("budget_tokens must be positive")
    if estimate > effective_budget and not allow_over_budget:
        raise RouteError(
            f"route requires about {estimate} tokens, above the {effective_budget} token budget; "
            "narrow the phase or triggers, or pass --allow-over-budget explicitly"
        )

    return RouteBundle(
        engagement=engagement,
        phase=phase,
        triggers=tuple(deduped_triggers),
        estimated_tokens=estimate,
        budget_tokens=effective_budget,
        text=rendered,
    )


def list_routes(skill_root: Path) -> Mapping[str, Any]:
    route_manifest = load_json(skill_root / "core" / "context-routes.json")
    contracts = load_json(skill_root / "core" / "engagement-contracts.json")
    phases = route_manifest.get("phases", {})
    triggers = route_manifest.get("triggers", {})
    engagements = contracts.get("engagements", {})
    return {
        "engagements": sorted(engagements) if isinstance(engagements, dict) else [],
        "phases": sorted(phases) if isinstance(phases, dict) else [],
        "triggers": sorted(triggers) if isinstance(triggers, dict) else [],
        "default_budget_tokens": route_manifest.get("default_budget_tokens"),
    }


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Emit exact ux-fit instructions for one engagement phase."
    )
    parser.add_argument("--engagement")
    parser.add_argument("--phase")
    parser.add_argument("--trigger", action="append", default=[])
    parser.add_argument("--budget-tokens", type=int)
    parser.add_argument("--allow-over-budget", action="store_true")
    parser.add_argument("--list", action="store_true", dest="list_only")
    parser.add_argument("--root", type=Path, default=skill_root_from_script())
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        root = args.root.resolve()
        if args.list_only:
            print(json.dumps(list_routes(root), indent=2))
            return 0
        if not args.engagement or not args.phase:
            raise RouteError("--engagement and --phase are required unless --list is used")
        bundle = build_route(
            skill_root=root,
            engagement=args.engagement,
            phase=args.phase,
            triggers=args.trigger,
            budget_tokens=args.budget_tokens,
            allow_over_budget=args.allow_over_budget,
        )
    except RouteError as exc:
        print(f"context-router: ERROR: {exc}", file=sys.stderr)
        return 2

    print(
        f"<!-- ux-fit-route-estimate: {bundle.estimated_tokens} tokens; "
        f"budget: {bundle.budget_tokens} -->"
    )
    print(bundle.text, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
