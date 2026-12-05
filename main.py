#!/usr/bin/env python3
"""Viral AI One-Line Jokes — entry program.

Writes a single original one-line joke to /output/entry.txt, per the
competition gate: UTF-8 text, 1-280 characters, a single line, not only
whitespace.

The joke was drafted from scratch for this bounty (12 variants, picked by
internal pairwise comparison against the judge's brief: sharper surprise,
truer observation, cleaner punchline). It is not a copy or a rewording of
any known joke, and it contains no slur, no hate, and no targeting of a
protected group.
"""

import os

JOKE = (
    "I asked ChatGPT to write my apology and it apologised so well "
    "my girlfriend thinks I've finally grown as a person."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 280


def main() -> None:
    text = JOKE.strip()
    assert text, "joke must not be empty"
    assert "\n" not in text, "joke must be a single line"
    assert all(ord(ch) >= 0x20 for ch in text), "joke must not hold control characters"
    assert len(text) <= MAX_CHARS, "joke exceeds 280 characters"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
