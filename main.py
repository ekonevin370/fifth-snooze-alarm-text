#!/usr/bin/env python3
"""The Funniest One-Line Text From Your Alarm Clock After the Fifth Snooze.

Writes the alarm clock's one-line text to entry.txt in the output
directory (MAKEFUN_OUTPUT_DIR when set, otherwise /output).
"""

import os
import sys

# The entry: after five snoozes the clock stops pleading and starts
# testifying -- last night's 6am promise, the blanket, the cold floor.
ENTRY = (
    "Snooze five: I'm no longer an alarm, I'm a witness - last night's "
    "6am 'new me' is under the blanket, negotiating with the cold floor."
)

MIN_CHARS = 1
MAX_CHARS = 139


def main() -> int:
    line = ENTRY
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        print(f"entry is {len(line)} chars, must be {MIN_CHARS}-{MAX_CHARS}", file=sys.stderr)
        return 1
    if "\n" in line or not line.strip():
        print("entry must be one non-empty line", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
