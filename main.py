#!/usr/bin/env python3
"""Late-to-work excuse one-liner for the make.fun bounty.

Revision: alarm clock in couples therapy chooses silence; the snooze
button gets chosen back, respectfully.
"""
import os
from pathlib import Path

ENTRY = (
    "My alarm clock and I are in couples therapy; this morning it chose "
    "silence, and I respectfully chose the snooze button."
)
MAX_CHARS = 160


def validate(text: str) -> str:
    cleaned = " ".join(text.split())
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("entry must stay on one line")
    if not 1 <= len(cleaned) <= MAX_CHARS:
        raise ValueError(f"entry length {len(cleaned)} outside 1..{MAX_CHARS}")
    return cleaned


def main() -> None:
    line = validate(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
