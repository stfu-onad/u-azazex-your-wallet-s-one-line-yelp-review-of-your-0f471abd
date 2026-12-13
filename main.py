#!/usr/bin/env python3
"""Your Wallet's One-Line Yelp Review of Your Spending.

Writes one line, at most 199 characters, to /output/entry.txt:
a Yelp-style review spoken by the worn-out wallet itself, rating
the owner who keeps emptying it.
"""

# Revised: kept the star glyphs up front for Yelp energy and made
# every detail something only the wallet would know (the loyalty
# cards it is folded around, the tap, the receipts it literally
# holds), landing on the receipts turn.
LINE = (
    "★☆☆☆☆ He folds me around 14 expired loyalty cards, taps me "
    "for a $9 oat latte at 6:40am, then calls the $212 concert "
    "ticket 'an investment in memories' — I hold the receipts, "
    "literally."
)

import os


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 199, f"line is {len(text)} chars"
    assert "\n" not in text
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
