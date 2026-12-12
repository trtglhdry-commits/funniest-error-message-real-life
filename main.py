"""Funniest Error Message for Real Life — one-line entry.

Writes the chosen error message to /output/entry.txt, creating the
output directory first if the harness has not already made it.
"""

import os

ENTRY = (
    "Error 0x0000DEAD: your phone died at 1% while warning you "
    "about low battery for 3 hours straight."
)


def main() -> None:
    # Gate check: 1-180 chars, one sentence of at most 25 words.
    assert 1 <= len(ENTRY) <= 180
    assert len(ENTRY.split()) <= 25
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
