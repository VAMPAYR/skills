from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any, Mapping, Sequence


@dataclass(frozen=True)
class Finding:
    severity: str
    code: str
    message: str
    location: str = "artifact"


@dataclass(frozen=True)
class HeadingSection:
    level: int
    title: str
    line: str
    text: str


HEADING_RE = re.compile(r"^(#{1,6})\s+(.+?)\s*$", re.MULTILINE)
BID_RE = re.compile(r"\bB(?:1[01]|[1-9])\b")
PLACEHOLDER_RE = re.compile(
    r"\b(?:TODO|TBD|FIXME|LOREM)\b",
    re.IGNORECASE,
)
PRIVATE_PATH_RE = re.compile(
    r"(?:[A-Za-z]:[\\/]Users[\\/][^\\/\s]+|/Users/[^/\s]+|file://)",
    re.IGNORECASE,
)


class ContractError(RuntimeError):
    pass


def display_path(path: Path) -> str:
    resolved = path.resolve()
    try:
        return resolved.relative_to(Path.cwd().resolve()).as_posix()
    except ValueError:
        return resolved.name


def skill_root_from_script() -> Path:
    return Path(__file__).resolve().parent.parent


def load_contracts(skill_root: Path) -> Mapping[str, Any]:
    path = skill_root / "core" / "engagement-contracts.json"
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError as exc:
        raise ContractError(f"contract file not found: {path}") from exc
    except json.JSONDecodeError as exc:
        raise ContractError(f"invalid contract JSON: {exc}") from exc
    if not isinstance(value, dict):
        raise ContractError("engagement contracts must be a JSON object")
    return value


def parse_sections(text: str) -> list[HeadingSection]:
    matches = list(HEADING_RE.finditer(text))
    sections: list[HeadingSection] = []
    for index, match in enumerate(matches):
        level = len(match.group(1))
        end = len(text)
        for later in matches[index + 1 :]:
            if len(later.group(1)) <= level:
                end = later.start()
                break
        sections.append(
            HeadingSection(
                level=level,
                title=match.group(2).strip(),
                line=match.group(0).strip(),
                text=text[match.start() : end],
            )
        )
    return sections


def section_for_pattern(
    sections: Sequence[HeadingSection], pattern: str
) -> HeadingSection | None:
    compiled = re.compile(pattern, re.IGNORECASE)
    for section in sections:
        if compiled.match(section.line):
            return section
    return None


def read_artifacts(paths: Sequence[Path]) -> tuple[str, list[Finding]]:
    pieces: list[str] = []
    findings: list[Finding] = []
    for path in paths:
        resolved = path.resolve()
        if not resolved.is_file():
            findings.append(
                Finding(
                    "error",
                    "ART-INPUT",
                    "input is not a readable file",
                    display_path(path),
                )
            )
            continue
        try:
            text = resolved.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            findings.append(
                Finding(
                    "error", "ART-UTF8", "input is not valid UTF-8", display_path(path)
                )
            )
            continue
        pieces.append(f"\n\n<!-- artifact-source: {resolved.name} -->\n{text}")
    return "".join(pieces), findings


def validate_brief(
    brief: HeadingSection | None,
    brief_ids: Sequence[str],
    engagement: str,
) -> list[Finding]:
    findings: list[Finding] = []
    if brief is None:
        return findings
    for bid in brief_ids:
        heading_pattern = re.compile(
            rf"^\s*#{{1,6}}\s+{re.escape(bid)}\b.*", re.MULTILINE
        )
        inline_pattern = re.compile(
            rf"^\s*(?:[-*]\s*)?(?:\*\*)?{re.escape(bid)}\b[^\n]*(?::|\.\*\*)",
            re.MULTILINE,
        )
        inline_count = len(inline_pattern.findall(brief.text))
        heading_count = len(heading_pattern.findall(brief.text))
        count = inline_count if inline_count else heading_count
        if count == 0:
            findings.append(
                Finding("error", "BRIEF-MISSING", f"Design Brief is missing {bid}")
            )
        elif count > 1:
            findings.append(
                Finding(
                    "error",
                    "BRIEF-DUPLICATE",
                    f"Design Brief defines {bid} more than once",
                )
            )

    b9_heading = next(
        (
            section
            for section in parse_sections(brief.text)
            if re.match(r"^B9\b", section.title, re.IGNORECASE)
        ),
        None,
    )
    b9_line = re.search(
        r"^\s*(?:[-*]\s*)?(?:\*\*)?B9\b.*$", brief.text, re.MULTILINE
    )
    b9_text = b9_heading.text if b9_heading is not None else (
        b9_line.group(0) if b9_line is not None else ""
    )
    if b9_text:
        normalized = re.sub(r"[-_]", " ", b9_text.lower())
        expected = engagement.replace("-", " ")
        if expected not in normalized:
            findings.append(
                Finding(
                    "warning",
                    "BRIEF-ROUTE",
                    f"B9 does not name the selected engagement '{engagement}'",
                )
            )
    return findings


