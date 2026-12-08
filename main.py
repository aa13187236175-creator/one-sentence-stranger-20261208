#!/usr/bin/env python3
"""Entry for make.fun's "One sentence that makes a stranger smile" bounty.

Somewhere out there a stranger is having an ordinary, slightly grey day.
This script hands them one sentence -- warm, a little playful, the sort
of thing that catches someone off guard in the best way -- and saves it
as ``entry.txt`` in the output folder, inside the competition's limit of
280 characters.
"""

import os
import sys

# The sentence itself: a stranger's laugh, overheard from across the
# room, quietly repairing a day they never knew was broken.
LINE = (
    "Excuse me -- I just wanted you to know your laugh from across the "
    "room fixed a whole bad day I was having, and you didn't even know "
    "you did it."
)


def write_entry(folder: str) -> str:
    """Save LINE to ``entry.txt`` inside *folder* and return its path."""
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    line = LINE.strip()
    if not 1 <= len(line) <= 280:
        sys.exit(f"line is {len(line)} characters; the gate wants 1-280")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    return path


def run() -> None:
    destination = write_entry(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    print(f"{destination}: {LINE} ({len(LINE)} characters)")


if __name__ == "__main__":
    run()
