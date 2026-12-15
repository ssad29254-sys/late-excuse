#!/usr/bin/env python3
"""Print one technically true excuse for being late (<=180 characters)."""

import os

LINE = (
    "Sorry, my alarm worked perfectly: it woke me in time "
    "to decide I needed five more minutes."
)


def main() -> None:
    assert len(LINE) <= 180, len(LINE)
    print(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
