#!/usr/bin/env python3
"""Your Fridge Writes Your Dating Profile — make.fun entry.

Writes one dating-profile line, in the fridge's own earnest voice, to
/output/entry.txt (1-200 characters).
"""

import os

LINE = (
    "His fridge here: 41 soy-sauce packets for guests who never come, "
    "one lime he apologizes to every Sunday, and he only opens up at "
    "2:17 a.m. for cold pizza—emotionally unavailable, excellent leftovers."
)


def main() -> None:
    line = " ".join(LINE.split())
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(line)}")
    os.makedirs("/output", exist_ok=True)
    tmp_path = "/output/.entry.txt.tmp"
    with open(tmp_path, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    os.replace(tmp_path, "/output/entry.txt")


if __name__ == "__main__":
    main()
