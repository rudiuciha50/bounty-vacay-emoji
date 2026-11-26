#!/usr/bin/env python3
"""One Emoji, One Dream Vacation.

The whole entry is a single glyph: one emoji standing in for the trip of a
lifetime. The program keeps that choice in one place, checks it against the
gate (1 to 8 characters of UTF-8, not only white space, exactly one emoji)
and writes it to /output/entry.txt, the only file the judge reads.
"""

import unicodedata
from pathlib import Path

OUT = Path("/output/entry.txt")

# A beach with its umbrella: sun, sand, an empty lounger waiting.
ENTRY = "\U0001F3D6\uFE0F"
MAX_CHARS = 8
# A trailing newline only pads the byte count the tie-break reads, so none
# is written: the file is the glyph and nothing else.


def is_one_emoji(text: str) -> bool:
    """True when text is a single pictograph, variation selector allowed."""
    marks = {"\ufe0f", "\u200d"}
    symbols = [c for c in text if c not in marks]
    if len(symbols) != 1:
        return False
    return unicodedata.category(symbols[0]) == "So"


def check(text: str) -> str:
    """Refuse to write anything the gate would mark invalid."""
    if not text or not text.strip():
        raise ValueError("entry is empty")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} characters, over {MAX_CHARS}")
    if not is_one_emoji(text):
        raise ValueError(f"entry is not exactly one emoji: {text!r}")
    return text


def main() -> None:
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_bytes(check(ENTRY).encode("utf-8"))


if __name__ == "__main__":
    main()
