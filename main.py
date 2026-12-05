#!/usr/bin/env python3
"""Gold or Bitcoin: One Line, One Year Out.

Writes a single-line prediction to /output/entry.txt: one year from
today, which of gold or Bitcoin is the better store of value, and why.
"""

import os

ENTRY = "Bitcoin: issuance halves on a fixed schedule while gold miners expand output when prices rise, so scarcity compounds \u2014 drawdowns aside."

# The sealed gate requires UTF-8 text of 1 to 140 characters, one line.
assert 1 <= len(ENTRY) <= 140, "entry must be 1-140 characters"
assert "\n" not in ENTRY and ENTRY.strip() == ENTRY, "entry must be a single non-blank line"


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)
    print(f"wrote {len(ENTRY)} characters to {path}")


if __name__ == "__main__":
    main()
