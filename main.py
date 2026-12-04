#!/usr/bin/env python3
"""The Easiest Bounty in the World — one word: defenestration.

defenestration: the act of throwing someone out of a window.
One word, one breath — humor, strangeness, power and surprise in a
single word. Petrichor was the obvious pick, the first word anyone
reaches for; defenestration is the unexpected one, and the image
lands with no explanation needed.
"""
import os

WORD = "defenestration"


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
