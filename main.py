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
    "then steps on my paw and says 'move.' That table has never brought "
    "him his smelliest sock when he was sad. I have."
)


def validate(line: str) -> str:
    """Return the entry unchanged, or fail before anything is written."""
    if not 1 <= len(line) <= 199:
        raise ValueError("entry must be one line of 1-199 characters")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must not contain a newline")
    if line != line.strip():
        raise ValueError("entry must not have leading or trailing space")
    return line


def main() -> None:
    entry = validate(LINE)
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(os.path.abspath(output_path))
    os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(entry)


if __name__ == "__main__":
    main()
