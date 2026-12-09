#!/usr/bin/env python3
"""A Dog's One-Line Yelp Review.

Writes one line (<=200 chars) to /output/entry.txt: a corgi's Yelp review
of the doorbell, stars included. Pure stdlib; deterministic.
"""

import os

MAX_CHARS = 200

ENTRY = (
    "The Doorbell: 5 stars. Rings, I bark, black patch by my left eye on "
    "alert; the human opens the door and a box arrives smelling of "
    "cardboard and glory. Best show in the house."
)


def main():
    assert 1 <= len(ENTRY) <= MAX_CHARS, f"entry must be 1-{MAX_CHARS} chars"
    assert "\n" not in ENTRY, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