def direction_sections(sections: Sequence[HeadingSection]) -> list[HeadingSection]:
    return [
        section
        for section in sections
        if re.match(r"^Direction\s+\d+\b", section.title, re.IGNORECASE)
    ]


def validate_directions(
    directions: Sequence[HeadingSection], minimum: int, maximum: int
) -> list[Finding]:
    findings: list[Finding] = []
    count = len(directions)
    if count < minimum or count > maximum:
        findings.append(
            Finding(
                "error",
                "DIRECTION-COUNT",
                f"expected {minimum} to {maximum} Direction blocks; found {count}",
            )
        )
    for section in directions:
        support = re.search(
            r"^\s*(?:[-*]\s*)?(?:\*\*)?Support(?:\.\*\*)?\s*:?\s*(.*)$",
            section.text,
            re.MULTILINE | re.IGNORECASE,
        )
        if support is None or BID_RE.search(support.group(1)) is None:
            findings.append(
                Finding(
                    "error",
                    "DIRECTION-TRACE",
                    f"{section.title} has no Support line with a B-ID trace",
                    section.title,
                )
            )
    return findings


def validate_defaults(text: str) -> list[Finding]:
    findings: list[Finding] = []
    lines = text.splitlines()
    for index, line in enumerate(lines):
        if not re.match(r"^\s*(?:[-*]\s*)?Default\s*:", line, re.IGNORECASE):
            continue
        window = "\n".join(lines[index : index + 6])
        if re.search(r"^\s*(?:[-*]\s*)?Reason\s*:", window, re.MULTILINE | re.IGNORECASE) is None:
            findings.append(
                Finding(
                    "error",
                    "DEFAULT-REASON",
                    "declared Default has no nearby Reason line",
                    f"line {index + 1}",
                )
            )
        if BID_RE.search(window) is None:
            findings.append(
                Finding(
                    "error",
                    "DEFAULT-TRACE",
                    "declared Default has no nearby B-ID trace",
                    f"line {index + 1}",
                )
            )
    return findings


def validate_finding_blocks(critique: HeadingSection | None) -> list[Finding]:
    if critique is None:
        return []
    findings: list[Finding] = []
    starts = list(re.finditer(r"^F\d+\s*\|.*$", critique.text, re.MULTILINE))
    for index, match in enumerate(starts):
        end = starts[index + 1].start() if index + 1 < len(starts) else len(critique.text)
        block = critique.text[match.start() : end]
        if re.search(r"^Trace\s*:", block, re.MULTILINE | re.IGNORECASE) is None:
            findings.append(
                Finding(
                    "error",
                    "FINDING-TRACE",
                    "critique finding has no Trace line",
                    match.group(0).strip(),
                )
            )
        if re.search(r"^(?:Fix|Accepted)\s*:", block, re.MULTILINE | re.IGNORECASE) is None:
            findings.append(
                Finding(
                    "error",
                    "FINDING-DISPOSITION",
                    "critique finding has neither Fix nor Accepted",
                    match.group(0).strip(),
                )
            )
    return findings


