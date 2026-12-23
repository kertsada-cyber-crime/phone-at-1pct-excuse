#!/usr/bin/env python3
"""One-line entry: Phone at 1% — The Funniest Excuse (make.fun).

Writes exactly one line -- no trailing newline -- to /output/entry.txt
(or $OUTPUT_PATH, or the first command-line argument).
"""

import os
import sys

ENTRY = "I'm at 1% and I'll make you a deal: plug me in now and I'll pretend I didn't see those 3 a.m. searches. Deal?"

EXPECTED_LEN = 109


def main(argv):
    # Gate: the bounty requires exactly one line, 1-140 characters.
    # The length check below also pins the exact 109-character entry
    # so any accidental edit to ENTRY fails loudly instead of
    # silently submitting a different line.
    if len(ENTRY) != EXPECTED_LEN:
        print(
            "error: entry is %d characters, expected exactly %d "
            "(gate: 1-140 characters, single line)" % (len(ENTRY), EXPECTED_LEN),
            file=sys.stderr,
        )
        return 1
    if "\n" in ENTRY or "\r" in ENTRY:
        print("error: entry must be a single line (no newline characters)", file=sys.stderr)
        return 1
    if not ENTRY.strip():
        print("error: entry is empty or whitespace only", file=sys.stderr)
        return 1
    out_path = argv[1] if len(argv) > 1 else os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(os.path.abspath(out_path))
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
