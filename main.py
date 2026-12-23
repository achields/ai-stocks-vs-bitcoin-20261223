#!/usr/bin/env python3
"""AI stocks or Bitcoin, one year out: writes entry.txt.

The gate takes UTF-8 text of 1-180 characters on one line,
and the line must pick a side. This program checks the pick
is present, writes the file, and verifies the read-back.
"""
import os
import sys
from pathlib import Path

LINE = (
    "AI stocks will outperform Bitcoin over the next 12 months: "
    "one sells the shovels for the gold rush and books the "
    "earnings; the other just waits for a richer prospector."
)
LIMIT = 180


def validate(text: str) -> None:
    if not 1 <= len(text) <= LIMIT:
        raise SystemExit(f"{len(text)} chars; gate allows 1-{LIMIT}")
    if "\n" in text or not text.strip():
        raise SystemExit("entry must be one non-empty line")
    if "AI stocks" not in text or "Bitcoin" not in text:
        raise SystemExit("line must name both sides of the bet")
    if "://" in text:
        raise SystemExit("no links")


def main() -> int:
    validate(LINE)
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "output"))
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    data = (LINE + "\n").encode("utf-8")
    target.write_bytes(data)
    assert target.read_bytes() == data
    print(f"{len(LINE)}/{LIMIT} chars, {len(data)} bytes -> {target}")
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
