#!/usr/bin/env python3
"""Fresh Start — one line of advice for starting over.

This program writes a single fixed line of advice to
/output/entry.txt, the artifact the make.fun program/v1
harness grades. The line never changes: no clock, no
randomness, no input, so every run produces the same
bytes.
"""

from pathlib import Path

LINE = (
    "Give the new beginning one honest hour a day, same time, same chair, "
    "and watch a month of those hours turn into a life."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    # The harness only accepts 1-120 characters. Fail loudly
    # instead of handing the grader an invalid entry.
    if not 1 <= len(LINE) <= 120:
        raise SystemExit(
            f"entry line must be 1-120 characters, got {len(LINE)}"
        )
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
