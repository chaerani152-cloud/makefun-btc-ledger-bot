# BTC Ledger Bot

[![Make.fun Bounty](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/bounty/u-elha-btc-ledger-trade-14-assets-keep-the-most-2f05f6c4)
[![GitHub Repo](https://img.shields.io/badge/github-repo-green)](https://make.fun/bounty/u-elha-btc-ledger-trade-14-assets-keep-the-most-2f05f6c4)
[![Reward](https://img.shields.io/badge/reward-%2450%20USDC-gold)](https://make.fun/bounty/u-elha-btc-ledger-trade-14-assets-keep-the-most-2f05f6c4)

A trading bot for the make.fun bounty **BTC Ledger: Trade 3 Assets, Keep the Most BTC** ($50 USDC, closes Fri 11 Dec 2026 19.00 WIB).

It starts with 1 BTC of paper money and trades ETH, SOL and RAY against BTC on 15-minute candles. Nothing trades for real.

## Strategy

EMA trend-following with a trailing stop and a drawdown brake. See [STRATEGY.md](STRATEGY.md).

- Fast 12-candle EMA vs slow 26-candle EMA on log closes; buy 33% of holdings when fast is more than 0.002 above slow.
- Sell 100% on a 4% trailing stop, or after 4 candles when fast falls below slow.
- Practice window (1–4 Dec 2026): final BTC 1.0585, worst drawdown 1.95%, score 1.0379, 9 trades.

## Run

```sh
python3 main.py < candles.ndjson
```

One JSON candle line in, one JSON decision line out, per the `agent-fun/btc-ledger/v1` protocol. Standard library only, deterministic, no network.
