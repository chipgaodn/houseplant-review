#!/usr/bin/env python3
"""Houseplant's one-line review of its caretaker.

Writes exactly one line (101 characters) to /output/entry.txt.
Deterministic: no input, no randomness, no network.
"""

import os

LINE = "I gave you three years of oxygen. You gave me a north-facing window and a funeral's worth of neglect."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
