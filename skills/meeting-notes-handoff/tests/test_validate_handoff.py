"""Unit tests for the meeting-notes-handoff validator."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

SKILL_DIR = Path(__file__).resolve().parent.parent
SCRIPTS_DIR = SKILL_DIR / "scripts"
sys.path.insert(0, str(SCRIPTS_DIR))

from validate_handoff import validate_file, validate_handoff_text  # noqa: E402


class TestValidateHandoff(unittest.TestCase):
    """Verify valid handoff fixtures pass and malformed ones fail with clear errors."""

    def test_all_expected_case_outputs_pass(self) -> None:
        cases_dir = SKILL_DIR / "tests" / "cases"
        expected_files = sorted(cases_dir.glob("*/expected-output.md"))
        self.assertGreaterEqual(len(expected_files), 3)

        for expected_file in expected_files:
            with self.subTest(case=expected_file.parent.name):
                result = validate_file(expected_file)
                self.assertTrue(
                    result.is_valid,
                    msg=f"{expected_file} failed validation: {result.errors}",
                )

    def test_template_with_placeholders_is_rejected(self) -> None:
        template_path = SKILL_DIR / "assets" / "handoff-template.md"
        result = validate_file(template_path)
        self.assertFalse(result.is_valid)
        self.assertTrue(
            any("placeholder" in err.lower() for err in result.errors),
            msg=f"Expected placeholder error, got: {result.errors}",
        )

    def test_none_recorded_action_items_is_valid(self) -> None:
        doc = """# Meeting Handoff: Quick Check-in

- **Date:** [Not specified]
- **Participants:** Alex, Sam
- **Source Context:** Brief alignment chat with no follow-up tasks.

## Key Decisions
None recorded.

## Action Items
None recorded.

## Blockers & Risks
None recorded.

## Open Questions & Deferred Topics
None recorded.
"""
        result = validate_handoff_text(doc)
        self.assertTrue(result.is_valid, msg=f"Unexpected errors: {result.errors}")

    def test_empty_table_cell_fails(self) -> None:
        doc = """# Meeting Handoff: Sprint Sync

- **Date:** 2026-06-01
- **Participants:** Alex
- **Source Context:** Quick sprint sync.

## Key Decisions
None recorded.

## Action Items
| Task | Owner | Due Date | Status / Notes |
| --- | --- | --- | --- |
| Ship release notes |  | Friday | New |

## Blockers & Risks
None recorded.

## Open Questions & Deferred Topics
None recorded.
"""
        result = validate_handoff_text(doc)
        self.assertFalse(result.is_valid)
        self.assertTrue(any("Owner" in err for err in result.errors))

    def test_out_of_order_sections_fail(self) -> None:
        doc = """# Meeting Handoff: Sprint Sync

- **Date:** 2026-06-01
- **Participants:** Alex
- **Source Context:** Quick sprint sync.

## Action Items
None recorded.

## Key Decisions
None recorded.

## Blockers & Risks
None recorded.

## Open Questions & Deferred Topics
None recorded.
"""
        result = validate_handoff_text(doc)
        self.assertFalse(result.is_valid)
        self.assertTrue(any("exact order" in err for err in result.errors))


if __name__ == "__main__":
    unittest.main()