def validate_internal_critique(critique: HeadingSection | None) -> list[Finding]:
    if critique is None:
        return []
    findings: list[Finding] = []
    plain = re.sub(r"[*_`]", "", critique.text)
    checks = {
        "CRITIQUE-VERDICT": (
            r"\bVerdict(?:\s+on\s+the\s+deliverable)?\s*:\s*(?:PASS|FAIL)\b",
            "Critique report has no deliverable verdict",
        ),
        "CRITIQUE-MAJOR": (
            r"\bMajor open\s*:\s*0\b",
            "Critique report does not show zero open Major findings",
        ),
        "CRITIQUE-UNTRACED": (
            r"\bUntraced decisions\s*:\s*0\b",
            "Critique report does not show zero untraced decisions",
        ),
        "CRITIQUE-SAMENESS": (
            r"\bSameness test\s*:\s*pass\b",
            "Critique report does not show a passing sameness test",
        ),
    }
    for code, (pattern, message) in checks.items():
        if re.search(pattern, plain, re.IGNORECASE) is None:
            findings.append(Finding("error", code, message, "Critique report"))

    blocking_zero = re.search(
        r"\bBlocking(?:\s+open)?\s*:\s*0(?:\s+open)?\b", plain, re.IGNORECASE
    )
    blocking_fixed = re.search(
        r"every\s+Blocking\s+finding\s+carries\s+a\s+specified\s+fix", plain, re.IGNORECASE
    )
    if blocking_zero is None and blocking_fixed is None:
        findings.append(
            Finding(
                "error",
                "CRITIQUE-BLOCKING",
                "Critique report does not show zero open Blocking findings or specified closure",
                "Critique report",
            )
        )
    return findings


def validate_engagement_specific(
    engagement: str,
    sections: Sequence[HeadingSection],
    system: HeadingSection | None,
) -> list[Finding]:
    findings: list[Finding] = []
    if system is not None:
        if BID_RE.search(system.text) is None:
            findings.append(
                Finding(
                    "error",
                    "SYSTEM-TRACE",
                    "System spec contains no B-ID trace",
                    system.title,
                )
            )
        if re.search(r"\bmotion\b", system.text, re.IGNORECASE) is None:
            findings.append(
                Finding(
                    "error",
                    "SYSTEM-MOTION",
                    "System spec does not state its motion decision, including an explicit none",
                    system.title,
                )
            )
        active_motion = re.search(
            r"\b(?:animation|animated|parallax|scroll[- ]trigger|motion decision)\b",
            system.text,
            re.IGNORECASE,
        )
        explicit_none = re.search(r"\bmotion\s*:\s*(?:none|no animation)\b", system.text, re.IGNORECASE)
        if active_motion is not None and explicit_none is None and re.search(
            r"^#{1,6}\s+Motion decision\s+M\d+\b", system.text, re.MULTILINE | re.IGNORECASE
        ) is None:
            findings.append(
                Finding(
                    "warning",
                    "MOTION-RECORD",
                    "System spec appears to admit animation without a Motion decision record",
                    system.title,
                )
            )

    by_title = {section.title.lower(): section for section in sections}
    if engagement == "improve":
        keep = next((s for s in sections if s.title.lower().startswith("keep list")), None)
        fix = next((s for s in sections if s.title.lower().startswith("fix list")), None)
        improve = next((s for s in sections if s.title.lower().startswith("improve list")), None)
        if keep is not None and "B4" not in keep.text:
            findings.append(Finding("error", "IMPROVE-KEEP", "Keep list has no B4 trace", keep.title))
        if fix is not None and not re.search(r"\bF\d+\b|\bnone\b", fix.text, re.IGNORECASE):
            findings.append(
                Finding("error", "IMPROVE-FIX", "Fix list has no finding trace or explicit none", fix.title)
            )
        if improve is not None and not re.search(r"\bB9\b|\bnone\b", improve.text, re.IGNORECASE):
            findings.append(
                Finding(
                    "error",
                    "IMPROVE-GOAL",
                    "Improve list has no B9 goal trace or explicit none",
                    improve.title,
                )
            )
    elif engagement == "single-flow":
        flow = next((s for s in sections if s.title.lower().startswith("flow guidance")), None)
        if flow is not None:
            if BID_RE.search(flow.text) is None:
                findings.append(Finding("error", "FLOW-TRACE", "Flow guidance has no B-ID trace", flow.title))
            for state in ("entry", "error", "empty", "exit"):
                if re.search(rf"\b{state}\b", flow.text, re.IGNORECASE) is None:
                    findings.append(
                        Finding(
                            "error",
                            "FLOW-STATE",
                            f"Flow guidance does not cover {state}",
                            flow.title,
                        )
                    )
    del by_title
    return findings


