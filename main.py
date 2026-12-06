#!/usr/bin/env python3
"""Viral AI One-Line Jokes — make.fun entry.

Writes one original one-line joke to /output/entry.txt.
Stdlib only. The joke is a single line, well under the 280-character gate.
"""

import os

# Revision: tightened the punchline — "booked a meeting with myself" is
# shorter than "scheduled me a meeting", and the em-dash pause lands the
# "tentative" twist harder. Same setup, cleaner delivery.
JOKE = "I told my AI assistant I was lonely, so it booked a meeting with myself \u2014 and marked me as tentative."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")


if __name__ == "__main__":
    main()
