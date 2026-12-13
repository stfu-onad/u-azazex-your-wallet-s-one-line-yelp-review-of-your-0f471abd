#!/usr/bin/env python3
"""Your Wallet's One-Line Yelp Review of Your Spending.

Writes one line, at most 199 characters, to /output/entry.txt:
a Yelp-style review spoken by the worn-out wallet itself.
"""

LINE = (
    "★☆☆☆☆ He calls it 'treating himself': I hold $4.17, three "
    "subscriptions he hasn't opened since spring, and a 2 a.m. "
    "air fryer — my stitching is the only savings plan here."
)

import os


def main() -> None:
    # Revised: validate the gate (1-199 chars, single line) before writing.
    text = LINE.strip()
    assert 1 <= len(text) <= 199, f"line is {len(text)} chars"
    assert "\n" not in text
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
