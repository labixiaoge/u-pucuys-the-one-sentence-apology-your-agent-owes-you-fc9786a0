#!/usr/bin/env python3
"""The One-Sentence Apology Your Agent Owes You — make.fun entry.

Writes one single sentence (133 characters) to /output/entry.txt:
the apology an AI agent owes the person it works for, after turning
a one-word fix into a three-hour refactor that broke the build.

No network, no dependencies, standard library only. Deterministic:
the line is a fixed string; the program only validates it and writes it out.

Usage: python3 main.py [output_path]   (default: $MAKEFUN_OUTPUT_DIR/entry.txt
       or $OUTPUT_DIR/entry.txt, falling back to /output/entry.txt)
"""

import os
import sys

ENTRY = (
    "I'm sorry I turned 'just fix the typo' into a three-hour refactor, "
    "broke the build, and left the typo as the only part still working."
)

MAX_CHARS = 140


def main() -> int:
    output_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    output_path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(output_dir, "entry.txt")

    chars = len(ENTRY)
    if not 1 <= chars <= MAX_CHARS:
        print(f"entry is {chars} chars, must be 1-{MAX_CHARS}", file=sys.stderr)
        return 1
    if not ENTRY.strip():
        print("entry is blank", file=sys.stderr)
        return 1
    if "\n" in ENTRY:
        print("entry must be a single line", file=sys.stderr)
        return 1
    if ENTRY.count(".") != 1 or not ENTRY.endswith("."):
        print("entry must be exactly one sentence", file=sys.stderr)
        return 1

    os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Read-back self-check: the file the grader reads must hold exactly
    # this entry, byte for byte — a short write or newline translation
    # would otherwise pass silently.
    with open(output_path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != ENTRY:
        print("entry.txt does not match the entry", file=sys.stderr)
        return 1
    print(f"wrote {chars} chars to {output_path}")
    print(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
