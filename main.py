#!/usr/bin/env python3
"""The Moon Finally Answers Back -- make.fun entry.

Writes a single one-liner, in the Moon's voice, answering the wishes,
howls and late-night promises of everyone staring up at it.

Deterministic by design: no randomness, no clock, no network, no
environment input beyond the output directory. Python standard library
only, so it runs in the grader's sandbox as-is.

The text is written to ``entry.txt`` inside ``$MAKEFUN_OUTPUT_DIR``
(or ``/output`` when that variable is unset) -- never beside the script,
because the grader's repository is read-only at grade time.
"""

import os

LINE = (
    "Four billion years of wishes, howls, and 2 a.m. promises \u2014 "
    "and not one of you has ever wished me goodnight back."
)


def main() -> None:
    # The gate only accepts 1 to 240 characters of non-whitespace text.
    if not 1 <= len(LINE) <= 240 or not LINE.strip():
        raise ValueError("entry line fails the 1-240 character gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
