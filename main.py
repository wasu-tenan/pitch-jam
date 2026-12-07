#!/usr/bin/env python3
"""The Hundred-Play Pitch Jam entry.

Writes one four-line game pitch to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR, or --output). Stdlib only, deterministic:
the same bytes on every run.
"""

import argparse
import os
import sys

ENTRY = """Secondhand Stars
You run a pawn shop for retired constellations, buying used stars from tired gods and hanging them where they'll shine again.
A customer slaps a dim star on your counter; you have thirty seconds to read its faded story, polish it bright, and pin it where the sky pays best for that shape.
Every night brings new gods, new star quirks, and a sky that never repeats, and each star you place stays in your sky forever, so a hundred nights builds a heaven only you could have made.
"""


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Write the Hundred-Play Pitch Jam entry."
    )
    parser.add_argument("--output", default=None,
                        help="Output file path (default: $MAKEFUN_OUTPUT_DIR/entry.txt)")
    args = parser.parse_args(argv)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = args.output or os.path.join(out_dir, "entry.txt")
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
