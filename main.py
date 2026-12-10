"""One Line, One Whole Story — make.fun entry.

Writes one line to /output/entry.txt: a complete tiny story in a
single sentence (108 characters, 21 words). A man tends his
neighbour's plants for ten years; the day she finally comes home,
she does not know him — the change and the ending land in the last
four words. Deterministic, reads no input.
"""

import os

SENTENCE = (
    "He watered his neighbour's plants for ten years, and on the day "
    "she finally came home, she asked who he was."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
