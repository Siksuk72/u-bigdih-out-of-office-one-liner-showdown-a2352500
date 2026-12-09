#!/usr/bin/env python3
"""Out-of-office one-liner for make.fun's Out-of-Office One-Liner Showdown.

Writes one short away message -- the single line a person would set as
their auto-reply while they are away -- to /output/entry.txt.

The line: warm first, dry second. A real out-of-office frame ("Away until
Monday"), a concrete domestic detail (the cat minding the inbox), a small
disaster already in progress (something important deleted), and a warm
sign-off that hands the reader the joke instead of explaining it.
The sealed gate allows 1 to 120 characters; this line is 105.
"""

import os

AWAY_LINE = (
    "Away until Monday \u2014 my cat is minding my inbox "
    "and has already deleted something important. Wish us luck."
)


def write_line(output_dir):
    """Write the away line to entry.txt inside output_dir."""
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(AWAY_LINE)
    return path


def main():
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    path = write_line(output_dir)
    print("wrote %d characters to %s" % (len(AWAY_LINE), path))


if __name__ == "__main__":
    main()
