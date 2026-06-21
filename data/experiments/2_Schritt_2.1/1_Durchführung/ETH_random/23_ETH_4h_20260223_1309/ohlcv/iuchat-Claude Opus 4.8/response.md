## Reasoning

Let me analyze the ETH/USDT 4h data and chart.

Price context:

• The data spans Feb 15 to Feb 23, 2026.

• Early in the window price was around 2060-2090 (Feb 15 top), then a steady decline/consolidation in the 1940-2020 range.

• Range-bound for most of the period: roughly 1907 (low Feb 19) to 2038 (high Feb 18), with a center around 1965-1980.

• The key recent event: on Feb 23 00:00 there was a massive bearish candle — open 1957.90, high 1958.30, low 1847.02, close 1863.00. That's a ~95 point drop (~4.8%) on high volume (45581, the highest in the dataset besides Feb 16). This is a clear breakdown of the prior consolidation range that had been holding ~1935-1995.

• After that breakdown: Feb 23 04:00 candle closed 1885.60 (green, recovery), Feb 23 08:00 closed 1915.41 (green, strong recovery, high 1928.26), then Feb 23 12:00 (current) opened 1915.31, made high 1935.15, but fell back to close 1895.28 (red). Low of that candle 1892.65.

So the most recent action: a sharp dump to 1847, then a bounce attempt that reached 1935 area, then rejection back to 1895. Current price 1895.28.

Key levels:

• Recent swing low: 1847.02 (Feb 23 low). Strong volume there suggests capitulation / possible bottom.

• Recovery high after dump: 1935.15 (Feb 23 12:00 high) — this is now near-term resistance, also coincides with prior support-turned-resistance around 1935-1943.

• The broken consolidation floor ~1935-1955 is now overhead resistance.

• Above that, 1980-1995 is major resistance (multiple rejections).

Trend assessment:

• 4h trend turned bearish with the Feb 23 breakdown. Price is below the prior range. Volume on the breakdown was high (distribution).

• However, the immediate reaction was a strong V-bounce off 1847 to 1935 (two green candles), showing buyers stepping in. But the latest candle rejected at 1935 and closed near 1895.

• This is a classic post-breakdown environment: broke down, bounced to retest the breakdown zone (~1935), got rejected. This favors a continuation SHORT on the retest, OR a long off the 1847 support.

Which has better Winrate × R?

Bearish case (SHORT):

• Trend just flipped bearish, breakdown candle on high volume.

• Price rejected at 1935 resistance (the underside of broken range).

• A retest into 1920-1940 offers a short with stop above 1960 (above the broken structure / recent retest failure) and targets back toward 1847 and lower.

• This aligns with trend-following the new bearish leg.

Bullish case (LONG):

• 1847 capitulation low with high volume, strong bounce. Mean reversion long.

• But price is back below the bounce, momentum fading, and the larger picture is now a downtrend. Catching longs against a fresh breakdown is lower probability.

I prefer the SHORT setup: sell the retest of the broken support/resistance zone. Current price 1895. I'd want to enter on a bounce toward 1915-1935 (the rejection zone).

Entry plan (SHORT):

• Entry 1: 1915 (current bounce area / where last candle opened and got rejected)

• Entry 2 (DCA): 1935 (the high of the rejection candle, underside of broken range — strongest fade level)

Stop loss: Above 1960 — back inside the prior consolidation would invalidate the breakdown thesis. The Feb 22 lows / structure was around 1943-1955; a close back above ~1960 means the breakdown failed. Set SL at 1962.

Targets:

• TP1: 1865 (just above the recovery base / round area, near the Feb 23 04:00 area) — partial.

• TP2: 1848 (just above the capitulation low 1847.02, to ensure fill).

• TP3: 1820 (extension if the low breaks, measured-move continuation).

Risk/reward check with blended entry ~1922 (avg of 1915 and 1935):

• SL 1962 → risk ~40 points.

• TP1 1865 → ~57 pts; TP2 1848 → ~74 pts; TP3 1820 → ~102 pts. Good R multiples (1.4R, 1.85R, 2.5R).

Conviction: The breakdown is clear and the rejection at 1935 supports the short, but the strong bounce off 1847 shows two-sided risk, and price is mid-range between the low and resistance. I'd rate this moderate conviction ~0.5-0.55.

Amount = 3% × conviction = 3% × 0.55 ≈ 1.65%. I'll use 1.65%.

Trigger-BE-Target: 1 (move to breakeven after first target, sensible given the bounce risk).
Moving-Stop-Loss: 0.

Target percentages: TP1 50%, TP2 30%, TP3 20%.

Leverage = -1 as required.

This is a favorable trend-following / retest-fade short, so I'll issue the signal.

## Thought summary

On the 4h chart ETH spent Feb 15–22 range-bound between ~1907 and ~2038, centered around 1965–1980. The decisive event was the Feb 23 00:00 candle: a high-volume breakdown candle (open 1957.9, low 1847.0, close 1863.0), dropping ~4.8% and cleanly breaking the multi-day consolidation floor. That flips the 4h structure bearish.

The subsequent bounce off 1847 was sharp (two green candles up to a 1935.15 high), but the current candle rejected right at that 1935 zone and closed back at 1895.28. That 1935–1943 area is the underside of the broken range — classic support-turned-resistance. The rejection there is bearish for the 4h timeframe and sets up a retest-fade short in line with the new downtrend.

Strategy: trend-following short on a bounce into the broken structure. I scale entries at 1915 (current rejection area) and 1935 (DCA at the underside of the broken range / rejection high). Stop sits at 1962 — a 4h close back inside the old consolidation would invalidate the breakdown thesis. Targets are 1865 (above recovery base), 1848 (just above the 1847 capitulation low), and 1820 (measured-move extension if the low gives way). Blended entry ~1922 yields roughly 1.4R / 1.85R / 2.5R to the three targets.

Conviction is moderate (~0.55): the breakdown and 1935 rejection are clean and trend-aligned, but the strong V-bounce off 1847 signals active dip buyers and two-sided risk, so position size is trimmed accordingly. Amount = 3% × 0.55 ≈ 1.65%.

## Signal

```
/place MT
Coin: #ETH/USDT
Leverage: -1
Direction: SHORT
Entry: 1) 1915 2) 1935
Target: 1) 1865/50% 2) 1848/30% 3) 1820/20%
Trigger-BE-Target: 1
Moving-Stop-Loss: 0
SL: 1962
Amount: 1.65%
Confirmation: 0
Force Open: 0
Conviction: 0.55
```