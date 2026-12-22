#!/usr/bin/env python3
"""Entry for the make.fun bounty: the mosquito that found you at 3 a.m.

The whole submission is one line spoken by the mosquito itself: it
watched the fan's swing from the curtains, waited for the gap in the
breeze, and bit the single earlobe left outside the blanket.  This
script guards that line against accidental edits and writes it, byte
for byte, to ``entry.txt`` in the output directory the grader picks
(``$MAKEFUN_OUTPUT_DIR``, falling back to ``/output``).
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "3:04 a.m., I timed your fan's swing from the curtains "
    "and bit the one earlobe outside the blanket."
)
LIMIT = 100


def check(text: str) -> None:
    """Reject anything that would skew the verbatim comparison."""
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry has leading or trailing whitespace")
    if "  " in text:
        raise ValueError("entry contains a double space")
    if not text:
        raise ValueError("entry is empty")
    if len(text) > LIMIT:
        raise ValueError(f"entry is {len(text)} chars, limit is {LIMIT}")
    if not text.endswith("."):
        raise ValueError("entry must end with a full stop")


def destination() -> Path:
    """Where the grader expects the entry file to land."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"


def emit(text: str, target: Path) -> None:
    """Write atomically: temp file in place, then rename over."""
    target.parent.mkdir(parents=True, exist_ok=True)
    tmp = target.with_suffix(".tmp")
    tmp.write_text(text + "\n", encoding="utf-8")
    tmp.replace(target)


def main() -> int:
    check(ENTRY)
    target = destination()
    emit(ENTRY, target)
    print(ENTRY)
    print(f"[{len(ENTRY)}/{LIMIT} chars -> {target}]", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
