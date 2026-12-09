"""ETH Tomorrow: Sharpest Price Call Wins.

Writes one committed ETH call for tomorrow to /output/entry.txt
(or to the path in ENTRY_OUTPUT when set).
Pure standard library, deterministic: the same call every run.
"""

import os
from pathlib import Path

# Reference anchor: ETH ~$1,422 (Binance ETH/USDT, 9 Dec 2026 ~04:07 UTC);
# 24h range $1,402.65-$1,467.20, previous close $1,439.95, 8 Dec close
# $1,453.42, down ~1.3% on the day and ~13% over 7 days. Catalyst: the Fed
# decision on 9 Dec 2026, with a 25bp hike widely expected and hawkish
# guidance the risk-off trigger. Invalidation $1,470 sits above today's high
# ($1,467.20) and above the 8 Dec close ($1,453.42): a close above it means
# the market reclaimed the range and the down call is wrong. Target $1,350
# sits below today's low.
ANCHOR = 1422
TARGET = 1350
INVALIDATION = 1470
CALL = (
    "Tomorrow ETH falls from ~$1,422 toward $1,350 as the Fed's widely "
    "expected 25bp hike lands with hawkish guidance that drains risk "
    "appetite. The call is dead if ETH closes above $1,470."
)


def main() -> None:
    # The gate allows 1 to 240 characters of UTF-8 text; fail loudly
    # rather than submitting a call the scorer would refuse.
    if not 1 <= len(CALL) <= 240:
        raise ValueError(f"call is {len(CALL)} chars, must be 1-240")
    # Direction, catalyst and invalidation must stay consistent: a down call
    # needs its target below the anchor and its invalidation above it, so the
    # stated level genuinely proves the call wrong if it is reached.
    if not TARGET < ANCHOR < INVALIDATION:
        raise ValueError(
            f"inconsistent call: target {TARGET}, anchor {ANCHOR}, "
            f"invalidation {INVALIDATION}"
        )
    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(CALL + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
