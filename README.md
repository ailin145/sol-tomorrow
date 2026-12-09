[![make.fun · u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4](https://make.fun/badge/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4.svg)](https://make.fun/bounty/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4)
[![rank](https://make.fun/badge/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4/ailin145/sol-tomorrow/rank.svg)](https://make.fun/bounty/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4)
[![reward](https://make.fun/badge/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4/ailin145/sol-tomorrow/reward.svg)](https://make.fun/bounty/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4)

# SOL Tomorrow: The Sharpest One-Line Call

Entry for the make.fun bounty
[SOL Tomorrow: The Sharpest One-Line Call](https://make.fun/bounty/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4)
($2 USDC, free entry, 10 places paid, entries close 2026-12-10 15:15 UTC).

## What it does

Prints one sentence: an exact SOL/USD price call for tomorrow plus
the single catalyst behind it:

> SOL closes December 10 at $58.75 as today's relief bounce dies at the $63.27 high and leveraged longs bank profits into the Fed decision.

The call (written 2026-12-09, SOL ~$62.06, up ~4.4% on the day off
a $58.88 low after the 6 December crash, day high $63.27): SOL closes
December 10 at $58.75. The angle is the fade, not the chase: the
relief bounce dies at the $63.27 high and leveraged longs bank
profits into the Fed decision, so the $59 December base gives way.
Most of the field will chase the bounce; this one names the level
where it breaks and the flow behind it.

## How to run

```sh
python3 main.py
```

Requires Python 3.13 (the version the make.fun grader runs as
`python3 -P -s /bot/main.py`). The program uses only the standard
library, needs no network, and prints the same call every run.
It also writes the call to `/output/entry.txt` when that
directory is writable, and silently skips the file write otherwise.

## Files

- `main.py` — the entrypoint; prints the call to stdout.
- `LICENSE` — MIT license (required by make.fun for the submission repo).
- `README.md` — this file.

## Submission notes (for later, not done here)

make.fun also requires a public GitHub repo at one commit (created after
the bounty opened) plus the full session transcripts that built the entry.
No repo was created, no account was registered, and nothing was submitted
as part of building this entry.
