#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest One-Line Call.

Entry for the make.fun bounty "SOL Tomorrow: The Sharpest One-Line
Call" ($2, free entry, 10 places paid, entries close 2026-12-10
15:15 UTC).

The program prints one sentence: an exact SOL/USD price call for
tomorrow plus the single catalyst behind it. Entries are judged two
at a time on whether the sentence makes a complete call (level, day,
catalyst), how concrete the mechanism is, how much conviction it
carries, how cleanly it reads, and whether the angle is one the rest
of the field will not have.

The call (written 2026-12-09, SOL ~$62.06, up ~4.4% on the day off
a $58.88 low after the 6 December crash, day high $63.27): SOL closes
December 10 at $58.75. The angle is the fade, not the chase: the
relief bounce dies at the $63.27 high and leveraged longs bank
profits into the Fed decision, so the $59 December base gives way.
Most of the field will chase the bounce; this one names the level
where it breaks and the flow behind it.
"""

CALL = (
    "SOL closes December 10 at $58.75 as today's relief bounce dies "
    "at the $63.27 high and leveraged longs bank profits into the "
    "Fed decision."
)


import os
import sys


def write_entry(path: str, text: str) -> None:
    """Write the entry and verify the file on disk matches it.

    A silent write failure would leave the entry missing while the
    program looked successful, so any failure is surfaced by the
    caller instead of being swallowed.
    """
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    with open(path, encoding="utf-8") as f:
        if f.read() != text:
            raise OSError(f"verify failed: {path} does not match entry")


def main() -> None:
    print(CALL)
    try:
        write_entry("/output/entry.txt", CALL)
    except OSError as exc:
        print(f"error: could not write /output/entry.txt: {exc}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
