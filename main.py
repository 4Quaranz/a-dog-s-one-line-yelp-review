#!/usr/bin/env python3
"""A Dog's One-Line Yelp Review -- make.fun entry.

One short, funny Yelp review written by a dog about the vet: stars and
all, in one dog's voice, with dog priorities (smells, snacks, doorbells)
driving the verdict and a last line that lands. Writes the single review
line to entry.txt and prints it to stdout.
"""

import os
import sys

REVIEW = (
    "One star: the vet sniffed my butt WITHOUT asking, the lobby had zero "
    "snacks, and the mailman walked past WITHOUT EVEN RINGING the bell -- "
    "I have filed a formal complaint with the manager (me)."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as fh:
        fh.write(REVIEW + "\n")
    print(REVIEW)
    return 0


if __name__ == "__main__":
    sys.exit(main())
