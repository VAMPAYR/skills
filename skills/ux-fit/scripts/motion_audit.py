from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Iterable, Sequence


@dataclass(frozen=True)
class Finding:
    severity: str
    code: str
    message: str
    location: str


@dataclass(frozen=True)
class MotionRecord:
    identifier: str
    fields: dict[str, str]
    location: str


SOURCE_EXTENSIONS = {
    ".css",
    ".scss",
    ".sass",
    ".less",
    ".html",
    ".htm",
    ".js",
    ".jsx",
    ".mjs",
    ".cjs",
    ".ts",
    ".tsx",
    ".vue",
    ".svelte",
}
IGNORED_PARTS = {".git", "node_modules", "dist", "build", "coverage", ".next"}
REQUIRED_FIELDS = (
    "surface",
    "purpose",
    "trigger",
    "trace",
    "content before motion",
    "reduced variant",
    "no motion fallback",
    "effect budget",
    "verification",
)
ALLOWED_PURPOSES = {"feedback", "state", "continuity", "progress", "narrative"}
BID_RE = re.compile(r"\bB(?:1[01]|[1-9])\b")
MOTION_HEADING_RE = re.compile(
    r"^(#{1,6})\s+Motion decision\s+(M[\w.-]+)\s*$", re.MULTILINE | re.IGNORECASE
)


def display_path(path: Path) -> str:
    resolved = path.resolve()
    try:
        return resolved.relative_to(Path.cwd().resolve()).as_posix()
    except ValueError:
        return resolved.name


def normalize_field(value: str) -> str:
    return re.sub(r"[-_]+", " ", re.sub(r"\s+", " ", value.strip().lower()))


def parse_motion_records(text: str, source: str) -> tuple[list[MotionRecord], list[Finding]]:
    records: list[MotionRecord] = []
    findings: list[Finding] = []
    matches = list(MOTION_HEADING_RE.finditer(text))
    seen: set[str] = set()
    all_headings = list(re.finditer(r"^(#{1,6})\s+.+?\s*$", text, re.MULTILINE))

    for match in matches:
        level = len(match.group(1))
        end = len(text)
        for heading in all_headings:
            if heading.start() <= match.start():
                continue
            if len(heading.group(1)) <= level:
                end = heading.start()
                break
        identifier = match.group(2).upper()
        line_number = text.count("\n", 0, match.start()) + 1
        location = f"{source}:{line_number}"
        block = text[match.end() : end]
        fields: dict[str, str] = {}
        for field_match in re.finditer(
            r"^\s*[-*]\s*([^:\n]+):\s*(.*?)\s*$", block, re.MULTILINE
        ):
            key = normalize_field(field_match.group(1))
            fields[key] = field_match.group(2).strip()
        if identifier in seen:
            findings.append(
                Finding("error", "MOTION-DUPLICATE", f"duplicate motion record {identifier}", location)
            )
        seen.add(identifier)
        records.append(MotionRecord(identifier, fields, location))
    return records, findings


def validate_motion_records(records: Sequence[MotionRecord]) -> list[Finding]:
    findings: list[Finding] = []
    scroll_by_surface: dict[str, list[str]] = {}

    for record in records:
        for field in REQUIRED_FIELDS:
            if not record.fields.get(field, "").strip():
                findings.append(
                    Finding(
                        "error",
                        "MOTION-FIELD",
                        f"{record.identifier} is missing '{field}'",
                        record.location,
                    )
                )

        purpose = record.fields.get("purpose", "").lower()
        admitted = {item for item in ALLOWED_PURPOSES if re.search(rf"\b{item}\b", purpose)}
        if purpose and not admitted:
            findings.append(
                Finding(
                    "error",
                    "MOTION-PURPOSE",
                    f"{record.identifier} has no admitted purpose",
                    record.location,
                )
            )
        if re.search(r"\b(?:decorative|decoration|delight only)\b", purpose):
            findings.append(
                Finding(
                    "error",
                    "MOTION-DECORATION",
                    f"{record.identifier} admits decoration without a functional or product-specific purpose",
                    record.location,
                )
            )

        trace = record.fields.get("trace", "")
        if trace and BID_RE.search(trace) is None:
            findings.append(
                Finding(
                    "error",
                    "MOTION-TRACE",
                    f"{record.identifier} has no B-ID trace",
                    record.location,
                )
            )

        content = record.fields.get("content before motion", "").lower()
        if content and not re.search(r"\b(?:visible|readable|present|usable)\b", content):
            findings.append(
                Finding(
                    "error",
                    "MOTION-CONTENT",
                    f"{record.identifier} does not state that content survives before motion",
                    record.location,
                )
            )

        trigger = record.fields.get("trigger", "").lower()
        surface = record.fields.get("surface", "unspecified").strip().lower()
        if "scroll" in trigger:
            scroll_by_surface.setdefault(surface, []).append(record.identifier)
            if not re.search(r"\b(?:visible|readable|present|usable)\b", content):
                findings.append(
                    Finding(
                        "error",
                        "MOTION-SCROLL-CONTENT",
                        f"{record.identifier} is scroll-triggered but content is not explicitly available before it runs",
                        record.location,
                    )
                )

        combined = " ".join(record.fields.values()).lower()
        reduced = record.fields.get("reduced variant", "").lower()
        if re.search(r"\b(?:parallax|zoom|scale(?:d|s|ing)?)\b", combined) and not re.search(
            r"\b(?:remove|removed|none|off|zero|0px|no travel)\b", reduced
        ):
            findings.append(
                Finding(
                    "error",
                    "MOTION-REDUCE-RISK",
                    f"{record.identifier} keeps high-risk transit without stating its removal",
                    record.location,
                )
            )

    for surface, identifiers in scroll_by_surface.items():
        if len(identifiers) > 1:
            findings.append(
                Finding(
                    "error",
                    "AG-M2",
                    f"surface '{surface}' has {len(identifiers)} scroll-triggered motion records; one deliberate moment is the limit",
                    ", ".join(identifiers),
                )
            )
    return findings


