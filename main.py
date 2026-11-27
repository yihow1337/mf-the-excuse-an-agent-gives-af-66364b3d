#!/usr/bin/env python3
"""Write this entry's one-line excuse to the competition output directory.

The line lives in entry.txt beside this script, so the text has exactly one
source of truth. Every run writes the same bytes.
"""

import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.txt"

MAX_CHARS = 200


def load_line() -> str:
    """Return the entry as one line: no surrounding whitespace, no newline."""
    return SOURCE.read_text(encoding="utf-8").strip()


def check(line: str) -> None:
    """Re-check the published gate: 1-200 UTF-8 characters, not blank, one line."""
    if not line:
        sys.exit("entry is empty or white space only")
    if len(line) > MAX_CHARS:
        sys.exit(f"entry is {len(line)} characters, over the {MAX_CHARS} limit")
    if any(c in line for c in "\r\n"):
        sys.exit("entry must be a single line")


def output_dir() -> Path:
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main() -> None:
    line = load_line()
    check(line)

    payload = line.encode("utf-8")
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_bytes(payload)

    print(line)
    print(f"[{len(line)} characters, {len(payload)} bytes]", file=sys.stderr)


if __name__ == "__main__":
    main()
