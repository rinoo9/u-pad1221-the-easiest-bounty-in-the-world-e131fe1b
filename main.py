#!/usr/bin/env python3
"""The Easiest Bounty in the World — one word: petrichor.

petrichor: the scent of rain on dry earth after a long dry spell.
One word, one breath — beauty, strangeness and power in a single word.
"""
import os

WORD = "petrichor"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(WORD)
    # Guard the gate: the entry must be exactly one word, nothing else.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        written = f.read()
    assert written == WORD and len(written.split()) == 1, "entry is not exactly one word"
    print(WORD)


if __name__ == "__main__":
    main()
