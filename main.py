#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Bed Gave — make.fun bounty entry.

Writes one line to /output/entry.txt: the bed's own excuse for not
letting its owner get up. Gate: 1 to 280 characters, UTF-8.
"""

import os

LINE = (
    "You can't get up yet: the pillow filed a missing-person report "
    "the last time you left, the blanket has unionized, and I've held your "
    "shape all night like a trophy, so five more minutes and I'll "
    "release you with honours."
)


def main() -> None:
    assert "\n" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 280, f"entry is {len(LINE)} characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
