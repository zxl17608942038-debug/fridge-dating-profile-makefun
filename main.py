#!/usr/bin/env python3
"""Your Fridge Writes Your Dating Profile - one-liner for the make.fun bounty.

The fridge sells its owner honestly: expired yogurts kept for company,
2 a.m. rice, and a gas-station tiramisu offered as a first-date plan.

Construction: a dating-profile cliche ("emotionally available") is
undercut by the hedge "-ish", then proven with three concrete fridge
details in escalating order -- loneliness (yogurts kept for company),
routine (2 a.m. rice), and romance on a budget (gas-station tiramisu
split on a first date). The fridge is the only honest witness.
"""
import os
from pathlib import Path

LINE = "Emotionally available-ish: keeps three expired yogurts for company, reheats rice at 2 a.m., and will absolutely split a gas-station tiramisu on a first date."
LIMIT = 200


def validate(line: str) -> str:
    """Guard the contest format: one line, no padding, within limit."""
    if not line:
        raise ValueError("entry line is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if line != line.strip():
        raise ValueError("entry must not have leading/trailing spaces")
    if len(line) > LIMIT:
        raise ValueError(f"entry is {len(line)} chars, limit is {LIMIT}")
    return line


def emit() -> str:
    validate(LINE)
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    return LINE


if __name__ == "__main__":
    print(emit())
