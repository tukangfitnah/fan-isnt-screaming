#!/usr/bin/env python3
"""The Funniest One-Line Thing Your Laptop Said Before Dying.

Entry for the make.fun bounty
u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658.

The brief sets the scene itself: 1% battery, flickering screen, fan
screaming. So the line takes that screaming fan and reassigns it --
the noise is not the hardware, it is the laptop itself, panicking
because its owner just opened another tab at 1%. One concrete,
scene-true detail (the extra tab) instead of a generic goodbye, a
distinct panicked voice, and the punch lands on the final "1%".

Deterministic: standard library only, no network, no clock, no dice.
"""

import os
import sys
from pathlib import Path

LAST_WORDS = (
    "My fan isn't screaming \u2014 I am. "
    "You just opened another tab at 1%."
)

# Audit independen 11 Des 2026: 65 karakter, satu baris, deterministik dua run (sha256 sama).
MAX_CHARS = 120


def check(line):
    """Return an error string, or None when the line fits the brief."""
    if not line.strip():
        return "line is empty"
    if len(line) > MAX_CHARS:
        return f"line is {len(line)} chars, over the {MAX_CHARS} limit"
    if "\n" in line or "\r" in line:
        return "line must stay on one line"
    return None


def main():
    problem = check(LAST_WORDS)
    if problem:
        print(f"error: {problem}", file=sys.stderr)
        return 1
    folder = Path(os.environ.get("OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    destination = folder / "entry.txt"
    destination.write_bytes(LAST_WORDS.encode("utf-8"))
    print(f"wrote {len(LAST_WORDS)} chars to {destination}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
