#!/usr/bin/env python3
"""One-line entry: write the funniest excuse for being late to work to entry.txt."""
import os
import sys

EXCUSE = "Sorry I'm late: the barista yelled 'Hope!' and I waited for Hope."

MAX_CHARS = 140


def main() -> int:
    line = EXCUSE.strip()
    if not line or len(line) > MAX_CHARS:
        print(f"line invalid: {len(line)} chars (gate is 1..{MAX_CHARS})", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")
    with open(path, encoding="utf-8") as fh:
        written = fh.read().strip()
    if written != line:
        print("entry.txt did not read back as written", file=sys.stderr)
        return 1
    print(f"entry.txt written: {len(written)} chars")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
