#!/usr/bin/env python3
"""Write the warning label to /output/entry.txt.

Deterministic, standard library only, no network, no clock, no randomness.
"""
import os

LINE = (
    "WARNING: Contents will spend an hour picking something to watch, "
    "then fall asleep ten minutes in."
)


def main() -> None:
    # The bounty gate: /output/entry.txt must be one line of plain text,
    # at most 25 words (and 1-159 characters, same gate as the sibling
    # one-line bounties), not only white space. Refuse anything else.
    words = LINE.split()
    if not 1 <= len(words) <= 25:
        raise SystemExit(f"line is {len(words)} words, outside the 1-25 gate")
    if not 1 <= len(LINE) <= 159 or not LINE.strip() or "\n" in LINE:
        raise SystemExit(f"line is {len(LINE)} characters, outside the 1-159 gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    print(f"wrote {len(LINE)} characters, {len(words)} words to {path}")


if __name__ == "__main__":
    main()
