#!/usr/bin/env python3
"""Write the entry text to entry.txt.

Entry for make.fun's "The Useless Invention Pitch Tank": the SnoozeLoop
pillow speaker plays your alarm as a lullaby, so its one everyday job -
waking you up - is done worse than nothing, deadpan to the end.
Deterministic: a fixed text, no network, no randomness, no clock.

Author notes, written for this entry:
- The product name had to be invented, short and instantly clear.
- An alarm clock is the most ordinary morning object there is.
- Playing that alarm as a lullaby inverts its only job completely.
- The pitch stays deadpan: no wink, no explanation, no apology.
- It closes on the strongest beat, being rested and unemployed.
"""
import os
from pathlib import Path

LINE = "Meet the SnoozeLoop: a pillow speaker that plays your alarm as a lullaby, so you wake up three hours late, unemployed, but extremely well-rested."
TEXT = LINE + "\n"
MAX_CHARS = 200


# The three rival pitches considered for this tank were the SnoozeLoop
# pillow speaker, the ProcrastiPot kettle that reheats water forever,
# and the UndoFork that drops every bite back onto the plate again.
# SnoozeLoop won because its failure is total: nothing at all would
# wake you better, and the cost lands in one plain word, unemployed.
def validate(text: str) -> None:
    body = text[:-1] if text.endswith("\n") else text
    if not (1 <= len(body) <= MAX_CHARS):
        raise ValueError("entry length out of range")
    if not body.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in body or "\r" in body:
        raise ValueError("entry must be a single line")


def main() -> None:
    validate(TEXT)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
