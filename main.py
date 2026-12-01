#!/usr/bin/env python3
"""The Funniest Gym Excuse — entry 2.

Writes one line, the funniest excuse for skipping the gym today, to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output). Deterministic: the same
line every run, no network, no randomness, no other writes.
"""

import os
import sys

LINE = "My workout buddy cancelled, and I can't be expected to suffer alone: that's not fitness, that's a hostage situation."


def main() -> int:
    text = LINE
    if not text or not text.strip():
        print("error: entry text is empty", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("error: entry text must be a single line", file=sys.stderr)
        return 1
    if len(text) > 200:
        print(f"error: entry text is {len(text)} characters, over the 200 limit", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    # Read back and confirm the file on disk is exactly the line we meant.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != text:
        print("error: read-back mismatch in entry.txt", file=sys.stderr)
        return 1
    print(f"wrote {len(text)} characters to {path} (read-back verified)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
