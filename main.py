#!/usr/bin/env python3
"""One Instant Noodle Pack, One Genius Upgrade.

Entry program for make.fun competition
u-bryanphan-one-instant-noodle-pack-one-genius-upgrade-cc669993.

Writes a single plain-text sentence (1-180 characters) to
/output/entry.txt: the single best real-world upgrade that turns
one packet of instant noodles into a restaurant-grade bowl.
"""

import os

SENTENCE = (
    "Drop a jammy six-minute egg into the steaming bowl and let its "
    "golden yolk melt through the noodles, turning the cheap packet "
    "silky, rich, and restaurant-worthy."
)


def main():
    text = SENTENCE.strip()
    if not text or text.isspace():
        raise ValueError("entry must not be empty or whitespace only")
    if not 1 <= len(text) <= 180:
        raise ValueError(f"entry length {len(text)} outside 1-180")
    text.encode("utf-8")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