def validate_artifacts(
    text: str,
    engagement: str,
    mode: str,
    contracts: Mapping[str, Any],
) -> list[Finding]:
    findings: list[Finding] = []
    engagement_map = contracts.get("engagements")
    brief_ids = contracts.get("brief_ids")
    if not isinstance(engagement_map, dict) or engagement not in engagement_map:
        raise ContractError(f"unknown engagement: {engagement}")
    if not isinstance(brief_ids, list) or not all(isinstance(item, str) for item in brief_ids):
        raise ContractError("brief_ids must be a list of strings")
    contract = engagement_map[engagement]
    if not isinstance(contract, dict):
        raise ContractError(f"engagement contract must be an object: {engagement}")

    sections = parse_sections(text)
    required = contract.get("required_headings", [])
    if not isinstance(required, list):
        raise ContractError("required_headings must be a list")
    matched: dict[str, HeadingSection | None] = {}
    for entry in required:
        if not isinstance(entry, dict):
            raise ContractError("required heading entries must be objects")
        identifier = entry.get("id")
        pattern = entry.get("pattern")
        if not isinstance(identifier, str) or not isinstance(pattern, str):
            raise ContractError("required heading entries need string id and pattern")
        section = section_for_pattern(sections, pattern)
        matched[identifier] = section
        if section is None:
            findings.append(
                Finding("error", "ARTIFACT-MISSING", f"missing required section: {identifier}")
            )

    brief = matched.get("design-brief")
    system = matched.get("system-spec")
    critique = matched.get("critique-report")
    findings.extend(validate_brief(brief, brief_ids, engagement))

    direction_rule = contract.get("direction_count", {})
    if not isinstance(direction_rule, dict):
        raise ContractError("direction_count must be an object")
    minimum = direction_rule.get("minimum")
    maximum = direction_rule.get("maximum")
    if not isinstance(minimum, int) or not isinstance(maximum, int):
        raise ContractError("direction_count minimum and maximum must be integers")
    findings.extend(validate_directions(direction_sections(sections), minimum, maximum))
    findings.extend(validate_defaults(text))
    findings.extend(validate_finding_blocks(critique))
    if mode == "internal":
        findings.extend(validate_internal_critique(critique))
    findings.extend(validate_engagement_specific(engagement, sections, system))

    for match in PLACEHOLDER_RE.finditer(text):
        findings.append(
            Finding(
                "error",
                "ARTIFACT-PLACEHOLDER",
                f"unfinished placeholder: {match.group(0)}",
                f"offset {match.start()}",
            )
        )
    for match in PRIVATE_PATH_RE.finditer(text):
        findings.append(
            Finding(
                "error",
                "ARTIFACT-PRIVATE-PATH",
                "artifact contains a personal local path",
                f"offset {match.start()}",
            )
        )
    return findings


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Validate ux-fit Markdown artifacts against an engagement contract."
    )
    parser.add_argument("inputs", nargs="+", type=Path)
    parser.add_argument("--engagement", required=True)
    parser.add_argument("--mode", choices=("internal", "client"), default="internal")
    parser.add_argument("--json", action="store_true", dest="json_output")
    parser.add_argument("--root", type=Path, default=skill_root_from_script())
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        contracts = load_contracts(args.root.resolve())
        text, input_findings = read_artifacts(args.inputs)
        findings = input_findings
        if text:
            findings.extend(validate_artifacts(text, args.engagement, args.mode, contracts))
    except ContractError as exc:
        print(f"artifact-validator: ERROR: {exc}", file=sys.stderr)
        return 2

    errors = [finding for finding in findings if finding.severity == "error"]
    warnings = [finding for finding in findings if finding.severity == "warning"]
    result = {
        "engagement": args.engagement,
        "mode": args.mode,
        "errors": len(errors),
        "warnings": len(warnings),
        "evidence_level": "contract-only",
        "findings": [asdict(finding) for finding in findings],
        "verdict": "PASS" if not errors else "FAIL",
    }
    if args.json_output:
        print(json.dumps(result, indent=2))
    else:
        print(
            f"ux-fit artifact contract: {result['verdict']} "
            f"({len(errors)} error(s), {len(warnings)} warning(s))"
        )
        print("evidence level: contract-only; rendered behavior is not verified")
        for finding in findings:
            print(
                f"[{finding.severity.upper()}] {finding.code} {finding.location}: "
                f"{finding.message}"
            )
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
