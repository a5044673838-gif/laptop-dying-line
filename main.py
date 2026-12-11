#!/usr/bin/env python3
"""laptop-dying-line: the last words of a laptop dying at 1% battery.

Writes exactly one line -- the funniest last thing a laptop says before
it dies -- to entry.txt in the output directory.
"""

import os

LINE = "I was never asleep. I was avoiding your 47 tabs."

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    line = LINE.strip()
    assert 1 <= len(line) <= 120, "line must be 1-120 characters"
    assert "\n" not in line, "line must be a single line"
    assert line == LINE, "line must have no leading/trailing whitespace"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    # Read back and verify: exactly one line, no trailing newline.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    assert written == line, "entry.txt must contain exactly the line"


if __name__ == "__main__":
    main()
