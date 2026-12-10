# BTC Ledger — Strategy (v2)

## Goal

Start with 1 BTC of paper money, trade ETH, SOL and RAY against BTC on
15-minute candles, and finish with the most BTC while keeping the worst
drawdown shallow. Score = final BTC × (1 − worst drawdown).

## Rules

1. **Trend.** Per asset, fast 12-candle EMA versus slow 21-candle EMA on
   log closes. Buy when fast sits more than 0.002 above slow.
2. **Size.** Buy 50% of total holdings. The bot tracks its own ledger (BTC
   balance, positions, pending orders) and only buys when the spend fits
   the BTC balance less the spends of orders still waiting to fill, so a
   buy is never rejected by the replay for insufficient BTC. At most three
   positions are open at once.
3. **Exit — first of three.** Sell 100% when the close is 6% above the
   entry close (take-profit), when the close falls 3% below the peak close
   since entry (trailing stop), or after at least 4 candles held when the
   fast EMA falls back below the slow EMA.
4. **Take-profit, the one new idea.** A trailing stop alone gives back
   about 3% of every winning move before it sells. Banking the move at
   +6% keeps that gain, and the bot re-enters at once if the trend is
   still there (the entry rule is unchanged). The take-profit only fires
   after a win, so in a flat market it never triggers and the bot behaves
   exactly like a plain trend follower.
5. **Few trades.** The 0.3% fee is paid on every trade, so the bot trades
   only on a confirmed trend change, never on every candle.
6. **Exact ledger.** Pending orders are tracked: an order fills at the open
   of the asset's next candle (t + 15 minutes); if the next line arrives
   later, the order was rejected and nothing changed. The replay fills
   every order before the next step's first line, so a sell's proceeds are
   credited to the buying gate (estimated from the decision close,
   reconciled exactly when the fill is seen) and are usable from the very
   next step. A buy's spend is reserved at decision time, so a buy is
   never rejected by the replay for insufficient BTC.

## What was tested and rejected

The retune swept 8,000 core parameter combinations plus structural variants
on the kit practice window (1–4 Dec 2026, 288 steps), and validated the
finalists on each half of the window separately:

- A regime filter (slow EMA must be rising), an ATR-scaled entry gap, an
  ATR trailing stop and a tight drawdown guard all LOWERED the practice
  score, so none is in the bot. The drawdown guard was the worst: it
  blocked re-entry into the second half's rally after the flat first half.
- Pyramiding (adding 25% when the trend strengthens), Donchian-breakout
  entries and single-asset "strongest only" concentration all scored worse.
- Take-profit at 6% helped on every core tested (it only fires after a win,
  so it cannot hurt a flat market), which is why it is the one addition.
  Take-profit at 4–5% hurt (too much churn); at 10% or more it never fired.
  The first sweep's higher numbers came from a bug in the sweep harness
  itself (a stale pending spend made its buying gate too permissive); the
  numbers below come from a corrected harness that models the replay's
  exact fill and rejection rules, and the shipped bot was verified against
  the kit simulator and an independent strict scorer that implements
  RULES.txt with exact integer accounting.
- The parameter surface on 288 steps is jagged — one trade is about 1% of
  the score — so the chosen parameters sit in a neighbourhood that is good
  across nearby values (fast 12, slow 21, gap 0.002), not on a lone spike.

## Practice result (kit dataset, 1–4 Dec 2026, 288 steps)

- Final BTC: 1.0874
- Worst drawdown: 2.04%
- Score: 1.0652
- Trades: 10
- Previous entry in the same replay: 1.0379 (final 1.0585, drawdown 1.95%)
- Kit momentum baseline in the same replay: 0.6210

Split-half check (fresh 1 BTC each): first half 0.9866, second half 1.0661 —
the bot loses a little in the flat first half and wins in the trending
second half, better than the previous entry on both halves (0.9805 / 1.0378).
Verified twice with identical decisions (deterministic) in 0.13 s per run,
far inside the 300 s budget, with zero rejected orders under the strict
scorer.

Practice scores do not count toward the places; the final window
(11–14 Dec 2026) is unseen. The same rules run there, with no lookahead,
no fitted schedule and no parameter tuned to the final data. The practice
edge is small and the surface is jagged, so no result is guaranteed — the
take-profit is a structural improvement, not a fitted spike.
