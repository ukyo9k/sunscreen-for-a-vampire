#!/usr/bin/env python3
"""Sell Sunscreen to a Vampire — one-line sales pitch.

Writes a single polished line to /output/entry.txt. The line is the
whole entry: it must stay between 1 and 199 characters, sit on one
line, and carry no leading or trailing whitespace.
"""

import os
import sys

LINE = (
    "Vampires: our SPF 100 turns the sun from your mortal enemy into "
    "a mild inconvenience — buy a bottle and finally make it to brunch "
    "before midnight."
)

OUTPUT_PATH = "/output/entry.txt"


def validate(line):
    """Check the entry line against the competition's rules.

    Returns a list of problems; empty means the line is acceptable.
    """
    problems = []
    if not line:
        problems.append("line is empty")
    if len(line) > 199:
        problems.append(
            "line is %d characters, over the 199-character limit" % len(line)
        )
    if "\n" in line or "\r" in line:
        problems.append("line must be a single line")
    if line != line.strip():
        problems.append("line has leading or trailing whitespace")
    return problems


def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    check_only = "--check" in args
    if check_only:
        args.remove("--check")
    if args:
        print("error: unknown argument(s): %s" % " ".join(args), file=sys.stderr)
        print("usage: main.py [--check]", file=sys.stderr)
        return 2

    problems = validate(LINE)
    if problems:
        for problem in problems:
            print("error: %s" % problem, file=sys.stderr)
        return 1

    if check_only:
        print("ok: line is valid (%d chars)" % len(LINE))
        return 0

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")

    print("wrote %s (%d chars)" % (OUTPUT_PATH, len(LINE)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
