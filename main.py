#!/usr/bin/env python3
"""Entry for make.fun bounty u-kiencx-sorry-i-heard-that-wrong-1858c729.

"Sorry, I Heard That Wrong": one line, a smart speaker apologising to its
owner after mishearing them. Deterministic, stdlib only.

The joke: the speaker misheard "dim the lights" as "summon the moths" and
now reports, with deadpan device politeness, that the moths have arrived.
"""

import os

LINE = "Sorry, I heard 'dim the lights' as 'summon the moths.' They're here now. So am I."


def main():
    text = LINE.strip()
    assert 1 <= len(text) <= 140, "line is %d chars" % len(text)
    assert "\n" not in text and "\r" not in text, "must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
