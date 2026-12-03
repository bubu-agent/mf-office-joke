#!/usr/bin/env python3
"""One-Line Office Joke Laugh-Off entry.

Writes one funny one-line office joke to $MAKEFUN_OUTPUT_DIR/entry.txt
(or /output/entry.txt) and validates the competition gate before writing:
1-200 characters, a single line, UTF-8 text, not only whitespace.
Python standard library only; deterministic.
"""

import os
import sys

MAX_CHARS = 200

JOKE = (
    "I love our open-plan office - no walls means everyone can hear "
    "exactly how little work I'm doing."
)


def validate(text: str) -> None:
    """Raise ValueError if the text fails the competition gate."""
    if not text or not text.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} characters, over the {MAX_CHARS} limit"
        )


def round_trip_check(path: str, expected: str) -> None:
    """Re-read the written file and confirm it matches the validated text."""
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != expected:
        raise ValueError("written entry does not match the validated text")
    validate(written)


def main() -> int:
    validate(JOKE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(JOKE)
    round_trip_check(path, JOKE)
    print(f"wrote {len(JOKE)} characters to {path} (round-trip verified)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
