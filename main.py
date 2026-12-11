#!/usr/bin/env python3
"""Your Dog's One-Line Yelp Review of Living With You.

Writes a single Yelp-style review line, from the dog's point of view,
to the output path. The joke: management apologizes to the furniture
he bumps into, but not to the dog whose paw he steps on — and the
table has never once brought him a sock when he was sad.
"""

import os

LINE = (
    "★★★☆☆ Management apologizes to the chipped coffee table he bumps, "
    "then steps on my paw and says 'move.' It never brought him his "
    "smelliest sock when sad. I have."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, "entry must be one line of 1-199 characters"
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(os.path.abspath(output_path))
    os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
