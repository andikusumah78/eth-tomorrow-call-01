"""ETH Tomorrow: Sharpest Price Call Wins.

Writes one committed ETH call for tomorrow to /output/entry.txt
(or to the path in ENTRY_OUTPUT when set).
Pure standard library, deterministic: the same call every run.
"""

import os
from pathlib import Path

# Reference anchor: ETH ~$1,422 (Binance ETH/USDT, 9 Dec 2026 ~04:07 UTC);
# 24h range $1,402.65-$1,467.20, previous close $1,439.95, down ~1.3% on the
# day and ~13% over 7 days. Catalyst: the Fed decision on 9 Dec 2026, with
# a 25bp hike widely expected and hawkish guidance the risk-off trigger.
# Invalidation $1,470 sits above today's high ($1,467.20); target $1,350
# sits below today's low.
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
    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(CALL + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
