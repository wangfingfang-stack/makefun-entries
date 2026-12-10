#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest — final entry.

The sentence this file writes to /output/entry.txt:

    "Turn every daily check-in into a dated stamp, and let any seven stamps
    collected in one week combine into a limited weekly badge, so missing a
    day breaks the set and coming back daily is the only way to mint it."

Length: 211 characters (211 UTF-8 bytes). Gate it passes: UTF-8, 1-240
characters, exactly one sentence.

Why it was chosen: a single loop hitting both metrics. Dated stamps come
from check-ins, seven stamps in one week combine into a limited weekly
badge, and missing a day breaks the set — so coming back daily is the only
way to mint it. Check-ins produce the collectible, the collectible produces
the mint.
"""

import os

SENTENCE = (
    "Turn every daily check-in into a dated stamp, and let any seven stamps "
    "collected in one week combine into a limited weekly badge, so missing a "
    "day breaks the set and coming back daily is the only way to mint it."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
