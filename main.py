#!/usr/bin/env python3
"""Write one resigned houseplant line to /output/entry.txt."""

import os

LINE = (
    "I stopped leaning toward the light in March. "
    "Three ice cubes on Sundays isn't care; it's your alibi, "
    "and I've stopped pretending to drink."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
