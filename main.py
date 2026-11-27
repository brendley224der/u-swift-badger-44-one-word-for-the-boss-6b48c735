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


def _validate(word: str) -> None:
    """The gate only accepts 1-30 characters, a single word, not blank."""
    if not (1 <= len(word) <= 30):
        raise ValueError("entry word must be 1-30 characters")
    if len(word.split()) != 1 or word.strip() != word:
        raise ValueError("entry must be exactly one word")


def main() -> int:
    _validate(WORD)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    tmp_path = path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(WORD)
    os.replace(tmp_path, path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
