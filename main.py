#!/usr/bin/env python3
"""Your Fridge Writes Your Dating Profile - one-liner for the make.fun bounty.

The fridge sells its owner honestly: expired yogurts kept for company,
2 a.m. rice, and a gas-station tiramisu offered as a first-date plan.
"""
import os
from pathlib import Path

LINE = "Emotionally available-ish: keeps three expired yogurts for company, reheats rice at 2 a.m., and will absolutely split a gas-station tiramisu on a first date."
LIMIT = 200


def emit() -> str:
    assert 1 <= len(LINE) <= LIMIT, len(LINE)
    assert "\n" not in LINE
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    return LINE


if __name__ == "__main__":
    print(emit())
