#!/usr/bin/env python3
"""Write the Indonesian recipe entry to /output/entry.txt.

Reads entry.txt beside this script, validates the competition gate
(1-1000 characters, not only whitespace), and writes it plus a trailing
newline to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
"""
import os
import sys
from pathlib import Path

MAX_CHARS = 1000


def main() -> int:
    source = Path(__file__).parent / "entry.txt"
    if not source.is_file():
        print(f"error: {source} not found", file=sys.stderr)
        return 1
    text = source.read_text(encoding="utf-8").rstrip("\n")
    if not text.strip():
        print("error: entry is empty or only whitespace", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("error: entry must be exactly one line", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(f"error: entry is {len(text)} characters (limit {MAX_CHARS})",
              file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")
    print(f"wrote entry.txt ({len(text)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
