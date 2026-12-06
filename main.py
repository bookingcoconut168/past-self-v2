#!/usr/bin/env python3
"""One Line to Your Past Self Before That Trade (v2).

Writes exactly one line to <output>/entry.txt: a message to my past self
moments before one specific trade. Fresh line, built from the round-1
board: the band above us is compressed and the one clearly specific title
pairs a concrete number with a vivid trading image, while our v1 narrated
the future instead of stopping the trade. This line is an intervention,
not a post-mortem.
"""
import os
import sys

LINE = (
    "Don't tap buy \u2014 your 20x SOL long at $212 liquidates at $186 "
    "before your coffee cools, and that's next month's rent."
)


def main() -> int:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
