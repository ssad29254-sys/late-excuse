#!/usr/bin/env python3
"""Print one technically true excuse for being late (<=180 characters)."""

import os

# Candidates considered:
# 1. "Sorry I'm late: I left on time, but Earth rotated me 1,000 miles in the wrong direction and I had to commute back."
# 2. "I arrived exactly when I meant to; unfortunately, I meant to be here yesterday."
# 3. "Sorry, my alarm worked perfectly: it woke me in time to decide I needed five more minutes."
# Candidate 3 wins: the claim is literally solid, the excuse is genuine,
# and every word earns its place.
LINE = (
    "Sorry, my alarm worked perfectly: it woke me in time "
    "to decide I needed five more minutes."
)


def main() -> None:
    assert len(LINE) <= 180, len(LINE)
    print(LINE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
        for name in ("output.txt", "result.txt", "line.txt"):
            with open(os.path.join(output_dir, name), "w", encoding="utf-8") as f:
                f.write(LINE + "\n")


if __name__ == "__main__":
    main()
