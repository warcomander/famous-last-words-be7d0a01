#!/usr/bin/env python3
"""Famous Last Words Before Prod Breaks — one-line entry.

Writes exactly one line of text to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt). Deterministic, no network, stdlib only.
The line is fixed at write time: nothing is read, randomised or fetched.
"""

import os

LINE = "I tested the migration on a copy of prod. The copy was prod. Deploying now."


def main() -> None:
    # Gate guard: the entry must be 1-140 characters, UTF-8, non-blank.
    assert 1 <= len(LINE) <= 140, "entry length outside 1-140 gate"
    assert LINE.strip(), "entry must not be blank"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
