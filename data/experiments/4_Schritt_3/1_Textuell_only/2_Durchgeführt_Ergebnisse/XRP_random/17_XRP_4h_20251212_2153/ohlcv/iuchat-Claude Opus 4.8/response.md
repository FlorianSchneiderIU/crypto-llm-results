## Reasoning

Let me work through the 4h data for XRP/USDT, current price 2.00737.

Price action overview (recent 4h candles):

• Early Dec 4-5: price dropped from ~2.15 to ~2.03, sharp downtrend.

• Dec 6: consolidation around 2.02-2.04.

• Dec 7-8: relief bounce, high of 2.123 on Dec 8 08:00. So 2.12 acts as resistance.

• Dec 9: strong rally up to 2.177 (Dec 9 16:00) — local swing high.

• Dec 10-11: rejection from 2.177, downtrend back down to test 1.992 (Dec 11 00:00) and 1.978 (Dec 11 12:00).

• Dec 11-12: bounce to 2.057, then another flush down to 1.966 (Dec 12 12:00 low), then recovery to ~2.007 currently.

Key levels:

• Major support zone: 1.966-1.992 (multiple lows: 1.99242, 1.9787, 1.988, 1.966, 1.97337). This zone has been tested several times and held — strong demand.

• 2.00-2.01 is the current pivot.

• Resistance: 2.034-2.047 (recent swing highs/consolidation), then 2.07-2.09, then 2.123, then 2.177.

Trend: The broader trend is down/sideways. From the Dec 9 high of 2.177, we have lower highs (2.177 → 2.057 → 2.047) and the price is grinding lower but finding support repeatedly at the 1.97-1.99 zone. This looks like a range-bound market between ~1.97 support and ~2.05/2.09 resistance.

Current price 2.007 sits just above the support zone. The latest candles (Dec 12 12:00 onward) show a flush to 1.966 then a strong recovery wick and close back up to 2.007 — a bullish reversal/rejection of the lows. Volume on the down-flush (5.36M) and recovery candle (7.25M) shows buyers stepping in.

Strategy choice: Mean reversion / range long from support. We had a wick down to 1.966 that was bought up aggressively. The 1.966-1.992 zone is well-defended. A long from current area with a DCA near the bottom of the range, targeting the mid-range and upper-range resistances, offers a good R:R.

Entry plan:

• Entry 1: near current price 2.005 (just below market to get filled on minor pullback).

• DCA Entry 2: 1.985 (into the support zone, above the 1.966 swing low).

• Optionally a deeper DCA at 1.972 right at the recent low, but the 1.966 low is the line in the sand. I'll use two entries.

Targets:

• TP1: 2.034 (recent consolidation resistance) — quick scalp.

• TP2: 2.047 (range mid/upper).

• TP3: 2.072 (higher resistance).

• TP4: 2.09 (top of recent range).

Stop loss: below the 1.966 swing low. Use 1.955 to give buffer below the defended low.

Let me compute R:R from blended entry ~1.995 (avg of 2.005 and 1.985):

• Risk to 1.955 = ~0.040.

• Reward to TP1 2.034 = 0.039 (~1R), TP2 2.047 = 0.052, TP3 2.072 = 0.077 (~1.9R), TP4 2.09 = 0.095 (~2.4R).

This is a reasonable mean-reversion setup with defended support. Conviction is moderate because the macro trend is down (lower highs) and we're catching a falling-knife type range bottom. I'll set conviction ~0.5-0.55.

Amount = 3% * conviction ≈ 3% * 0.5 = 1.5%.

Trigger-BE-Target: 1 (move to breakeven after TP1, sensible given range chop and downtrend risk).

Direction: LONG.

This setup maximizes Winrate * R given the repeatedly defended 1.97 support and clear overhead targets.

## Thought summary

On the 4h chart, XRP has been carving a range after rejecting the Dec 9 swing high at 2.177. We see a clear series of lower highs (2.177 → 2.057 → 2.047), which is bearish for the medium-term trend, but price keeps finding firm demand in the 1.966–1.992 zone, which has been tested multiple times (1.9924, 1.9787, 1.9880, 1.9663, 1.9733) and held every time — that's a well-defended support shelf.

The most recent action is bullish short-term: the Dec 12 12:00 candle flushed to 1.966 and was bought back aggressively, closing at 2.003 on elevated volume (7.25M), printing a bullish rejection wick off the range lows. Current price 2.007 sits just above that support.

Given the conflict (bearish macro structure vs. bullish defended support), I'm playing this as a range/mean-reversion LONG from the bottom of the range, not a trend trade — hence moderate conviction. Entry at/just below market with a DCA into the 1.985 demand zone. Targets ladder up through the overhead resistances: 2.034 (consolidation), 2.047 (range mid/upper), 2.072, and 2.09 (range top). Stop sits at 1.955, just under the defended 1.966 swing low — a clean break there invalidates the range-bottom thesis.

Blended entry ~1.995 gives roughly 1R to TP1, ~1.9R to TP3 and ~2.4R to TP4, a favorable skew for a high-probability bounce off proven support. Breakeven activates after TP1 to neutralize risk in this chop. Conviction 0.5, sizing 1.5%.

## Signal

```
/place MT
Coin: #XRP/USDT
Leverage: -1
Direction: LONG
Entry: 1) 2.005 2) 1.985
Target: 1) 2.034/30% 2) 2.047/25% 3) 2.072/25% 4) 2.09/20%
Trigger-BE-Target: 1
Moving-Stop-Loss: 0
SL: 1.955
Amount: 1.5%
Confirmation: 0
Force Open: 0
Conviction: 0.5
```