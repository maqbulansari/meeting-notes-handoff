#!/usr/bin/env python3
"""Validate that a generated meeting handoff Markdown file conforms to SKILL.md."""

from __future__ import annotations

import re
import sys
from dataclasses import dataclass
from pathlib import Path

REQUIRED_SECTIONS = [
    "Key Decisions",
    "Action Items",
    "Blockers & Risks",
    "Open Questions & Deferred Topics",
]

REQUIRED_METADATA_LABELS = (
    "Date",
    "Participants",
    "Source Context",
)

TEMPLATE_PLACEHOLDER_PATTERNS = (
    re.compile(r"<!--.*?-->", re.DOTALL),
    re.compile(r"<(?:Concise|YYYY-MM-DD|Comma-separated|1-sentence|Explicitly|Specific|Name or|Date or|Context,|Active impediment|Potential future|Unresolved question|owner/timing|details or|reason if)[^>]*>"),
)


@dataclass
class ValidationResult:
    """Result of validating a single handoff Markdown document."""

    errors: list[str]

    @property
    def is_valid(self) -> bool:
        return not self.errors


def _strip_code_spans(text: str) -> str:
    """Remove fenced and inline code spans so technical tokens don't trigger false positives."""
    without_fences = re.sub(r"```.*?```", "", text, flags=re.DOTALL)
    return re.sub(r"`[^`\n]+`", "", without_fences)


def _split_sections(lines: list[str]) -> tuple[list[str], list[tuple[str, list[str]]]]:
    """Split document into header/metadata lines and ordered (heading, body_lines) sections."""
    header_lines: list[str] = []
    sections: list[tuple[str, list[str]]] = []
    current_heading: str | None = None
    current_body: list[str] = []

    for line in lines:
        if line.startswith("## "):
            if current_heading is not None:
                sections.append((current_heading, current_body))
            current_heading = line[3:].strip()
            current_body = []
        elif current_heading is None:
            header_lines.append(line)
        else:
            current_body.append(line)

    if current_heading is not None:
        sections.append((current_heading, current_body))

    return header_lines, sections


def _validate_header_and_metadata(header_lines: list[str], errors: list[str]) -> None:
    """Check H1 title format and required Date/Participants/Source Context metadata bullets."""
    non_empty = [line.strip() for line in header_lines if line.strip()]
    if not non_empty:
        errors.append("Missing H1 title '# Meeting Handoff: <Title>'.")
        return

    first_line = non_empty[0]
    if not first_line.startswith("# Meeting Handoff:"):
        errors.append(
            f"First heading must start with '# Meeting Handoff:', got: {first_line!r}"
        )
    else:
        title = first_line.removeprefix("# Meeting Handoff:").strip()
        if not title:
            errors.append("H1 '# Meeting Handoff:' is missing a title.")

    header_block = "\n".join(header_lines)
    for label in REQUIRED_METADATA_LABELS:
        pattern = re.compile(rf"^- \*\*{re.escape(label)}:\*\*\s*(.+)$", re.MULTILINE)
        match = pattern.search(header_block)
        if not match or not match.group(1).strip():
            errors.append(f"Missing or empty metadata field '- **{label}:**'.")


def _validate_action_items_body(body_lines: list[str], errors: list[str]) -> None:
    """Validate that Action Items contains either 'None recorded.' or a well-formed 4-column table."""
    content_lines = [line.strip() for line in body_lines if line.strip()]
    if content_lines == ["None recorded."]:
        return

    table_lines = [line for line in content_lines if line.startswith("|")]
    if len(table_lines) < 3:
        errors.append(
            "Section 'Action Items' must contain either 'None recorded.' or a Markdown table with header, separator, and at least one row."
        )
        return

    expected_headers = ["Task", "Owner", "Due Date", "Status / Notes"]
    parsed_header = [cell.strip() for cell in table_lines[0].strip("|").split("|")]
    if parsed_header != expected_headers:
        errors.append(
            f"Action Items table headers must be {expected_headers}, got {parsed_header}."
        )
        return

    for idx, row in enumerate(table_lines[2:], start=1):
        cells = [cell.strip() for cell in row.strip("|").split("|")]
        if len(cells) != 4:
            errors.append(
                f"Action Items row {idx} must have 4 columns, got {len(cells)}: {row!r}"
            )
            continue
        for col_name, cell in zip(expected_headers, cells):
            if not cell:
                errors.append(
                    f"Action Items row {idx} has empty '{col_name}' cell (use '[Unassigned]' or '[TBD]' when unknown)."
                )


def validate_handoff_text(text: str) -> ValidationResult:
    """Validate handoff Markdown content and return a ValidationResult."""
    errors: list[str] = []
    if not text.strip():
        return ValidationResult(errors=["Document is empty."])

    cleaned = _strip_code_spans(text)
    for pattern in TEMPLATE_PLACEHOLDER_PATTERNS:
        if pattern.search(cleaned):
            errors.append(
                "Document contains unreplaced template comments or placeholder markers."
            )
            break

    lines = text.splitlines()
    header_lines, sections = _split_sections(lines)
    _validate_header_and_metadata(header_lines, errors)

    section_names = [name for name, _ in sections]
    if section_names != REQUIRED_SECTIONS:
        errors.append(
            f"Sections must match exact order {REQUIRED_SECTIONS}, got {section_names}."
        )
        return ValidationResult(errors=errors)

    for name, body_lines in sections:
        body_text = "\n".join(body_lines).strip()
        if not body_text:
            errors.append(
                f"Section '{name}' is empty (write 'None recorded.' if nothing applies)."
            )
            continue
        if name == "Action Items":
            _validate_action_items_body(body_lines, errors)

    return ValidationResult(errors=errors)


def validate_file(path: Path) -> ValidationResult:
    """Read and validate a handoff Markdown file from disk."""
    if not path.is_file():
        return ValidationResult(errors=[f"File not found: {path}"])
    return validate_handoff_text(path.read_text(encoding="utf-8"))


def main(argv: list[str]) -> int:
    """CLI entrypoint for validating one or more handoff Markdown files."""
    if len(argv) < 2:
        print("Usage: python3 validate_handoff.py <handoff.md> [...]", file=sys.stderr)
        return 2

    all_valid = True
    for raw_path in argv[1:]:
        path = Path(raw_path)
        result = validate_file(path)
        if result.is_valid:
            print(f"PASS: {path}")
        else:
            all_valid = False
            print(f"FAIL: {path}", file=sys.stderr)
            for err in result.errors:
                print(f"  - {err}", file=sys.stderr)

    return 0 if all_valid else 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
