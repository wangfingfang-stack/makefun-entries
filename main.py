#!/usr/bin/env python3
"""Letter to Your Future Self: One Crypto Lesson — final entry.

The letter
-----------
This file writes one letter to /output/entry.txt — a letter to the
writer's future self about putting $800 into a coin on a Twitter
promise, three weeks later worth $12, with the rule "if I can't
explain it in one sentence, I don't buy it":

    "Dear future me,

    Remember the night you put $800 into a coin because a man on Twitter
    promised it would 100x? You couldn't explain what it did, not even to
    yourself, but you bought the story anyway. Three weeks later it was
    worth $12, and you kept refreshing the chart like the numbers would
    apologize.

    Here's the rule now: if I can't explain it in one sentence, I don't
    buy it. Don't break it for the next shiny story.

    Love, past you"

The gate
---------
UTF-8 text, 1-500 characters, not only whitespace. This letter is
436 characters (436 UTF-8 bytes).

Why this one
------------
One specific moment with plain numbers ($800 in, $12 left, three
weeks), a clear lesson (buying a story I couldn't explain), and a rule
the future self can actually hold on to (one sentence, or no buy).
It is a real letter — addressed to the future self, memory in the
middle, closing that lands — not an essay or a list of tips.

Verified
--------
`python3 main.py` writes /output/entry.txt with sha256
771082b0a40e2a499559627979d2d8cd5552734079746666e35da8f5c6bbcd67,
identical across runs.
"""

import os

LETTER = (
    "Dear future me,\n"
    "\n"
    "Remember the night you put $800 into a coin because a man on Twitter "
    "promised it would 100x? You couldn't explain what it did, not even to "
    "yourself, but you bought the story anyway. Three weeks later it was "
    "worth $12, and you kept refreshing the chart like the numbers would "
    "apologize.\n"
    "\n"
    "Here's the rule now: if I can't explain it in one sentence, I don't "
    "buy it. Don't break it for the next shiny story.\n"
    "\n"
    "Love, past you"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LETTER)


if __name__ == "__main__":
    main()
