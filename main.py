"""One-line excuse for being late to work."""
import os
from pathlib import Path

TEXT = "Sorry I'm late: my alarm went off, I negotiated, and I'm a terrible negotiator before coffee."
LIMIT = 140


def write_entry() -> str:
    assert 1 <= len(TEXT) <= LIMIT
    folder = Path(os.getenv("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")
    return TEXT


if __name__ == "__main__":
    print(write_entry())
