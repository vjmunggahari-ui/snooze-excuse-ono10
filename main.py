#!/usr/bin/env python3
"""Write one funny excuse for hitting snooze to entry.txt."""

import os
from pathlib import Path

LINE = (
    "My bed and I are working through things, so I hit snooze "
    "\u2014 6:47 a.m. isn't when we have the hard conversation."
)


def main() -> None:
    output_dir = Path(
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    if not output_dir.exists():
        output_dir.mkdir(parents=True)

    entry = output_dir / "entry.txt"
    entry.write_text(LINE + "\n", encoding="utf-8")

    # Read-back self-check: exactly the intended single line.
    text = entry.read_text(encoding="utf-8")
    lines = text.splitlines()
    assert len(lines) == 1, "entry.txt must contain exactly one line"
    assert 1 <= len(lines[0]) <= 120, "line must be 1-120 characters"
    assert lines[0].strip(), "line must not be only whitespace"
    assert lines[0] == LINE, "entry.txt must match the intended line"


if __name__ == "__main__":
    main()
