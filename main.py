#!/usr/bin/env python3
"""The GPS Has No Idea Where You Are — writes one original GPS one-liner.

A single line of dialogue in the voice of a GPS unit speaking to a driver
who is completely lost, written to /output/entry.txt.

SPDX-License-Identifier: MIT
"""

import os
import sys

JOKE = "In 200 metres, turn left at the cow \u2014 I have no idea which cow either, but commit to it."

# Gate guard: the entry must be 1-200 UTF-8 characters, not only whitespace,
# and a single spoken line (no line break inside the joke itself).
assert 1 <= len(JOKE) <= 200, "joke must be 1-200 characters"
assert JOKE.strip(), "joke must not be only whitespace"
assert "\n" not in JOKE and "\r" not in JOKE, "joke must be a single line"

# Why this line: it opens with the GPS's own phrasing ("In 200 metres, turn
# left"), admits the device is just as lost as the driver, and stays cheerful
# and confident anyway -- the situation itself is the joke, no "recalculating"
# cliche and no setup the reader has to work out first.


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(JOKE + "\n")
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
