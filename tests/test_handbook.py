"""Offline unit tests for conda-handbook."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent


def test_readme_contains_required_sections_and_commands() -> None:
    text = (ROOT / "README.md").read_text(encoding="utf-8")
    cmds = re.findall(r"`(conda [^`]+)`", text)
    assert len(cmds) >= 15
    assert "## Technical Architecture & Specialist Reference" in text
    assert "## When NOT to Use" in text
    assert "## Maintainer" in text
