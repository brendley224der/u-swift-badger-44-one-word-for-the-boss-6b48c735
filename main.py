#!/usr/bin/env python3
"""One Word for the Boss — writes a single word describing the boss.

The word: Bossplainer.

A bossplainer is the boss who explains everything — especially the things
you already know, at length, in a meeting that could have been an email.
One word, no caption, no explanation: it lands on its own.

Pure standard library, fully deterministic: the same word every run.
The grader runs this program in a sandbox where /output is mounted;
MAKEFUN_OUTPUT_DIR lets the same code be tested locally.
"""

import os
import sys

WORD = "Bossplainer"


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(WORD)
    return 0


if __name__ == "__main__":
    sys.exit(main())
