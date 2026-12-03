#!/usr/bin/env python3
"""Entry for make.fun: Adulthood, Reviewed in One Sentence.

Writes our one-sentence review of adulthood to /output/entry.txt.
Standard library only, fully deterministic: the same single sentence
is produced on every run, with no randomness or I/O beyond the output
file itself.
"""

import os

ENTRY = (
    "★☆☆☆☆ Adulthood: costs a fortune, breaks constantly, and the "
    "instruction manual is just other confused adults guessing."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
