#!/usr/bin/env python3
"""One Emoji for the Market Today — 6 December 2026.

Market today: BTC ~$43,300, down 9.6% in 24 hours, in a waterfall
from $59,636 (1 Dec close) to an intraday low of $40,703. Every dip
buyer who tried to catch the bounce got cut, and leveraged longs
were liquidated. The joke: today the market is a falling knife.

The single emoji for today is the kitchen knife: catching a falling
knife. It is the sharpest read of this specific day — not just "down",
but down in a way that punishes anyone who reaches for it.

Standard library only. Deterministic. No network access.
Writes exactly one emoji, no other characters, no trailing newline,
to $MAKEFUN_OUTPUT_DIR/entry.txt (fallback /output).
"""

import os

EMOJI = "\U0001F52A"  # 🔪 KITCHEN KNIFE — catching a falling knife


def main() -> None:
    # Exactly one emoji: a single Unicode code point, nothing else.
    assert len(EMOJI) == 1, "entry must be exactly one emoji"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    # newline="" and no trailing newline: the file is the emoji alone.
    with open(entry_path, "w", encoding="utf-8", newline="") as f:
        f.write(EMOJI)


if __name__ == "__main__":
    main()
