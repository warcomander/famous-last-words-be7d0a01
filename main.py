#!/usr/bin/env python3
"""Write the one-line entry for the Famous Last Words bounty.

The program is intentionally boring on purpose: it takes a single fixed
sentence, checks that it fits the competition's length gate, and writes it
byte-for-byte to ``entry.txt`` inside the output directory. No randomness,
no network, no arguments — the same input always produces the same file.
"""

import os
import sys

# The line itself: a confident sentence spoken right before prod breaks.
LINE = "I tested the migration on a copy of prod. The copy was prod. Deploying now."

MIN_LENGTH = 1
MAX_LENGTH = 140


def output_directory():
    """Resolve where entry.txt goes, honouring the harness variable.

    Falls back to /output when the variable is unset or empty, so running
    the program by hand without any environment still works.
    """
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return chosen


def main():
    line = LINE
    if not (MIN_LENGTH <= len(line) <= MAX_LENGTH):
        sys.stderr.write(
            "entry line must be %d-%d chars, got %d\n"
            % (MIN_LENGTH, MAX_LENGTH, len(line))
        )
        return 1
    if not line.strip():
        sys.stderr.write("entry line must not be blank\n")
        return 1
    target_dir = output_directory()
    os.makedirs(target_dir, exist_ok=True)
    target = os.path.join(target_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
