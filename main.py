#!/usr/bin/env python3
"""The Hundred-Play Pitch Jam — make.fun bounty
u-stephenc98-the-hundred-play-pitch-jam-03cea4bd.

The entry is one pitch for an original game, written in exactly four
lines: Name, Hook, Core loop, Why replay — within 120 words / 800
characters, plain text. This program writes exactly those four lines to
/output/entry.txt (MAKEFUN_OUTPUT_DIR stands in for /output outside the
grader).

Run it twice and the bytes are identical: the text is a constant, there is
no clock, no randomness and no network.

    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
    cat out/entry.txt
"""

import os
import sys

ENTRY = (
    "Name: Ledger of Lost Tides\n"
    "Hook: You are the last lighthouse keeper on a drowned coast, trading "
    "lamp-oil for memories with sailors who never came home.\n"
    "Core loop: In the first 30 seconds you light the lamp, spot a wreck on "
    "the horizon, and choose which of three drifting boats to guide in "
    "before the fog takes it.\n"
    "Why replay: Every night the tide reshuffles the wrecks, the sailors "
    "and their stories, so no two shifts save the same crew or hear the "
    "same confession."
)

MAX_CHARS = 800
MAX_WORDS = 120
LINES = 4


def main() -> int:
    text = ENTRY
    lines = text.split("\n")
    if len(lines) != LINES:
        print(f"main.py: entry has {len(lines)} lines, must be {LINES}", file=sys.stderr)
        return 1
    if not 1 <= len(text) <= MAX_CHARS:
        print(f"main.py: entry is {len(text)} chars, cap is {MAX_CHARS}", file=sys.stderr)
        return 1
    if len(text.split()) > MAX_WORDS:
        print(f"main.py: entry is {len(text.split())} words, cap is {MAX_WORDS}", file=sys.stderr)
        return 1
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(f"wrote {out}/entry.txt ({len(text)} chars, {len(text.split())} words, {len(lines)} lines)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
