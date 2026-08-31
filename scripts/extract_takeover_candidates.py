#!/usr/bin/env python3
"""Extract seven takeover artifacts from a copied ChatGPT Markdown response.

Safety properties:
- Reads only inbox/R000_TAKEOVER_RAW.md by default.
- Writes only under inbox/R000_takeover_candidate/ by default.
- Never modifies control/ or Git history.
- Preserves the raw source file byte-for-byte.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import html
import io
import json
import re
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable

EXPECTED_FILES = [
    "PROJECT_CHARTER.md",
    "CANONICAL_STATE.md",
    "CLAIM_LEDGER.csv",
    "workflow.json",
    "DEPENDENCY_GRAPH.mmd",
    "HUMAN_CONTROL_PANEL.md",
    "TAKEOVER_AUDIT.md",
]

EXPECTED_LEDGER_HEADER = [
    "claim_id",
    "round_id",
    "statement",
    "hypotheses",
    "status",
    "dependency_ids",
    "evidence_paths",
    "audit_status",
    "commit_hash",
    "notes",
]

EXPECTED_WORKFLOW_KEYS = {
    "schema_version",
    "project_name",
    "canonical_round",
    "terminal_status",
    "first_open_arrow",
    "active_route",
    "promoted_claim_ids",
    "refuted_claim_ids",
    "revoked_claim_ids",
    "next_allowed_actions",
}

HEADING_RE = re.compile(r"^\s*\\?##\s+([A-Za-z0-9_.\\-]+)\s*$")
FENCE_RE = re.compile(r"^\s*(`{3,})([A-Za-z0-9_-]*)\s*$")


@dataclass(frozen=True)
class Section:
    name: str
    heading_line: int
    end_line: int
    body_lines: list[str]
    opening_fence: str | None
    closing_fence_line: int | None
    warnings: list[str]


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_path(path: Path) -> str:
    return sha256_bytes(path.read_bytes())


def normalize_name(raw: str) -> str:
    return raw.replace("\\_", "_")


def locate_sections(lines: list[str]) -> dict[str, tuple[int, int]]:
    found: list[tuple[str, int]] = []
    for idx, line in enumerate(lines):
        match = HEADING_RE.match(line.rstrip("\r\n"))
        if not match:
            continue
        name = normalize_name(match.group(1))
        if name in EXPECTED_FILES:
            found.append((name, idx))

    positions: dict[str, tuple[int, int]] = {}
    for pos, (name, start_idx) in enumerate(found):
        if name in positions:
            raise ValueError(
                f"Duplicate artifact heading {name!r} at lines "
                f"{positions[name][0] + 1} and {start_idx + 1}."
            )
        end_idx = found[pos + 1][1] if pos + 1 < len(found) else len(lines)
        positions[name] = (start_idx, end_idx)
    return positions


def trim_blank_edges(lines: list[str]) -> list[str]:
    start = 0
    end = len(lines)
    while start < end and not lines[start].strip():
        start += 1
    while end > start and not lines[end - 1].strip():
        end -= 1
    return lines[start:end]


def extract_section(name: str, lines: list[str], start_idx: int, end_idx: int) -> Section:
    warnings: list[str] = []
    body = trim_blank_edges(lines[start_idx + 1 : end_idx])
    opening_fence: str | None = None
    closing_line: int | None = None

    if body:
        match = FENCE_RE.match(body[0].rstrip("\r\n"))
        if match:
            opening_fence = match.group(1)
            # Use the last exact fence before the next artifact heading. This tolerates
            # copied outputs that contain nested code fences of the same length.
            close_rel: int | None = None
            exact_close = re.compile(rf"^\s*{re.escape(opening_fence)}\s*$")
            for rel in range(len(body) - 1, 0, -1):
                if exact_close.match(body[rel].rstrip("\r\n")):
                    close_rel = rel
                    break
            if close_rel is None:
                warnings.append(
                    f"Opening fence {opening_fence!r} found, but no closing fence was found; "
                    "the whole remaining section was retained."
                )
                body = body[1:]
            else:
                closing_line = start_idx + 2 + close_rel
                trailing = trim_blank_edges(body[close_rel + 1 :])
                if trailing:
                    warnings.append(
                        f"Ignored {len(trailing)} nonblank/trailing line(s) after the outer closing fence."
                    )
                body = body[1:close_rel]

    body = trim_blank_edges(body)
    return Section(
        name=name,
        heading_line=start_idx + 1,
        end_line=end_idx,
        body_lines=body,
        opening_fence=opening_fence,
        closing_fence_line=closing_line,
        warnings=warnings,
    )


def normalize_common(text: str) -> str:
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    text = html.unescape(text)
    # ChatGPT's rendered-copy path often escapes underscores in file names,
    # identifiers, JSON keys, and CSV fields.
    text = text.replace("\\_", "_")
    return text


def normalize_markdown(text: str) -> str:
    text = normalize_common(text)
    # Restore Markdown headings copied as \# / \## without touching TeX commands.
    text = re.sub(r"(?m)^(\s*)\\(#{1,6})(\s+)", r"\1\2\3", text)
    # Restore copied ordered-list markers such as 1\.
    text = re.sub(r"(?m)^(\s*\d+)\\\.(\s+)", r"\1.\2", text)
    return text.rstrip() + "\n"


def normalize_mermaid(text: str) -> str:
    text = normalize_common(text)
    # Restore Mermaid node delimiters copied as A\[...\]. Preserve standalone
    # TeX display delimiters because they are not expected inside .mmd files.
    text = text.replace("\\[", "[").replace("\\]", "]")
    text = re.sub(r"(?m)^(\s*)\\(#{1,6})(\s+)", r"\1\2\3", text)
    return text.rstrip() + "\n"


def normalize_artifact(name: str, raw_text: str) -> str:
    if name.endswith(".md"):
        return normalize_markdown(raw_text)
    if name.endswith(".mmd"):
        return normalize_mermaid(raw_text)
    text = normalize_common(raw_text)
    return text.rstrip() + "\n"


def validate_json(text: str) -> tuple[bool, str, dict | None]:
    try:
        obj = json.loads(text)
    except Exception as exc:  # noqa: BLE001 - report exact parser failure
        return False, f"invalid JSON: {exc}", None
    if not isinstance(obj, dict):
        return False, f"JSON top level is {type(obj).__name__}, expected object", None
    missing = sorted(EXPECTED_WORKFLOW_KEYS - set(obj))
    extra_note = ""
    if missing:
        extra_note = f"; incompatible with local workflow schema, missing keys: {missing}"
    return True, f"valid JSON object with {len(obj)} top-level keys{extra_note}", obj


def validate_csv(text: str) -> tuple[bool, str, list[str] | None, int]:
    try:
        reader = csv.reader(io.StringIO(text))
        rows = [row for row in reader if row]
    except Exception as exc:  # noqa: BLE001
        return False, f"invalid CSV: {exc}", None, 0
    if not rows:
        return False, "empty CSV", None, 0
    header = rows[0]
    row_count = len(rows) - 1
    if header == EXPECTED_LEDGER_HEADER:
        return True, f"valid CSV; local ledger schema matches; {row_count} data row(s)", header, row_count
    return (
        True,
        "valid CSV syntax, but local ledger schema does not match; "
        f"got {header}, expected {EXPECTED_LEDGER_HEADER}; {row_count} data row(s)",
        header,
        row_count,
    )


def artifact_validation(name: str, text: str) -> tuple[str, bool]:
    if name == "workflow.json":
        ok, message, _ = validate_json(text)
        return message, ok
    if name == "CLAIM_LEDGER.csv":
        ok, message, _, _ = validate_csv(text)
        return message, ok
    if name == "DEPENDENCY_GRAPH.mmd":
        first = next((line.strip() for line in text.splitlines() if line.strip()), "")
        ok = first.startswith(("flowchart ", "graph "))
        return (
            f"first nonblank line is {first!r}; " + ("Mermaid graph header detected" if ok else "Mermaid graph header NOT detected"),
            ok,
        )
    if name.endswith(".md"):
        first = next((line.strip() for line in text.splitlines() if line.strip()), "")
        ok = first.startswith("#")
        return (
            f"first nonblank line is {first!r}; " + ("Markdown heading detected" if ok else "Markdown heading NOT detected"),
            ok,
        )
    return "no validator configured", True


def write_report(
    output_dir: Path,
    raw_path: Path,
    sections: Iterable[Section],
    validations: dict[str, tuple[str, bool]],
) -> None:
    lines: list[str] = [
        "# R000 Takeover Extraction Report",
        "",
        "## Safety",
        "",
        f"- Raw source: `{raw_path}`",
        f"- Raw SHA-256: `{sha256_path(raw_path)}`",
        "- `control/` was not modified.",
        "- Extracted files are candidates only; none is canonically promoted.",
        "",
        "## Artifacts",
        "",
        "| Artifact | Source lines | Outer fence | SHA-256 | Validation |",
        "|---|---:|---:|---|---|",
    ]
    warnings: list[str] = []
    blocking: list[str] = []

    for section in sections:
        path = output_dir / section.name
        validation, ok = validations[section.name]
        fence = section.opening_fence or "none"
        lines.append(
            f"| `{section.name}` | {section.heading_line}–{section.end_line} | "
            f"`{fence}` | `{sha256_path(path)}` | {validation.replace('|', '\\|')} |"
        )
        for warning in section.warnings:
            warnings.append(f"- `{section.name}`: {warning}")
        if not ok:
            blocking.append(f"- `{section.name}`: {validation}")

    lines.extend(["", "## Structural warnings", ""])
    lines.extend(warnings or ["- None."])
    lines.extend(["", "## Blocking validation failures", ""])
    lines.extend(blocking or ["- None."])
    lines.extend(
        [
            "",
            "## Promotion status",
            "",
            "`CANDIDATE_ONLY`",
            "",
            "Do not copy these files into `control/` until schema repair and independent audit are complete.",
            "",
        ]
    )
    (output_dir / "EXTRACTION_REPORT.md").write_text("\n".join(lines), encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--raw",
        type=Path,
        default=Path("inbox/R000_TAKEOVER_RAW.md"),
        help="copied raw takeover response",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("inbox/R000_takeover_candidate"),
        help="candidate output directory",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="replace an existing candidate directory",
    )
    args = parser.parse_args()

    raw_path = args.raw.resolve()
    output_dir = args.output.resolve()

    if not raw_path.is_file():
        print(f"ERROR: raw source does not exist: {raw_path}", file=sys.stderr)
        return 2
    if output_dir.exists():
        if not args.force:
            print(
                f"ERROR: output directory already exists: {output_dir}\n"
                "Re-run with --force only after reviewing/removing the previous candidate output.",
                file=sys.stderr,
            )
            return 2
        import shutil

        shutil.rmtree(output_dir)
    output_dir.mkdir(parents=True, exist_ok=False)

    raw_bytes = raw_path.read_bytes()
    try:
        raw_text = raw_bytes.decode("utf-8-sig")
    except UnicodeDecodeError as exc:
        print(f"ERROR: raw source is not UTF-8: {exc}", file=sys.stderr)
        return 2
    lines = raw_text.splitlines(keepends=True)

    try:
        positions = locate_sections(lines)
    except ValueError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2

    missing = [name for name in EXPECTED_FILES if name not in positions]
    if missing:
        print(f"ERROR: missing artifact heading(s): {missing}", file=sys.stderr)
        return 2

    sections: list[Section] = []
    validations: dict[str, tuple[str, bool]] = {}
    for name in EXPECTED_FILES:
        start_idx, end_idx = positions[name]
        section = extract_section(name, lines, start_idx, end_idx)
        sections.append(section)
        raw_body = "".join(section.body_lines)
        normalized = normalize_artifact(name, raw_body)
        (output_dir / name).write_text(normalized, encoding="utf-8", newline="\n")
        validations[name] = artifact_validation(name, normalized)

    write_report(output_dir, raw_path, sections, validations)

    print(f"RAW_SHA256={sha256_bytes(raw_bytes)}")
    print(f"OUTPUT_DIR={output_dir}")
    for section in sections:
        message, ok = validations[section.name]
        status = "PASS" if ok else "FAIL"
        print(
            f"{status:4s}  {section.name:28s} "
            f"lines={section.heading_line}-{section.end_line} sha256={sha256_path(output_dir / section.name)}"
        )
        print(f"      {message}")
    print(f"REPORT={output_dir / 'EXTRACTION_REPORT.md'}")
    print("CONTROL_MODIFIED=NO")

    # Syntactic extraction can succeed while schema compatibility fails. Return
    # success so the user can inspect the generated candidates and report.
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
