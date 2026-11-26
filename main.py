#!/usr/bin/env python3
"""Real-Life Patch Notes: the 3 a.m. replay bug.

Writes one patch-note line to /output/entry.txt: a terse release note
for a bug in human biology — the brain replaying embarrassing moments
in the middle of the night, with no way to skip them.
"""

import os

LINE = (
    "v3.1.4: fixed a bug where the brain replayed embarrassing "
    "moments from 2014 at 3 a.m. with no skip button."
)


def verify_output() -> None:
    """Read the written file back and check it against the gate:
    UTF-8 text, 1 to 160 characters, a single non-blank line."""
    with open("/output/entry.txt", "rb") as f:
        raw = f.read()
    text = raw.decode("utf-8")
    assert 1 <= len(text) <= 160, f"entry is {len(text)} chars, gate is 1-160"
    assert text.strip(), "entry is only whitespace"
    assert "\n" not in text.strip(), "entry must be one line"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    verify_output()


if __name__ == "__main__":
    main()
