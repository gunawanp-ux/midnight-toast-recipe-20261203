#!/usr/bin/env python3
"""The Midnight Toast Recipe Contest — make.fun one-line entry.

Writes the entry line to /output/entry.txt, enforcing the competition gate:
1-600 characters, a single line, not only whitespace. The recipe uses one
slice of bread and four ordinary pantry ingredients: bread, salted butter,
honey and chilli flakes.
"""

import os

LINE = "Midnight Honey-Chilli Toast: toast one thick slice of bread until golden. Spread with salted butter, drizzle with honey, scatter chilli flakes. Sweet heat, crisp edges, soft centre \u2014 eat it standing in the kitchen light at 1 a.m."

MAX_CHARS = 600
MIN_CHARS = 1


def main():
    line = LINE.strip()
    assert len(line) >= MIN_CHARS, "entry must be at least 1 character"
    assert "\n" not in line, "entry must be a single line"
    assert len(line) <= MAX_CHARS, (
        f"entry is {len(line)} characters, over the {MAX_CHARS} limit"
    )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    print(f"Wrote {len(line)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
