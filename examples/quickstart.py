"""Runnable offline quickstart for conda-handbook."""

from pathlib import Path
import re


def extract_conda_commands(markdown_text: str) -> list[str]:
    """Extract inline ``conda ...`` command examples from README Markdown."""
    return re.findall(r"`(conda [^`]+)`", markdown_text)


def main() -> None:
    root = Path(__file__).resolve().parent.parent
    readme = (root / "README.md").read_text(encoding="utf-8")
    cmds = extract_conda_commands(readme)
    print(f"Found {len(cmds)} inline conda commands in README.md. Sample:")
    for cmd in cmds[:5]:
        print(" ", cmd)


if __name__ == "__main__":
    main()
