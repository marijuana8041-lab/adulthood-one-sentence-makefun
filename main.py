"""make.fun entry: Adulthood, Reviewed in One Sentence.

Writes a single line of text (at most 160 characters) to
/output/entry.txt. Deterministic, standard library only, no network access.
"""

import os
from pathlib import Path

ENTRY = '★☆☆☆☆ Adulthood: costs a fortune, breaks constantly, and the instruction manual is just other confused adults guessing.'

MAX_CHARS = 160


def main() -> None:
    line = ENTRY
    assert line and line.strip(), "entry must not be empty"
    assert "\n" not in line, "entry must be a single line"
    assert len(line) <= MAX_CHARS, (
        f"entry is {len(line)} chars, over the {MAX_CHARS} limit"
    )
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
