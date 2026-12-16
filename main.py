#!/usr/bin/env python3
"""The Printer's Defence — one line, in the printer's own voice.

Writes a single sentence to /output/entry.txt (or $OUTPUT_PATH when set,
which makes local testing easy without touching /output).
"""

import os
import sys
from pathlib import Path

LINE = (
    "I am not jammed, I am stalling for you: five minutes to the "
    "deadline and page twelve still says 'insert impressive chart here'."
)


def validate(line: str) -> None:
    """Self-checks required by the bounty rules."""
    if not line.strip():
        raise ValueError("entry must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(line)}")
    # Raises UnicodeEncodeError if the line is not encodable as UTF-8.
    line.encode("utf-8")


def main() -> int:
    validate(LINE)
    output_path = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LINE + "\n", encoding="utf-8")
    print(f"Wrote {len(LINE)} characters to {output_path}")
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
