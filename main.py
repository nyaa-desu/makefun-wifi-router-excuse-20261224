#!/usr/bin/env python3
"""Write one Wi-Fi router excuse to the requested output path."""

import sys
from pathlib import Path

LINE = (
    "You unplug me for 30 seconds whenever I'm 'acting up,' so I dropped "
    "your call mid-sentence. Enjoy your little reset."
)


def validate(line: str) -> str:
    if "\n" in line or "\r" in line:
        raise ValueError("excuse must be exactly one line")
    if not 1 <= len(line) <= 160:
        raise ValueError("excuse must be 1-160 characters")
    if line != line.strip():
        raise ValueError("excuse must not have surrounding whitespace")
    return line


def main(argv: list[str]) -> int:
    output = Path(argv[1]) if len(argv) > 1 else Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(validate(LINE) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
