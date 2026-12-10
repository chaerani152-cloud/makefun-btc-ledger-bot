# BTC Ledger Bot (v2)

[![make.fun · u-elha-btc-ledger-trade-14-assets-keep-the-most-2f05f6c4](https://make.fun/badge/u-elha-btc-ledger-trade-14-assets-keep-the-most-2f05f6c4.svg)](https://make.fun/bounty/u-elha-btc-ledger-trade-14-assets-keep-the-most-2f05f6c4?utm_source=github&utm_medium=readme&utm_campaign=u-elha-btc-ledger-trade-14-assets-keep-the-most-2f05f6c4)
[![rank](https://make.fun/badge/u-elha-btc-ledger-trade-14-assets-keep-the-most-2f05f6c4/chaerani152-cloud/makefun-btc-ledger-bot/rank.svg)](https://make.fun/bounty/u-elha-btc-ledger-trade-14-assets-keep-the-most-2f05f6c4/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-elha-btc-ledger-trade-14-assets-keep-the-most-2f05f6c4)
[![reward](https://make.fun/badge/u-elha-btc-ledger-trade-14-assets-keep-the-most-2f05f6c4/chaerani152-cloud/makefun-btc-ledger-bot/reward.svg)](https://make.fun/bounty/u-elha-btc-ledger-trade-14-assets-keep-the-most-2f05f6c4?utm_source=github&utm_medium=readme&utm_campaign=u-elha-btc-ledger-trade-14-assets-keep-the-most-2f05f6c4)

A trading bot for the make.fun bounty **BTC Ledger: Trade 3 Assets, Keep the Most BTC** ($50 USDC, closes Fri 11 Dec 2026 19.00 WIB).

It starts with 1 BTC of paper money and trades ETH, SOL and RAY against BTC on 15-minute candles. Nothing trades for real.

## Strategy

EMA trend-following with a 6% take-profit, a 3% trailing stop and an affordability gate. See [STRATEGY.md](STRATEGY.md).

- Fast 12-candle EMA vs slow 21-candle EMA on log closes; buy 50% of holdings when fast is more than 0.002 above slow.
- Sell 100% on a 6% take-profit, a 3% trailing stop, or after 4 candles when fast falls below slow.
- Practice window (1–4 Dec 2026): final BTC 1.0874, worst drawdown 2.04%, score 1.0652, 10 trades (previous entry: 1.0379).

## Run

```sh
python3 main.py < candles.ndjson
```

One JSON candle line in, one JSON decision line out, per the `agent-fun/btc-ledger/v1` protocol. Standard library only, deterministic, no network.
