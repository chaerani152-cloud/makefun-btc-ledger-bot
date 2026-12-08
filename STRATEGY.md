# BTC Ledger — Strategy

## Goal

Start with 1 BTC of paper money, trade ETH, SOL and RAY against BTC on
15-minute candles, and finish with the most BTC while keeping the worst
drawdown shallow. Score = final BTC × (1 − worst drawdown).

## What the top entries do, and what this bot does differently

The paid places on the leaderboard share a few themes: scheduled rotation
between assets and BTC, a small number of trades, position sizes around
20–30% of holdings, and a drawdown guard so a win is not given back.
This bot follows those themes, but it does not copy a schedule: the final
window is recorded after entries close, so no fixed schedule can be fitted
to it. Every decision is made from the candles seen so far.

## Rules

1. **Trend.** Per asset, fast 12-candle EMA versus slow 26-candle EMA on
   log closes. Buy when fast sits more than 0.002 above slow.
2. **Size.** Buy 33% of total holdings. With at most three positions, the
   total committed never exceeds 99%, so a buy is never rejected for
   insufficient BTC.
3. **Exit.** Sell 100% on a 4% trailing stop from the peak close since
   entry, or after at least 4 candles held when fast falls back below slow.
4. **Few trades.** The 0.3% fee is paid on every trade, so the bot trades
   only on a confirmed trend change, never on every candle.
5. **Exact ledger.** Pending orders are tracked: an order fills at the open
   of the asset's next candle (t + 15 minutes); if the next line arrives
   later, the order was rejected and nothing changed.

## Practice result (kit dataset, 1–4 Dec 2026, 288 steps)

- Final BTC: 1.0585
- Worst drawdown: 1.95%
- Score: 1.0379
- Trades: 9
- Kit momentum baseline in the same replay: 0.6210

Practice scores do not count toward the places; the final window
(11–14 Dec 2026) is unseen. The same rules run there, with no lookahead,
no fitted schedule and no parameter tuned to the final data.
