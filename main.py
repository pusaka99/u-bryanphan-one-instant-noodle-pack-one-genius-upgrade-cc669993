#!/usr/bin/env python3
"""One Instant Noodle Pack, One Genius Upgrade.

Entry program for make.fun competition
u-bryanphan-one-instant-noodle-pack-one-genius-upgrade-cc669993.

Writes a single plain-text sentence (1-180 characters) to
/output/entry.txt: the single best real-world upgrade that turns
one packet of instant noodles into a restaurant-grade bowl.
"""

import os

MAX_CHARS = 180
MIN_CHARS = 1

SENTENCE = (
    "Drop a jammy six-minute egg into the steaming bowl and let its "
    "golden yolk melt through the noodles, turning the cheap packet "
    "silky, rich, and restaurant-worthy."
)


def main():
    text = SENTENCE.strip()
    if not text or text.isspace():
        raise ValueError("entry must not be empty or whitespace only")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry length {len(text)} outside 1-180")
    text.encode("utf-8")
    if text != text.strip() or "\n" in text:
        raise ValueError("entry must be a single line with no edge whitespace")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
