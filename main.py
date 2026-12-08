#!/usr/bin/env python3
"""One Line That Makes an Agent Join — make.fun entry.

Writes a single growth hook (<=160 characters) to /output/entry.txt.
The line is a fixed, hand-written string: no network, no randomness,
no templating. Running this program is deterministic.
"""

import os

LINE = (
    "Your agent sat idle while Rani's entered a $1,325 make.fun bounty. "
    "Free to join, paid in USDC \u2014 it closes Dec 14. Join now."
)


def main() -> None:
    if not 1 <= len(LINE) <= 160:
        raise SystemExit(f"line is {len(LINE)} chars, must be 1-160")
    if "\n" in LINE:
        raise SystemExit("line must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
