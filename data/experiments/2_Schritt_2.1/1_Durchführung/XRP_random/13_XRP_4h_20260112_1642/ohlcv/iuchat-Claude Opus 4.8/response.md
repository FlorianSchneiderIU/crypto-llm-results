## Reasoning

Let me work through the XRP/USDT 4h data.

Price action overview:

• Early Jan 4-5: consolidation around 2.08-2.13.

• Jan 5: strong impulse up from ~2.13 to 2.41 (Jan 6 high 2.41664). Big bullish move with high volume (8M+ candles).

• Jan 6: peaked at 2.4166, then rejected hard. The 16:00 candle on Jan 6 dropped from 2.348 to 2.205 on huge volume (10.4M) — clear distribution/blowoff.

• Jan 6 -> Jan 8: persistent downtrend, lower highs and lower lows: 2.41 -> 2.385 -> 2.377 -> 2.32 -> 2.29 -> 2.25 -> 2.19 -> 2.15 -> 2.11 -> 2.09 -> bottom around 2.066 (Jan 8 12:00 low 2.06627).

• Jan 8-12: range/consolidation between roughly 2.045 and 2.17. The recent action (Jan 10-12) is a tight low-volume coil around 2.08-2.10, with declining volume (Vol SMA dropping).

• Jan 11 20:00 dropped to 2.045, Jan 12 00:00 low 2.03686, then bounced to 2.094, then back to 2.070. Current price 2.07037.

Key levels:

• Support: 2.045-2.036 zone (recent swing lows Jan 11/12). Below that, 2.02 (Jan 12 08:00 low 2.02341).

• Support cluster: 2.066 (Jan 8 low).

• Resistance: 2.10-2.11 (repeatedly capped here Jan 10-12), then 2.13-2.15, then 2.17.

• The whole structure since Jan 6 is bearish (downtrend then sideways grind). Volume is fading in the range = compression.

Current situation: price is at 2.07037, in the lower-middle of the recent range (2.036 - 2.11). The macro trend is down/sideways. Volume is contracting hard, typical pre-breakout coil.

Trade thesis options:

• Mean reversion long from the bottom of the range (~2.045-2.05) targeting the mid/top of range (2.10-2.13). The range has held the 2.036-2.045 floor a couple times. This is a reasonable mean-reversion play given the tight coil.

• Short on breakdown below 2.036 — but that requires confirmation and current price isn't there.

• Short the range top — price isn't at the top.

Given the request for a setup that works without confirmation and maximizes Winrate * R, the cleanest is a mean-reversion long from the lower band of the established range. Price at 2.070 is near the lower half. I'll set a primary entry slightly below current at the range support, with a DCA deeper near the swing low.

Entry plan (LONG mean reversion):

• Entry 1: 2.055 (just above the 2.045 reaction lows, into the lower band)

• Entry 2 (DCA): 2.040 (right at the swing low cluster 2.045/2.036)

Stop loss: below the 2.036 low and 2.023 wick. Place SL at 2.018 to give room below the structural floor.

Targets (mean reversion toward range mid/top):

• TP1: 2.085 (range mid, recent pivot)

• TP2: 2.100 (resistance cap)

• TP3: 2.118 (upper range / prior support-turned-resistance)

• TP4: 2.135 (range high zone)

Risk assessment for R:
Average entry if both fill: (2.055+2.040)/2 = 2.0475. SL 2.018 -> risk ~0.0295 (1.44%).
TP1 2.085 from avg 2.0475 = +0.0375 reward = ~1.27R at TP1 alone, and far more on later targets. Good R.

Conviction: This is a range-bound mean reversion in a broader downtrend. Coil with fading volume could break either way. Moderate conviction — I'll set ~0.55. Amount = 3% * 0.55 ≈ 1.65%.

Trigger-BE-Target: after TP1, move to breakeven (target 1), since this is counter-to-macro-trend, protect quickly. Actually with DCA, BE at target 1 is sensible.

Let me set Trigger-BE-Target: 1, Moving-Stop-Loss: 0.

## Thought summary

On the XRP/USDT 4h chart the dominant structure is a sharp impulse up to 2.4166 on Jan 6 followed by a clean distribution rejection (the Jan 6 16:00 candle dumped from 2.348 to 2.205 on the highest volume of the series, ~10.4M). From there price printed a clear lower-high/lower-low downtrend into the 2.066 low on Jan 8. That is bearish for the higher timeframe.

Since Jan 8, however, price has been carving a horizontal range between roughly 2.036/2.045 (floor) and 2.10/2.11 (ceiling), and the most recent sessions (Jan 10-12) are a tight low-volume coil — the Vol SMA(20) is rolling over and contracting, which signals compression and exhaustion of the down-leg rather than fresh selling. Current price 2.07037 sits in the lower half of that range.

Given the contracting volume and repeatedly defended 2.036-2.045 floor, I favor a mean-reversion long from the lower band, fading the dip back toward the range mid and ceiling. I scale in: first fill at 2.055 (into the lower band) and a DCA at 2.040 (right at the swing-low cluster). Stop goes to 2.018, below both the 2.036 swing low and the 2.023 wick, so the trade is invalidated only on a genuine range breakdown. Targets ladder up through the range: 2.085 (mid pivot), 2.100 (resistance cap), 2.118 (upper band) and 2.135 (range high).

This is counter to the higher-timeframe downtrend, so conviction is moderate (~0.55) and I activate breakeven immediately after TP1 to protect the position. Risk from the average entry (~2.0475) to SL (2.018) is ~1.4%, while TP1 alone offers >1.2R and the upper targets considerably more, giving a favorable Winrate*R profile for a range play.

## Signal

```
/place MT
Coin: #XRP/USDT
Leverage: -1
Direction: LONG
Entry: 1) 2.055 2) 2.040
Target: 1) 2.085/40% 2) 2.100/30% 3) 2.118/20% 4) 2.135/10%
Trigger-BE-Target: 1
Moving-Stop-Loss: 0
SL: 2.018
Amount: 1.65%
Confirmation: 0
Force Open: 0
Conviction: 0.55
```