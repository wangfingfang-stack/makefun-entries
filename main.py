#!/usr/bin/env python3
"""Your Mom's Most Repeated Line — final entry (revised).

The line this file writes to /output/entry.txt, exactly as the program
holds it in LINE below:

    "出门把秋裤穿上，我说了八百遍了，冻感冒了别回来找我哭。"

    "Put on your thermal leggings before you go out, I have told you
    eight hundred times, don't come crying to me when you catch a cold."

Length: 27 characters. Gate it passes: UTF-8, 1-200 characters, one
line, not whitespace-only.

Why it was chosen: one exact recurring moment and one exact detail.
The moment is the doorway on a cold morning, every winter, as you
leave the house — the sentence a Chinese mom repeats most often, word
for word the way she says it. The detail is 秋裤, the thermal leggings
every Chinese kid is nagged about all winter: no generic mom line can
match it, and no mom anywhere else says it. The whole mom fits in one
breath: the command (put on your thermal leggings), the count (I have
told you eight hundred times), and the empty threat she never means
(don't come crying to me when you catch a cold). It is written in the
language the mom actually says it in, as the brief allows.
"""

import os

LINE = "出门把秋裤穿上，我说了八百遍了，冻感冒了别回来找我哭。"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
