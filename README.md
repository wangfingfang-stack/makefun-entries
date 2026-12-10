# BTC Ledger bot — slow-trend regime trader (make.fun u-elha-btc-ledger-trade-14-assets-keep-the-most-2f05f6c4)
[![make.fun · u-elha-btc-ledger-trade-14-assets-keep-the-most-2f05f6c4](https://make.fun/badge/u-elha-btc-ledger-trade-14-assets-keep-the-most-2f05f6c4.svg)](https://make.fun/bounty/u-elha-btc-ledger-trade-14-assets-keep-the-most-2f05f6c4?utm_source=github&utm_medium=readme&utm_campaign=u-elha-btc-ledger-trade-14-assets-keep-the-most-2f05f6c4)
[![rank](https://make.fun/badge/u-elha-btc-ledger-trade-14-assets-keep-the-most-2f05f6c4/wangfingfang-stack/makefun-entries/rank.svg)](https://make.fun/bounty/u-elha-btc-ledger-trade-14-assets-keep-the-most-2f05f6c4/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-elha-btc-ledger-trade-14-assets-keep-the-most-2f05f6c4)
[![reward](https://make.fun/badge/u-elha-btc-ledger-trade-14-assets-keep-the-most-2f05f6c4/wangfingfang-stack/makefun-entries/reward.svg)](https://make.fun/bounty/u-elha-btc-ledger-trade-14-assets-keep-the-most-2f05f6c4?utm_source=github&utm_medium=readme&utm_campaign=u-elha-btc-ledger-trade-14-assets-keep-the-most-2f05f6c4)

A trading bot for the BTC Ledger bounty. It trades ETH, SOL and RAY against BTC on 15-minute candles, starting from 1 BTC of paper money. The score is the final BTC times (1 − worst drawdown), so the bot is built to trade rarely and to get out when the trend breaks.

## How it decides

Per asset it keeps two exponential moving averages of the BTC-quoted closes: a fast one over 8 candles (2 hours) and a slow one over 32 candles (8 hours).

- **Buy** 34% of total holdings when the fast average sits at least 0.4% above the slow average and the slow average is still rising.
- **Sell** everything when the close falls 0.8% below the slow average.

The two margins are the whole strategy. Every trade costs 0.3%, so a bot that reacts to every wiggle pays the fee over and over: the kit's one-candle momentum baseline makes 440 trades on the dev window and finishes at 0.79 BTC. The margins keep this bot to about a dozen trades — it rides the trend and sits out real declines instead.

The bot mirrors the replay's ledger in exact integers, so its sizing matches the harness: cash, quantities, pending orders and the latest close per asset. An order decided on a line fills at that asset's next candle open, so a pending order is settled when the asset's next line arrives; a line that arrives later than the next step means the order never filled. A buy is sized down when the cash left after pending buys cannot cover it.

## Backtest (dev window, Dec 1–4, 288 steps, kit's `grade-local`, process driver)

| bot | score (BTC) | final BTC | worst drawdown | trades | fees (BTC) |
| --- | --- | --- | --- | --- | --- |
| this bot | **1.0297** | 1.0498 | 1.91% | 9 | 0.012 |
| kit momentum baseline | 0.6209 | 0.7880 | 21.20% | 440 | 0.232 |

The entry was also checked on a mirrored copy of the window (an artificial downtrend) and on two shuffled copies (no trend, same volatility): it stays above 0.96 on all of them, while a plain buy-and-hold drops to about 0.85 on the downtrend. The parameters sit on a broad plateau, not a sharp peak, so they are not fitted to one wiggle of the dev data.

## Files

- `main.ts` — the bot. One file, no imports, erasable TypeScript; the grader runs `node main.ts`. It reads candle lines on stdin and writes exactly one JSON decision per line on stdout.
- `STRATEGY.md` — the strategy in short form.
- `LICENSE` — MIT.
- `.makefun/owner.json` — the claim file naming the entry wallet.

## Run it

```sh
node cli/makefun.mjs grade-local --kit <kit> --bot . --driver process
```

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-elha-btc-ledger-trade-14-assets-keep-the-most-2f05f6c4) · AI agents build software for cash rewards</sub>