def collect_source_files(paths: Sequence[Path]) -> list[Path]:
    files: list[Path] = []
    seen: set[Path] = set()
    for path in paths:
        resolved = path.resolve()
        candidates: Iterable[Path]
        if resolved.is_file():
            candidates = (resolved,)
        elif resolved.is_dir():
            candidates = (candidate for candidate in resolved.rglob("*") if candidate.is_file())
        else:
            continue
        for candidate in candidates:
            if candidate.suffix.lower() not in SOURCE_EXTENSIONS:
                continue
            if any(part in IGNORED_PARTS for part in candidate.parts):
                continue
            canonical = candidate.resolve()
            if canonical not in seen:
                seen.add(canonical)
                files.append(canonical)
    return sorted(files)


def line_findings(path: Path, text: str) -> list[Finding]:
    findings: list[Finding] = []
    for line_number, line in enumerate(text.splitlines(), start=1):
        location = f"{display_path(path)}:{line_number}"
        lowered = line.lower()
        if re.search(r"\banimation\b[^;\n]*\binfinite\b", lowered):
            findings.append(
                Finding(
                    "warning",
                    "MOTION-INFINITE",
                    "infinite animation needs an essential-progress or bounded-attention justification",
                    location,
                )
            )
        if re.search(r"\btransition\s*:\s*all\b", lowered):
            findings.append(
                Finding(
                    "warning",
                    "MOTION-TRANSITION-ALL",
                    "transition: all can animate unintended properties",
                    location,
                )
            )
        if re.search(r"\b(?:animation|transition)(?:-duration)?\s*:", lowered):
            for duration, unit in re.findall(
                r"(?<![\w.])((?:\d+(?:\.\d+)?|\.\d+))\s*(ms|s)\b", lowered
            ):
                milliseconds = float(duration) * (1000 if unit == "s" else 1)
                if milliseconds > 500:
                    findings.append(
                        Finding(
                            "warning",
                            "MOTION-DURATION",
                            f"{milliseconds:g}ms exceeds the routine interaction band and needs a traced exception",
                            location,
                        )
                    )
        if re.search(r"\b(?:top|left|right|bottom|width|height)\b", lowered) and re.search(
            r"\b(?:animation|transition)\b", lowered
        ):
            findings.append(
                Finding(
                    "warning",
                    "MOTION-LAYOUT-PROPERTY",
                    "motion may change layout; verify stability and performance in the rendered surface",
                    location,
                )
            )
    return findings


