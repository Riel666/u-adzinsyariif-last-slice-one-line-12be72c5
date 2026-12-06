#!/usr/bin/env python3
"""Write one original one-line joke in the voice of the last slice of pizza
nobody took, to /output/entry.txt.

The line is "The Replaced Slice": Day three in the box: my crust's gone
soggy, the fridge light's my only fan, and the guy who ordered me just
ordered another pizza. 131 characters, inside the competition gate of 1-140
characters, plain UTF-8 text, single line, no trailing newline. Python 3,
standard library only, no network.
"""

import os

ENTRY = """Day three in the box: my crust's gone soggy, the fridge light's my only fan, and the guy who ordered me just ordered another pizza."""

# The entry line, byte for byte: no trailing newline, nothing added or cut.


def main():
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    assert ENTRY == ENTRY.strip()
    assert "\n" not in ENTRY

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
