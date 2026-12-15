#!/usr/bin/env python3
"""Write one technically true excuse for being late (<=180 characters).

Why it works: the alarm is not blamed for failing -- it succeeded.
The delay came from a conscious choice made after waking on time,
so every clause is literally true while still sounding like an excuse.
The program prints the line and writes it to /output/entry.txt,
which is the file the scorer reads.
"""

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
