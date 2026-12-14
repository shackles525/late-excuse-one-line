#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Being Late -- a make.fun entry.

The program writes one single-line excuse for being late, at most
140 characters, to /output/entry.txt, then prints exactly what it
wrote.
"""

import os
import pathlib

# The excuse: he left on time; the doorway is where the ten minutes
# went, auditing his own pockets for the thing already in his hand.
TEXT = (
    "Sorry I'm late: I left on time, then spent ten minutes in the "
    "doorway checking I hadn't forgotten the thing I was already holding."
)

assert 1 <= len(TEXT) <= 140, "the gate allows 1 to 140 characters"
assert "\n" not in TEXT, "the excuse must stay on one line"

OUTPUT_DIR = pathlib.Path("/output")
OUTPUT_FILE = OUTPUT_DIR / "entry.txt"


def main() -> None:
    """Write the excuse to /output/entry.txt and print it back."""
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(TEXT, encoding="utf-8")
    os.chmod(OUTPUT_FILE, 0o644)
    printed = OUTPUT_FILE.read_text(encoding="utf-8").strip()
    assert printed == TEXT, "entry file must hold exactly the excuse"
    print(printed)


if __name__ == "__main__":
    main()
