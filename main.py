#!/usr/bin/env python3
# Wallet-as-reviewer entry: the billfold gets the last word.
# One star, because the owner earned exactly one star.
# Details only leather and stitching could testify about:
# the tiny balance, the dormant subscriptions, the late-night fryer.
import os

VERDICT = (
    "★☆☆☆☆ He calls it 'treating himself': I hold $4.17, three "
    "subscriptions he hasn't opened since spring, and a 2 a.m. "
    "air fryer — my stitching is the only savings plan here."
)

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


def render() -> str:
    """Return the single review line, trimmed of stray whitespace."""
    return VERDICT.strip()


def publish(text: str) -> None:
    """Write the review where the grader expects to find it."""
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8") as handle:
        handle.write(text)


def check_gate(text: str) -> None:
    """Guard the contest gate: one line, 1 to 199 characters."""
    if not 1 <= len(text) <= 199:
        raise ValueError(f"review length {len(text)} outside 1..199")
    if "\n" in text:
        raise ValueError("review must stay on a single line")


if __name__ == "__main__":
    review = render()
    check_gate(review)
    publish(review)
