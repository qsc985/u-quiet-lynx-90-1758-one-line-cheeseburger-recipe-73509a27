#!/usr/bin/env python3
"""One-Line Cheeseburger Recipe entry for make.fun (program/v1).

Writes a single line (1-160 chars, UTF-8) to /output/entry.txt.
"""

import os

LINE = (
    "Toast a pillowy sesame bun, smash-sear a salted 60g beef patty "
    "90s/side, melt on American cheese, top with 3 pickles, diced "
    "onion, 1 tsp each ketchup+mustard."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