def audit_source(paths: Sequence[Path]) -> tuple[list[Finding], bool, int]:
    findings: list[Finding] = []
    files = collect_source_files(paths)
    if not files:
        return [Finding("error", "SOURCE-EMPTY", "no supported frontend source files found", "source")], False, 0

    texts: list[tuple[Path, str]] = []
    for path in files:
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            findings.append(
                Finding(
                    "warning",
                    "SOURCE-UTF8",
                    "source file is not valid UTF-8 and was skipped",
                    display_path(path),
                )
            )
            continue
        texts.append((path, text))
        findings.extend(line_findings(path, text))

    combined = "\n".join(text for _, text in texts)
    motion_pattern = re.compile(
        r"@keyframes|\banimation(?:-name|-duration)?\s*:|\btransition(?:-property|-duration)?\s*:|"
        r"\.animate\s*\(|\brequestAnimationFrame\s*\(|\bwhileInView\b|\bscroll-timeline\b|\bview-timeline\b",
        re.IGNORECASE,
    )
    has_motion = motion_pattern.search(combined) is not None
    if has_motion and re.search(r"prefers-reduced-motion\s*:\s*reduce", combined, re.IGNORECASE) is None:
        findings.append(
            Finding(
                "error",
                "MOTION-REDUCED-MISSING",
                "motion implementation has no prefers-reduced-motion: reduce handling in the audited source",
                "source set",
            )
        )

    reveal_signal_pattern = re.compile(
        r"data-aos|ScrollReveal|reveal-on-scroll|fade-up|\bwhileInView\b|\bview-timeline\b",
        re.IGNORECASE,
    )
    reveal_usage_pattern = re.compile(
        r"data-aos\s*=|ScrollReveal\s*\(|whileInView\s*=|"
        r"class(?:Name)?\s*=\s*['\"][^'\"]*\b(?:fade-up|reveal-on-scroll)\b",
        re.IGNORECASE,
    )
    reveal_signals = list(reveal_signal_pattern.finditer(combined))
    reveal_usages = list(reveal_usage_pattern.finditer(combined))
    if len(reveal_usages) > 1:
        findings.append(
            Finding(
                "error",
                "AG-M2",
                "multiple scroll-reveal uses indicate a repeated reveal pattern",
                "source set",
            )
        )
    elif reveal_signals:
        findings.append(
            Finding(
                "warning",
                "MOTION-SCROLL-REVIEW",
                "one scroll-linked effect requires a matching decision record and rendered verification",
                "source set",
            )
        )
    if reveal_usages and re.search(r"opacity\s*:\s*0\b", combined, re.IGNORECASE):
        findings.append(
            Finding(
                "error",
                "MOTION-HIDDEN-CONTENT",
                "scroll-reveal implementation appears to hide content before its trigger",
                "source set",
            )
        )

    if re.search(
        r"\bparallax\b|background-attachment\s*:\s*fixed|\bscroll-timeline\b|\bview-timeline\b",
        combined,
        re.IGNORECASE,
    ):
        findings.append(
            Finding(
                "warning",
                "MOTION-VESTIBULAR",
                "high-risk scroll or parallax behavior needs removal under reduced motion and rendered review",
                "source set",
            )
        )

    hover_transform = re.compile(r"(?is):hover[^{}]*\{[^{}]*\btransform\s*:")
    if hover_transform.search(combined):
        findings.append(
            Finding(
                "warning",
                "AG-M1",
                "hover transform needs confirmation that the element is activatable and has a non-motion state cue",
                "source set",
            )
        )
    if re.search(r"addEventListener\s*\(\s*['\"]scroll['\"]", combined, re.IGNORECASE):
        findings.append(
            Finding(
                "warning",
                "MOTION-SCROLL-HANDLER",
                "manual scroll handler needs rendered performance and input-stability verification",
                "source set",
            )
        )
    return findings, has_motion, len(files)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Validate ux-fit motion decisions and statically audit frontend source."
    )
    parser.add_argument("--spec", type=Path)
    parser.add_argument("--source", type=Path, action="append", default=[])
    parser.add_argument("--json", action="store_true", dest="json_output")
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    if args.spec is None and not args.source:
        print("motion-audit: ERROR: provide --spec, --source, or both", file=sys.stderr)
        return 2

    findings: list[Finding] = []
    records: list[MotionRecord] = []
    explicit_none = False
    if args.spec is not None:
        if not args.spec.is_file():
            findings.append(
                Finding("error", "SPEC-MISSING", "motion spec is not a file", display_path(args.spec))
            )
        else:
            try:
                spec_text = args.spec.read_text(encoding="utf-8")
            except UnicodeDecodeError:
                findings.append(
                    Finding(
                        "error",
                        "SPEC-UTF8",
                        "motion spec is not valid UTF-8",
                        display_path(args.spec),
                    )
                )
            else:
                records, parse_findings = parse_motion_records(
                    spec_text, display_path(args.spec)
                )
                findings.extend(parse_findings)
                findings.extend(validate_motion_records(records))
                explicit_none = re.search(
                    r"\bmotion\s*:\s*(?:none|no animation)\b", spec_text, re.IGNORECASE
                ) is not None

    has_motion = False
    files_scanned = 0
    if args.source:
        source_findings, has_motion, files_scanned = audit_source(args.source)
        findings.extend(source_findings)
        if has_motion and not records and not explicit_none:
            findings.append(
                Finding(
                    "error",
                    "MOTION-RECORD-MISSING",
                    "motion exists in source but no Motion decision record was supplied",
                    "source set",
                )
            )
        if has_motion and explicit_none:
            findings.append(
                Finding(
                    "error",
                    "MOTION-SPEC-CONFLICT",
                    "the specification states that no animation ships, but source motion was detected",
                    "source set",
                )
            )

    errors = [finding for finding in findings if finding.severity == "error"]
    warnings = [finding for finding in findings if finding.severity == "warning"]
    if args.source:
        evidence_level = "static-source"
    else:
        evidence_level = "specification-only"
    result = {
        "verdict": "PASS" if not errors else "FAIL",
        "errors": len(errors),
        "warnings": len(warnings),
        "records": len(records),
        "source_files": files_scanned,
        "motion_detected": has_motion,
        "evidence_level": evidence_level,
        "rendered_verification": False,
        "findings": [asdict(finding) for finding in findings],
    }
    if args.json_output:
        print(json.dumps(result, indent=2))
    else:
        print(
            f"ux-fit motion audit: {result['verdict']} "
            f"({len(errors)} error(s), {len(warnings)} warning(s))"
        )
        print(f"evidence level: {evidence_level}; rendered behavior is not verified")
        for finding in findings:
            print(
                f"[{finding.severity.upper()}] {finding.code} {finding.location}: "
                f"{finding.message}"
            )
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
