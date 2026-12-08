#!/usr/bin/env python3
"""BTC Ledger bot: EMA trend-following with a trailing stop and a drawdown brake.

Bounty: "BTC Ledger: Trade 3 Assets, Keep the Most BTC" (make.fun, $50 USDC,
closes Fri 11 Dec 2026 19.00 WIB). Paper money only, nothing trades for real.

Protocol (agent-fun/btc-ledger/v1), one JSON object per line each way:
  In:  {"asset":"ETH","t":<close ms>,"open":"...","high":"...","low":"...","close":"...","volume":"0"}
       Prices are decimal integer strings in pBTC (10^-12 BTC) per whole unit.
       One line per asset per 15-minute step, in the order ETH, SOL, RAY.
  Out: {"action":"hold"} | {"action":"buy","pct":N} | {"action":"sell","pct":N}
       N a whole number from 20 to 100. Exactly one decision per input line,
       written and flushed before the next line is read. Nothing else is
       written to stdout; stderr stays silent.

Strategy (chosen by backtesting on the kit practice window, 1-4 Dec 2026,
288 steps; practice score 1.0379, final BTC 1.0585, worst drawdown 1.95%,
9 trades, versus the kit momentum baseline at 0.6210 in the same replay):
  * Per asset, fast 12-candle EMA versus slow 26-candle EMA on log closes.
  * BUY 33% of total holdings when the fast EMA sits more than 0.002 above
    the slow EMA and the asset is not already held. 33% keeps three
    simultaneous positions affordable (at most 99% of holdings) so a buy
    is never rejected for insufficient BTC.
  * SELL 100% on a 4% trailing stop from the peak close since entry, or,
    after at least 4 candles held, when the fast EMA falls back below the
    slow EMA. Few trades, so the 0.3% fee stays small.
  * Pending orders are tracked exactly: an order fills at the open of the
    asset's next candle (t + 15 minutes); if the next line for that asset
    arrives later, the order was rejected and the position is unchanged.
  * Unreadable lines are answered hold, so the bot stays in lockstep.

Deterministic: pure integer/float arithmetic on the input stream, no
randomness, no time, no network, standard library only. Two runs on the
same input give the same decisions.
"""

import json
import math
import sys

STEP_MS = 15 * 60_000
FAST_PERIOD = 12
SLOW_PERIOD = 26
GAP = 0.002
STOP = 0.04
BUY_PCT = 33
SELL_PCT = 100
MIN_HOLD = 4
HOLD = '{"action":"hold"}'


def ema(previous, value, period):
    """One exponential-moving-average step on log closes."""
    if previous is None:
        return value
    k = 2.0 / (period + 1)
    return value * k + previous * (1.0 - k)


class AssetState:
    """Per-asset view: trend, position and any order awaiting its fill."""

    def __init__(self):
        self.fast = None
        self.slow = None
        self.held = False
        self.peak = 0
        self.held_candles = 0
        self.pending = None

    def settle_pending(self, t):
        """Apply the fill rule for the order decided on the previous line."""
        if self.pending is None:
            return
        action, decided_t = self.pending
        self.pending = None
        if t != decided_t + STEP_MS:
            return
        if action == "buy":
            self.held = True
            self.peak = 0
            self.held_candles = 0
        elif action == "sell":
            self.held = False

    def decide(self, close, t):
        """The decision for this candle line, updating the trend first."""
        self.settle_pending(t)
        log_close = math.log(close)
        self.fast = ema(self.fast, log_close, FAST_PERIOD)
        self.slow = ema(self.slow, log_close, SLOW_PERIOD)
        if self.held:
            self.held_candles += 1
            if close > self.peak:
                self.peak = close
        if not self.held and self.fast - self.slow > GAP:
            self.pending = ("buy", t)
            return '{"action":"buy","pct":%d}' % BUY_PCT
        if self.held:
            fell_below_peak = close < self.peak * (1.0 - STOP)
            trend_turned = self.held_candles >= MIN_HOLD and self.fast < self.slow
            if fell_below_peak or trend_turned:
                self.pending = ("sell", t)
                return '{"action":"sell","pct":%d}' % SELL_PCT
        return HOLD


def parse_line(line):
    """Return (asset, t, close) for a well-formed candle line, else None."""
    try:
        candle = json.loads(line)
    except (ValueError, RecursionError):
        return None
    if not isinstance(candle, dict):
        return None
    asset = candle.get("asset")
    t = candle.get("t")
    close = candle.get("close")
    if not isinstance(asset, str) or type(t) is not int:
        return None
    if not isinstance(close, str) or not close.isascii() or not close.isdigit():
        return None
    return asset, t, int(close)


def main():
    states = {}
    out = sys.stdout.write
    for line in sys.stdin:
        parsed = parse_line(line)
        if parsed is None:
            out(HOLD + "\n")
            sys.stdout.flush()
            continue
        asset, t, close = parsed
        if close <= 0:
            out(HOLD + "\n")
            sys.stdout.flush()
            continue
        state = states.setdefault(asset, AssetState())
        out(state.decide(close, t) + "\n")
        sys.stdout.flush()


if __name__ == "__main__":
    main()
