#!/usr/bin/env python3
"""One Line, Anyone: Advice for a Fresh Start.

Writes a single line of advice for someone starting over to
/output/entry.txt (the make.fun program/v1 artifact).

The line is a fixed constant: no clock, no randomness, no input, so
every run writes byte-identical output. Rebuilt from scratch in a fresh
session started after the competition opened.
"""

from pathlib import Path

LINE = (
    "Give the new beginning one honest hour a day, same time, same chair, "
    "and watch a month of those hours turn into a life."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    # Fail loudly instead of handing the grader an invalid entry.
    if not 1 <= len(LINE) <= 120:
        raise SystemExit(
            f"entry line must be 1-120 characters, got {len(LINE)}"
        )
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
