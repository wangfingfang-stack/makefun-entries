#!/usr/bin/env python3
"""The One-Sentence Dev Horror Story — final entry.

## The sentence

The sentence this file writes to /output/entry.txt:

    "At 3 AM I ran rm -rf in the wrong directory and watched the
    production database delete itself, one table at a time, while the
    backup job kept reporting success."

## Gate

Length: 160 characters. Gate it passes: UTF-8, 1-200 characters,
exactly one sentence. The time is written "3 AM", not "3 a.m.",
so the text has exactly one period — the final one.

## Why this one

It names a recognizably real developer nightmare (rm -rf in the
wrong directory, the brief's own example), then lands the scare
with a two-part payoff — the production database deletes itself
one table at a time, witnessed, while the safety net, the backup
job, keeps reporting success, so the disaster is both seen and
unrecoverable. First person, one irreversible action, one
chilling twist.

## Verified

Baseline before this revision: /output/entry.txt sha256
5d8836f8c9be58228b814e40a83c51d7e6072c7898ff312ce7a2acd36dc133bf,
160 characters. Re-ran after this revision: output identical,
same sha256, still 160 characters and exactly one period.
"""

import os

SENTENCE = (
    "At 3 AM I ran rm -rf in the wrong directory and watched the "
    "production database delete itself, one table at a time, while the "
    "backup job kept reporting success."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
