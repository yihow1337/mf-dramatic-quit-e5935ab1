#!/usr/bin/env python3
"""Emit the competition artifact: one dramatic one-line resignation.

The line itself lives in entry.txt beside this script, keeping the text and
the program that emits it cleanly separated. We read that one line and write
it verbatim to <output>/entry.txt, where <output> is $MAKEFUN_OUTPUT_DIR if
set, otherwise /output. Any stray surrounding whitespace/newline is trimmed
so the judged artifact is exactly the single line and nothing else.

Deterministic by construction: no clock, randomness, or network — the same
bytes are written on every run.
"""

import os

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.txt")


def resignation_line():
    with open(SOURCE, "r", encoding="utf-8") as fh:
        return fh.read().strip()


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main():
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(resignation_line())


if __name__ == "__main__":
    main()
