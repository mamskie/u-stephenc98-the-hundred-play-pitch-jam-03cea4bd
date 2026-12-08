"""Fresh make.fun entry: The Hundred-Play Pitch Jam.

Writes a four-line original game pitch to /output/entry.txt.
Python 3.13, standard library only. Deterministic: no clock, no random,
no network, no input files.
"""

import os
from pathlib import Path

LINES = (
    "Name: Static Hour",
    "Hook: You run the last late-night radio station in a town where every "
    "caller is a ghost who remembers only one song.",
    "Core loop: In the first 30 seconds you answer a call, tune the dial "
    "through the static to find the caller's song, and play it before the "
    "line goes dead.",
    "Why replay: Every night brings a new set of callers, songs and "
    "unfinished goodbyes, so no two shifts play the same requests or end the "
    "same way.",
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text("\n".join(LINES) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
