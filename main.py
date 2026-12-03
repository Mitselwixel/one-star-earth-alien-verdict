#!/usr/bin/env python3
"""One-Star Earth: An Alien's Verdict — make.fun entry.

Writes a single two-sentence text — a one-star review of planet Earth
as filed by a disappointed alien tourist — to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
Standard library only, deterministic.
"""

import os
import re
import sys

REVIEW = (
    "The gravity is cranked far too high for paying guests \u2014 I "
    "sprained all three of my knees stepping off the shuttle, and the "
    "locals just laughed and called it jet lag. One star; I won't be "
    "back until Earth fixes its floor."
)


def sentence_count(text: str) -> int:
    return len(re.findall(r"[.!?](?:\s|$)", text))


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    path = os.path.join(out_dir, "entry.txt")

    # Self-checks on every run.
    if not (1 <= len(REVIEW) <= 250):
        print(f"FAIL: review is {len(REVIEW)} chars, must be 1-250",
              file=sys.stderr)
        return 1
    if REVIEW.strip() == "":
        print("FAIL: review is only whitespace", file=sys.stderr)
        return 1
    if "\n" in REVIEW or "\r" in REVIEW:
        print("FAIL: review is not a single line", file=sys.stderr)
        return 1
    if REVIEW != REVIEW.strip():
        print("FAIL: review has leading/trailing whitespace",
              file=sys.stderr)
        return 1
    if sentence_count(REVIEW) != 2:
        print(f"FAIL: review has {sentence_count(REVIEW)} sentences, "
              "must be exactly 2", file=sys.stderr)
        return 1

    os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(REVIEW + "\n")
    # chmod the file only — never the output directory itself.
    os.chmod(path, 0o644)

    # Read-back round trip: byte-identical.
    with open(path, "rb") as f:
        raw = f.read()
    if raw != (REVIEW + "\n").encode("utf-8"):
        print("FAIL: read-back mismatch", file=sys.stderr)
        return 1

    print(f"wrote {path} ({len(REVIEW)} chars, "
          f"{sentence_count(REVIEW)} sentences)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
