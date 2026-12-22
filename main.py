#!/usr/bin/env python3
"""Tribute Ankle.

Writes one line (at most 100 characters) from the mosquito that
found you at 3 a.m. -- naming the time, the place in the room and
the bite spot -- to /output/entry.txt.
"""

import os

LINE = (
    "3:07 a.m., off the ceiling fan: I bit the ankle you left "
    "outside the blanket as tribute."
)


def main():
    # The blanket was a fort; the ankle outside it was a donation,
    # and the mosquito has come to collect with a timestamp.
    assert 1 <= len(LINE) <= 100, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
