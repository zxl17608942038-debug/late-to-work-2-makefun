#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Being Late to Work - one-liner for the make.fun bounty.

Alarm clock in couples therapy, choosing silence; the snooze button gets chosen back.
"""
import os
from pathlib import Path

LINE = 'My alarm clock and I are in couples therapy; this morning it chose silence, and I respectfully chose the snooze button.'
LIMIT = 160


def emit() -> str:
    assert 1 <= len(LINE) <= LIMIT, len(LINE)
    assert "\n" not in LINE
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    return LINE


if __name__ == "__main__":
    print(emit())
