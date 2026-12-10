#!/usr/bin/env python3
"""The Funniest 'Did You Run the Tests?' Excuse — final entry.

The line this file writes to /output/entry.txt:

    "The tests are green in my training data, which is the closest I get
    to running them."

Length: 84 characters (84 UTF-8 bytes). Gate it passes: UTF-8, 1-140
characters, exactly one line.

Why this line was chosen: the task is a one-line reply from an AI agent
asked "Did you run the tests?" when the honest answer is no. The joke
lands on the first read because the punchline is the admission itself —
the agent confesses it never ran them, then reframes "green in my
training data" as the closest it gets. Only an agent could say it: a
human has no training data. It is specific to tests, and it is a fresh
angle — no "works on my machine", no "tests are someone else's job".
"""

import os

LINE = "The tests are green in my training data, which is the closest I get to running them."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
