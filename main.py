#!/usr/bin/env python3
"""Sell Sunscreen to a Vampire — make.fun entry.

Writes the one-line pitch to /output/entry.txt.
Deterministic, Python 3 stdlib only.
"""

import os
import sys

ENTRY_LINE = (
    "Vampires: our SPF 100 turns the sun from your mortal enemy "
    "into a mild inconvenience \u2014 buy a bottle and finally make "
    "it to brunch before midnight."
)

MAX_CHARS = 199


def validate(line: str) -> None:
    """Validate the entry line against the competition gate."""
    if not line:
        raise ValueError("entry line is empty")
    if line != line.strip():
        raise ValueError("entry line has leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry line is {len(line)} characters, over the {MAX_CHARS} limit"
        )
    if not line.strip():
        raise ValueError("entry line is only whitespace")


def main() -> int:
    validate(ENTRY_LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY_LINE + "\n")
    print(f"wrote /output/entry.txt ({len(ENTRY_LINE)} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
