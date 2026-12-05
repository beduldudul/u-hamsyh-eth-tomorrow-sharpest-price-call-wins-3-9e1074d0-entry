#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call Wins $3.

Entry writer. Deterministic: no network, no randomness, no time
dependence. Writes the forecast to /output/entry.txt and prints it
with its character count so the 1-600 gate can be checked by eye.
"""

import os

ENTRY = (
    "ETH rebounds to $1,420 tomorrow, in a $1,380-$1,450 range. "
    "The Dec 5 washout to $1,243 was a liquidation cascade, not new selling: "
    "$3.76 billion of leveraged longs were wiped out in a day, and $35 billion "
    "of volume absorbed the low. ETF outflows peaked on Dec 3, so the forced "
    "selling is spent, while BTC steadies below $50k. Spot buying and short "
    "covering pull ETH back toward its Dec 4 close of $1,414. "
    "Wrong if ETH closes the day below $1,243."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print(f"chars: {len(ENTRY)}")


if __name__ == "__main__":
    main()
