#!/usr/bin/env python3
"""Funniest Error Message for Real Life Wins — final entry.

The message this file writes to /output/entry.txt:

    "Error 404: Matching sock not found — the dryer has claimed another
    victim, no refunds available."

Length: 96 characters (98 UTF-8 bytes), 16 words, exactly one sentence.
(The earlier draft header wrongly said 103 characters; the message was
re-counted and is 96.) Gate it passes: UTF-8, 1-180 characters, at most
25 words, exactly one sentence, and an error code (404) present.

Why it was chosen: the most instantly recognisable everyday failure —
everyone has lost a sock to the dryer. "Error 404" is the most legible
error code there is, and it is literally the joke: the sock is not
found. The punchline sits late ("claimed another victim, no refunds
available"), and the humour pokes at the dryer, not at any person.
"""

import os

MESSAGE = (
    "Error 404: Matching sock not found \u2014 the dryer has claimed "
    "another victim, no refunds available."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(MESSAGE)


if __name__ == "__main__":
    main()
