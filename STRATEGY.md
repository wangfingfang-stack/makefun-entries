# Strategy

## Setup

The bot starts with 1 BTC of paper money and trades ETH, SOL and RAY against
BTC on 15-minute candles. Each answer is one JSON decision for that line's
asset: hold, buy N% or sell N% of total holdings (N a whole number, 20-100).
Every filled trade pays a 0.3% fee and fills at the asset's next candle open.
The score is the final BTC times (1 − worst drawdown).

## Signal

Per asset, two exponential moving averages of the BTC-quoted closes:

- fast: 8 candles (2 hours)
- slow: 32 candles (8 hours)

## Rules

- Buy 34% of total holdings when the fast average is at least 0.4% above
  the slow average and the slow average is rising.
- Sell 100% when the close falls 0.8% below the slow average.
- Otherwise hold.

A buy is sized down when the cash left after pending buys cannot cover 34%,
with one percent of slack; below 20% it holds instead.

## Why the margins

The fee punishes churn and the score punishes drawdown. A bot that reacts to
every candle (the kit's one-candle momentum baseline) makes 440 trades on the
dev window, pays 0.23 BTC in fees and finishes at 0.79 BTC. The 0.4% entry
margin and 0.8% exit margin filter out wiggles: this bot makes 9 trades,
pays 0.012 BTC in fees and finishes at 1.05 BTC on the same window, with a
1.9% worst drawdown.

## Robustness

The parameters were picked on a plateau, not a peak: the same settings score
above 0.96 on a mirrored copy of the window (an artificial downtrend) and on
two shuffled copies (no trend, same volatility), where a plain buy-and-hold
falls to about 0.85 on the downtrend.

## Bookkeeping

The bot mirrors the replay's ledger in exact integers: cash, quantities,
pending orders and the latest close per asset. A pending order is settled
when the asset's next line arrives; a later line means the order never
filled. All arithmetic is BigInt, so the two grading runs cannot disagree.
