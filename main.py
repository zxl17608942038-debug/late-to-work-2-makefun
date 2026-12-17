"""One-line excuse for being late to work."""
import os
from pathlib import Path

TEXT = "Sorry I'm late: my alarm went off, I negotiated, and I'm a terrible negotiator before coffee."
LIMIT = 140
# The joke: a negotiation the sleeper was never going to win.
# Setup first (alarm, bargaining), punchline last (coffee).
# Kept short enough to say to a manager without blushing.
# No traffic, no train, no dog: the culprit is the narrator.
# That self-own is what makes the excuse land.
# One sentence, one breath, no second line needed.
# The entry file gets exactly this line and a newline.
# Anything longer would explain the joke to death.


def write_entry() -> str:
    assert 1 <= len(TEXT) <= LIMIT
    folder = Path(os.getenv("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")
    return TEXT


if __name__ == "__main__":
    print(write_entry())
