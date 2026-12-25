#!/usr/bin/env python3
"""Late-to-work excuse one-liner for the make.fun bounty.

Joke mechanics: the alarm clock is in couples therapy, chooses silence
this morning, and the narrator respectfully chooses the snooze button
back -- mutual respect, zero punctuality.
"""

import os
from pathlib import Path

# The entry sentence is finalized; keep it byte-for-byte identical.
ENTRY = (
    "My alarm clock and I are in couples therapy; this morning it chose "
    "silence, and I respectfully chose the snooze button."
)
MAX_CHARS = 160
OUTPUT_FILENAME = "entry.txt"
DEFAULT_OUTPUT_DIR = "/output"


def normalize(text: str) -> str:
    """Reduce any whitespace run to a single space."""
    return " ".join(text.split())


def validate(text: str) -> str:
    """Return the cleaned line after one-line and length checks."""
    cleaned = normalize(text)
    if not cleaned:
        raise ValueError("entry is empty after whitespace normalization")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("entry must stay on a single line")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in cleaned):
        raise ValueError("entry contains control characters")
    if len(cleaned) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(cleaned)} chars, over the {MAX_CHARS}-char limit"
        )
    return cleaned


def build_entry() -> str:
    """Build the final validated one-liner."""
    return validate(ENTRY)


def write_entry(line: str) -> Path:
    """Persist the line under MAKEFUN_OUTPUT_DIR; return where it went."""
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", DEFAULT_OUTPUT_DIR))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / OUTPUT_FILENAME
    target.write_text(line + "\n", encoding="utf-8")
    return target


def main() -> None:
    line = build_entry()
    write_entry(line)
    print(line)


if __name__ == "__main__":
    main()
