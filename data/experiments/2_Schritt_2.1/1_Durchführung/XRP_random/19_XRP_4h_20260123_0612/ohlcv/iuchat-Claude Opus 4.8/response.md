## Reasoning

Let me work through the XRP/USDT 4h data and chart.

Price action overview:

• Start of dataset (Jan 15) around 2.13 high, gradual decline through the 2.05-2.08 range for several days (Jan 15-18), a clear distribution/range.

• Jan 18 20:00 a breakdown candle: open 2.0538, low 1.9858, close 1.9912 — large bearish candle with high volume (3.6M).

• Jan 19 00:00 capitulation/flush candle: open 1.9910, high 1.9910, low 1.8463, close 1.9675 — massive volume spike (11M, the largest on the chart). This is a long lower wick — a sweep down to 1.8463 and recovery to close near 1.967. Classic liquidity grab / capitulation low.

• After that, a small bounce to ~2.0297 (Jan 19 16:00) then renewed selling down to 1.8687 (Jan 21 area low).

• Jan 21 12:00-16:00 strong bullish recovery candles with high volume (6.2M, 8.9M green volume on Jan 21 18:00-ish): low 1.8713 swept then strong reversal up to 1.9898. Another liquidity sweep of the prior low region (1.8687/1.8713) followed by aggressive buying.

• After the spike to 1.9898 (Jan 22), price has been drifting back down, currently at 1.91434, sitting in lower-middle of the recent range.

Key levels identified:

• Major support / swept lows: 1.8463 (Jan 19 capitulation wick), 1.8687/1.8713 (Jan 21 double-tested low). The 1.865-1.871 zone is a clear demand/liquidity zone that has been defended twice with huge volume.

• Resistance: 1.99-2.03 zone (1.9898, 2.0297). 1.95 is intermediate resistance/pivot.

• Current price 1.9143 is between support (1.87) and resistance (1.95-1.99).

Trend assessment:

• Higher timeframe trend is bearish (lower highs from 2.13 → 2.03 → 1.99).

• But short term we have a double bottom around 1.865-1.871 with strong volume reversals (bullish absorption). The two big green volume bars on Jan 21 indicate strong buyer interest at the lows.

• Currently pulling back after the bounce. Price is around 1.914, which is near the 50% retracement of the bounce from 1.871 to 1.99 (mid ~1.93).

Strategy choice:
This sets up nicely for a mean-reversion / range long from the demand zone. The lows at 1.865-1.871 have been defended twice with very high volume — strong support. A long entry on a dip toward that zone offers good R:R targeting the 1.95-1.99 resistance.

Current price 1.9143. I'll structure entries: a first entry slightly below current (a small pullback into 1.905), a DCA into the value zone around 1.888, and a deeper DCA near the swept-low support 1.872. This captures a dip without chasing.

Stop loss: below the double bottom and the capitulation wick. The 1.8463 wick is the absolute low. Placing SL below it gives protection from another sweep. I'll put SL at 1.838 (below 1.8463 capitulation low). This is wide but the lows are well defined.

Let me compute average entry. Entries: 1.905, 1.888, 1.872. If equal weight average ~1.8883.
Risk to SL 1.838 from avg ~1.888 = ~0.050 (~2.65%).

Targets:

• TP1: 1.948 (just below 1.95 pivot / recent consolidation) — quick scalp, partial.

• TP2: 1.975 (mid resistance)

• TP3: 1.998 (the 1.9898 swing high / 2.0 round number area)

Reward from avg 1.888: TP1 +0.060, TP2 +0.087, TP3 +0.110. R:R for full target ~0.110/0.050 = 2.2. Decent.

Conviction: HTF trend is bearish which is a headwind, but the strong double-bottom with heavy volume and current pullback into demand makes this a reasonable counter-trend mean-reversion long. Medium conviction ~0.5. Amount = 3% * 0.5 = 1.5%.

Trigger-BE-Target: 1 (move to breakeven after TP1 given counter-trend nature, protect capital).

Direction: LONG.

This is favorable enough (R ~2, decent winrate given defended support). Proceeding with signal.

## Thought summary

XRP/USDT 4h is in a higher-timeframe downtrend (lower highs 2.13 → 2.03 → 1.99), so this is a counter-trend play and I'm sizing accordingly. However, the short-term structure shows a strong double-bottom in the 1.865–1.871 zone: the Jan 19 capitulation candle swept down to 1.8463 on the single largest volume bar of the entire series (~11M) and closed back up, and then Jan 21 retested 1.8687/1.8713 and reversed sharply with two huge green volume bars (6.2M/8.9M) up to 1.9898. That is clear bullish absorption/defense of demand — bullish for the short timeframe.

Price has since pulled back from 1.9898 to the current 1.9143, sitting roughly at the 50% retrace of that bounce — a typical mean-reversion long location off defended support. Resistance overhead sits at 1.95 (pivot), then 1.975, then the 1.99–2.03 supply zone.

Plan: scaled long into the demand zone. Entry 1 just under current price at 1.905, DCA 2 at 1.888 (value area), DCA 3 at 1.872 (right at the swept-low support). Average fill ≈ 1.888. Targets stagger into resistance: 1.948 (below the 1.95 pivot), 1.975, and 1.998 (prior swing high / round number). Stop at 1.838, below the 1.8463 capitulation wick — invalidation of the double bottom. Risk ≈ 2.6% from average to stop, full reward ≈ 2.2R.

Conviction is medium (0.5) because we're fighting the dominant HTF downtrend; amount = 3% × 0.5 = 1.5%. BE activated after TP1 to protect the counter-trend position.

## Signal

```
/place MT
Coin: #XRP/USDT
Leverage: -1
Direction: LONG
Entry: 1) 1.905 2) 1.888 3) 1.872
Target: 1) 1.948/40% 2) 1.975/35% 3) 1.998/25%
Trigger-BE-Target: 1
Moving-Stop-Loss: 0
SL: 1.838
Amount: 1.5%
Confirmation: 0
Force Open: 0
Conviction: 0.5
```