#!/usr/bin/env python3
"""Roast the Smart Fridge — one-line entry.

Writes a single-line roast to /output/entry.txt, as the competition kit
requires. The gate checks the file is UTF-8 text of 1 to 160 characters,
not only whitespace, so the entry is asserted against those bounds and
written with no trailing newline. Standard library only.
"""

import os

ENTRY = (
    "My smart fridge knows exactly when the milk expires but still greets "
    "me at 2 a.m. like a bouncer who watched me eat the whole cake yesterday."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, f"entry is {len(ENTRY)} characters"
    assert ENTRY.strip() == ENTRY, "entry must not have surrounding whitespace"
    assert "\n" not in ENTRY, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
