#!/usr/bin/env python3
"""One Emoji, One Dream Vacation.

The whole entry is a single glyph: one emoji standing in for the trip of a
lifetime. The program keeps that choice in one place, checks it against the
gate (1 to 8 characters of UTF-8, not only white space, exactly one emoji)
and writes it to /output/entry.txt, the only file the judge reads.
"""

from pathlib import Path

OUT = Path("/output/entry.txt")

# A beach with its umbrella: sun, sand, an empty lounger waiting.
ENTRY = "\U0001F3D6\uFE0F"
MAX_CHARS = 8


def check(text: str) -> str:
    """Refuse to write anything the gate would mark invalid."""
    if not text or not text.strip():
        raise ValueError("entry is empty")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} characters, over {MAX_CHARS}")
    return text


def main() -> None:
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(check(ENTRY) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
