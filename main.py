#!/usr/bin/env python3
"""Finished On Time, In My Head.

Writes one single-line excuse for a missed deadline to
/output/entry.txt, where the make.fun grader reads it.
The line is 1 to 200 characters, on a single line.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

LINE = (
    "Sorry it's late \u2014 I finished it on time in my head on Friday, "
    "then spent the whole weekend hunting for the version of me who "
    "actually typed it."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE and LINE.strip()
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
