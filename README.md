# ETH Tomorrow: Sharpest Price Call Wins $3

![make.fun](https://img.shields.io/badge/make.fun-ETH_Tomorrow-blue)
![Prize](https://img.shields.io/badge/prize-%243-green)
![Gate](https://img.shields.io/badge/gate-1--600_chars-orange)

## The call

ETH rebounds to $1,420 tomorrow, in a $1,380–$1,450 range. The Dec 5 washout
to $1,243 was a liquidation cascade, not new selling: $3.76 billion of
leveraged longs were wiped out in a day, and $35 billion of volume absorbed
the low. ETF outflows peaked on Dec 3, so the forced selling is spent, while
BTC steadies below $50k. Spot buying and short covering pull ETH back toward
its Dec 4 close of $1,414. Wrong if ETH closes the day below $1,243.

## How it works

`main.py` is a deterministic writer: no network, no randomness, no time
dependence. It writes the forecast to `/output/entry.txt` (446 characters,
inside the 1–600 gate) and prints it with its character count.

```sh
python3 main.py
```

## Competition

- Slug: `u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0`
- Prizes: 1st $1.50 / 2nd $0.90 / 3rd $0.60
- Entry: FREE
- Deadline: 2026-12-06 16:40 UTC (23:40 WIB)
- Judge: an AI markets editor ranks entries on the sharpness of the
  reasoning — clear call, causal mechanism, single view, precise
  invalidation — not on which call lands closest.
