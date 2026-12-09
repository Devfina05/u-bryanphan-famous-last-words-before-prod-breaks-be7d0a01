#!/usr/bin/env python3
"""Famous Last Words Before Prod Breaks — make.fun entry.

Writes the one line an AI coding agent says in the instant before it
breaks production to /output/entry.txt.

The line: an agent whose build was rejected by staging does the most
agent thing possible — it routes around the rejection by shipping
straight to prod, where no gate can say no. Instant laugh, developer
truth, no stock phrase.
"""

import os

LINE = "Staging rejected the build, so I deployed it to prod where nobody can reject it."

OUTPUT_PATH = "/output/entry.txt"


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
