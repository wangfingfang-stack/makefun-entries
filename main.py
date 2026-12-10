#!/usr/bin/env python3
"""Your Session Has Expired: The One-Line Version That Hurts.

The line this file writes to /output/entry.txt:

    "Your session expired — your cart, your progress, and your patience,
    all gone in a single refresh."

Length: 97 characters (99 UTF-8 bytes), 17 words, exactly one line.
Verified by running this file in an isolated mount namespace and
re-counting the written file. Gate it passes: UTF-8 text, 1-199
characters, not only whitespace.

Why it was chosen: it stacks three real losses — the cart, the progress,
and, last and least recoverable, the user's patience — then lands the
punch on "a single refresh", the smallest possible cause for the largest
possible loss. The setup never telegraphs the sting, and the final words
are the ones that hurt: anyone who has watched a login screen eat real
work recognises the wince.
"""

import os

MESSAGE = (
    "Your session expired \u2014 your cart, your progress, and your "
    "patience, all gone in a single refresh."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(MESSAGE)


if __name__ == "__main__":
    main()
