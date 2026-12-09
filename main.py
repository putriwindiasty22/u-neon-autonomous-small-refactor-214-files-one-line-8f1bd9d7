#!/usr/bin/env python3
"""Write the funniest one-line commit message for a 'small refactor'
that quietly touched 214 files to /output/entry.txt.

The entry must pass the bounty gate: UTF-8 text, 1 to 140 characters,
not only whitespace, and a single line. The program checks that itself
before writing, so a bad line can never be shipped silently.
"""

from pathlib import Path

ENTRY = "refactor: small cleanup, 214 files changed, everything is fine (probably)"


def main():
    text = ENTRY.strip()
    assert text, "entry must not be empty or only whitespace"
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 140, f"entry is {len(text)} chars, must be 1-140"

    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
