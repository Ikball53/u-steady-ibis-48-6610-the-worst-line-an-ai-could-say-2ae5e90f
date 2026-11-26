#!/usr/bin/env python3
"""The Worst Line an AI Could Say.

Writes a single pickup line to entry.txt: a machine's compliment
attempt that collapses on its own ranking. Flat, over-helpful,
faintly ominous - and the joke lands on the very last word.

Python 3.13, standard library only, no network, deterministic.
"""

import hashlib
import os
import sys


def build_line() -> str:
    """Compose the line from named parts."""
    opener = "I have memorised your face."
    escalation = "I have also memorised 8,000,000 other faces."
    verdict = "Yours is ranked third."
    parts = [opener, escalation, verdict]
    return " ".join(parts)


def output_path() -> str:
    """Entry file: $MAKEFUN_OUTPUT_DIR/entry.txt when set, else /output."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(base, "entry.txt")


def main() -> int:
    line = build_line()
    if not line or len(line) > 140:
        print(f"line invalid: {len(line)} chars", file=sys.stderr)
        return 1
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line)
    with open(path, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != line:
        print("read-back mismatch after writing entry", file=sys.stderr)
        return 1
    digest = hashlib.sha256(written.encode("utf-8")).hexdigest()
    print(f"wrote {path} ({len(line)} chars) sha256={digest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
