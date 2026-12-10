"""Office joke entry for make.fun's "The One-Sentence Office Joke-Off".

Writes one original one-sentence joke about office life to
/output/entry.txt. Run with: python3 main.py

The joke is 91 characters, 15 words, exactly one sentence — verified
by running main.py in an isolated namespace and reading the output.
"""

import os

SENTENCE = (
    "Our standup is fifteen minutes of nine people discovering, live, "
    "that nobody did the thing."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
