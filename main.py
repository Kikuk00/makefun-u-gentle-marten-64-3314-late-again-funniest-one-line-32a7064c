#!/usr/bin/env python3
"""Late Again: Funniest One-Line Excuse.

Writes one original, single-line excuse for being late to work to the
absolute path /output/entry.txt. Standard library only, deterministic:
the same bytes on every run.
"""

import os

# Fresh, original one-liner: a smart appliance holding its owner hostage
# over a software update — a straight-faced excuse no boss has heard yet.
EXCUSE = (
    "My smart fridge updated overnight and locked me in the kitchen "
    "until I accepted its new terms of service."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
