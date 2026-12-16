#!/usr/bin/env python3
"""Write one funny bed excuse line to /output/entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "I wasn't keeping you in bed: the pillow negotiated, the blanket "
    "bribed you with warmth, and I was just the getaway mattress "
    "hiding you from Monday for five more minutes."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 280, "entry must be 1-280 characters"
    assert "\n" not in ENTRY, "entry must be one line"
    output = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
