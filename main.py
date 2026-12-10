#!/usr/bin/env python3
"""The Printer Excuse Open — final entry.

The line this program writes to /output/entry.txt:

    "It printed page one of forty, then stopped dead, like it was
    waiting for applause."

Length: 82 characters (the earlier header said 83 — that count was
wrong by one; the line was re-counted from the file text). Gate it
passes: UTF-8, 1–160 characters, exactly one line, not whitespace-only.

Why this one: the printer fails at the worst moment — forty pages due,
exactly one printed — and the joke turns on surprise, the printer
acting as if the one page were a performance and it were waiting for
applause. It steers clear of the stock lines the judge brief
downgrades: no paper jam, no toner, no error code. It reads as one
spoken line, in the voice of someone standing at the machine.
"""

import os

LINE = "It printed page one of forty, then stopped dead, like it was waiting for applause."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
