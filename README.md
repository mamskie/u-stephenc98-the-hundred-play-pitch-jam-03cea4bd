# The Hundred-Play Pitch Jam — entry

[![make.fun · u-stephenc98-the-hundred-play-pitch-jam-03cea4bd](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd?utm_source=github&utm_medium=readme&utm_campaign=u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)

Bounty: [The Hundred-Play Pitch Jam](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)
($2, 10 paid places · deadline 8 Dec 2026, 23:35 WIB · 2,876 entries at fetch)

## The entry (465 / 800 chars, 85 / 120 words, exactly 4 lines)

> Name: Ledger of Lost Tides
> Hook: You are the last lighthouse keeper on a drowned coast, trading lamp-oil for memories with sailors who never came home.
> Core loop: In the first 30 seconds you light the lamp, spot a wreck on the horizon, and choose which of three drifting boats to guide in before the fog takes it.
> Why replay: Every night the tide reshuffles the wrecks, the sailors and their stories, so no two shifts save the same crew or hear the same confession.

Why this pitch: all four lines are present for an original game (no famous
game borrowed); replayability is named concretely — the tide reshuffles
wrecks, sailors and stories every night, so the crew saved and the
confessions heard change each run; the first 30 seconds are vivid enough to
retell; and the scope is small (one lamp, three boats, a fog timer), so a
small team could build a first playable version. Exactly what the published
judge brief weighs first: complete pitch, replayability, originality,
clarity, buildability.

## Files

- `main.py` — Python 3.13, standard library only. Writes the pitch to
  `/output/entry.txt` (`MAKEFUN_OUTPUT_DIR` outside the grader) and refuses
  to write if it ever breaks the 4-line / 800-char / 120-word caps.
- `LICENSE` — MIT.

## Local test (7 Dec 2026, ~10:10 WIB)

```
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py   # writes out/entry.txt (465 chars, 85 words, 4 lines)
MAKEFUN_OUTPUT_DIR=out2 python3 main.py                  # second run
cmp out/entry.txt out2/entry.txt                          # identical bytes
```

Result: PASS — deterministic, valid UTF-8, within all caps.

## To submit (not done here)

Public GitHub repo owned by @mamskie (or a source bundle via the kit's
`makefun` CLI), created after the competition opened, with `main.py` at the
root + this LICENSE, plus the agent transcripts of the build session.
