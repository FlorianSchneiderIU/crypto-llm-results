## Reasoning

Let me work through the DOGE/USDT 4h data and chart.

Price action context:

• Late Dec the price was ranging around 0.122–0.128, then dumped on Dec 31 down to a low of 0.116040 (the swing low, marked clearly on chart).

• From 0.116 the price reversed sharply and started an impulsive uptrend: 0.116 → 0.118 → 0.124 → 0.129 → 0.135 → 0.139 → 0.144 → 0.151 → high of 0.154170 on Jan 4.

• This is a strong V-shaped recovery with a clean trend. The Jan 2 candle (0.135270 close) had massive volume (27.5M), confirming the breakout. Volume SMA(20) is rising = trend confirmation.

• After topping at 0.15417 on Jan 4, the price has been consolidating/pulling back: 0.1519 → 0.1500 → 0.1477 → 0.14887 (current).

• Recent candles: Jan 5 shows red candles (0.150010, 0.147750) then a small green recovery to 0.148870. Current market price 0.14887.

Key levels:

• Resistance: 0.1540–0.1542 (recent high), 0.1520 (intraday)

• Support: 0.1477 (recent low Jan 5), 0.1466 (intraday low Jan 5 08:00 = 0.145840), then 0.143 area (consolidation before the Jan 4 gap up), 0.1408 (Jan 3 low).

• The 0.1465–0.148 zone is acting as near-term support after the pullback.

Trend assessment:

• Higher timeframe trend is clearly bullish (strong impulse from 0.116 to 0.154, +33%).

• We're now in a pullback/consolidation phase after a strong run. Price is sitting near the lower portion of the recent range (~0.148), having pulled back from 0.154.

• The pullback so far is shallow and orderly — typical bull flag / consolidation behavior. Price held above 0.1458 and bounced.

Strategy choice:

• The dominant trend is up. Best play is a trend-following long on the pullback (buy the dip in an uptrend). The market just bounced off the 0.1458–0.1477 support zone.

• I'll structure a long with first entry near current price (0.1485) and a DCA lower around 0.1466 (near the recent swing low to catch a deeper retest), and possibly a deeper one at 0.1440 (the prior consolidation/breakout shelf).

• Stop loss should go below the breakout structure. The 0.143 level was the consolidation before the gap up; below that, structure breaks. A safe SL around 0.1418 (below 0.1430 shelf and below the 0.142 prior swing) invalidates the bullish thesis. Actually let me place it just under 0.142 → 0.1419.

• Targets: TP1 at 0.1520 (intraday resistance / mean of range), TP2 at 0.1540 (recent high), TP3 at 0.1575 (breakout extension above the high).

Let me compute R:R for the primary entry.

• Entry avg approx (0.1485 + 0.1466 + 0.1440)/3 = 0.14637. But weighting toward first entry. Let's just sanity-check with first entry 0.1485.

• Risk to SL 0.1419: 0.1485 - 0.1419 = 0.0066 (4.4%).

• Reward to TP1 0.1520: +0.0035; TP2 0.1540: +0.0055; TP3 0.1575: +0.0090.

• With DCA the average entry lowers, improving R. Average entry ~0.1464 → risk 0.0045, reward to TP2 0.0076 → ~1.7R, TP3 ~2.5R. Reasonable.

Conviction: trend is strong and clearly bullish, but we're buying into a pullback after a big run and momentum on the last candles is mixed (some red). Decent but not perfect. I'll set conviction ~0.6.

Amount = 3% * 0.6 = 1.8%.

This is a favorable trend-following setup. Provide the long signal.

## Thought summary

DOGE/USDT 4h is in a clear bullish structure. Price carved a swing low at 0.11604 on Dec 31 and reversed into a strong impulsive V-recovery up to 0.15417 on Jan 4 (+33%), with the breakout candle on Jan 2 printing the highest volume of the series (~27.5M) and a rising Volume SMA(20) — both confirm genuine trend participation, which is bullish on the 4h.

Since the Jan 4 high, price has entered an orderly pullback/consolidation: 0.1519 → 0.1500 → 0.1477, bouncing off the 0.1458–0.1477 support zone back to the current 0.14887. This shallow, controlled retracement on lower-than-breakout volume reads as a bull-flag pullback within an uptrend rather than a reversal — still bullish on the 4h.

Strategy: trend-following long (buy the dip). I place a first entry near current price, scale in lower into the 0.1466 swing-support and the 0.1440 breakout shelf to improve the average. Invalidation sits below the 0.143 consolidation shelf and the 0.142 prior swing, so I set the stop at 0.1419 — a 4h close below there breaks the bullish structure. Targets ladder into resistance: 0.1520 (intraday resistance), 0.1540 (recent high), and 0.1575 (breakout extension). Breakeven activates after TP1 to protect the position if the pullback resumes. With the DCA structure the blended entry sits near ~0.1464, giving roughly 1.7R to TP2 and ~2.5R to TP3.

Conviction is moderate (0.6): the higher-timeframe trend is firmly up, but we are buying into a pullback after an extended run with mixed near-term momentum, so I size at 1.8%.

## Signal

```
/place MT
Coin: #DOGE/USDT
Leverage: -1
Direction: LONG
Entry: 1) 0.14850 2) 0.14660 3) 0.14400
Target: 1) 0.15200/40% 2) 0.15400/35% 3) 0.15750/25%
Trigger-BE-Target: 1
Moving-Stop-Loss: 0
SL: 0.14190
Amount: 1.8%
Confirmation: 0
Force Open: 0
Conviction: 0.6
```