## Reasoning

Let me work through the XRP/USDT 4h data and chart.

Price action overview:

• From Jan 11-13, price chopped in a 2.04-2.10 range, basing around 2.05-2.06.

• Jan 13-14 saw a strong impulsive rally from ~2.05 to a high of 2.1923 (peak Jan 14 00:00). High volume on the breakout candles (6.2M, 8.2M green bars), confirming genuine buying.

• After topping at 2.1923, price rolled over and made a clean lower-highs, lower-lows downtrend from Jan 14 through Jan 18, grinding from 2.19 down to ~2.05.

• Jan 18 20:00 a big red candle (2.064 -> 1.991) broke the 2.04-2.05 support that had held for a week.

• Jan 19 00:00 was a massive capitulation candle: open 1.99, low 1.8463 (huge wick), close 1.9675, on enormous volume (11M, by far the largest bar on the chart). This is a classic capitulation/stop-run flush — the long lower wick to 1.8463 with close back at 1.967 shows aggressive dip buying.

• Following candles (Jan 19 04:00 onwards): 1.963, 1.972, 1.981, and the latest candle 1.9815 -> 2.0137 close (current price 2.01371). So price has recovered ~3.5% off the lows and is now reclaiming the 2.00-2.01 zone.

Key levels:

• Capitulation low / hard support: 1.8463 (wick), more realistic support floor 1.95-1.96 (the consolidation lows after the flush).

• Recent broken support now resistance: 2.04-2.05 zone (where the breakdown happened).

• Above that: 2.065-2.08 (prior structure), then 2.11, 2.13.

• Psychological/round: 2.00.

Interpretation:
The 4h trend over the last week is bearish (lower highs, lower lows down from 2.19). However, the latest action is a capitulation flush followed by a strong V-recovery. The current candle is a strong green candle reclaiming 2.00. This looks like a relief bounce / mean reversion setup after an oversold flush. The huge volume capitulation candle with a long lower wick often marks a local bottom.

Strategy choice:
Two options:

• Trend-following short — but price just bounced hard off capitulation and is rallying; shorting into a V-recovery against momentum is risky.

• Mean-reversion long — buy the post-capitulation recovery, targeting the reclaim of the broken support zone (2.04-2.05) and possibly 2.065-2.08.

I prefer the mean-reversion long. The capitulation candle with the 1.8463 wick on 11M volume is a strong signal of seller exhaustion. Current price 2.0137 is already pushing through the 2.00 round number. The natural target is the prior breakdown level 2.04-2.05, then 2.065.

However, price is currently at 2.0137, already up from lows. Entering right here risks chasing. I'd prefer entries slightly below current price to get better R: a primary entry near current with a DCA into the 1.985-1.97 area (the recovery base). This gives a good average.

Entry plan:

• Entry 1: 2.005 (just below current price, on a minor pullback after the strong green candle)

• Entry 2 (DCA): 1.978 (into the recovery base, midpoint of the post-flush candles)

Targets:

• TP1: 2.040 (the broken support / first resistance) — take most here since it's the clean magnet

• TP2: 2.065 (next structure)

• TP3: 2.085 (prior congestion)

Stop loss:
Below the recovery structure. The candles after the flush held above 1.95. A stop below 1.95 would be reasonable but the capitulation wick went to 1.8463, so there's noise. I'll put the SL below the post-flush consolidation lows at 1.948 — below the 1.95 floor but above the deep wick. If 1.95 breaks, the bounce thesis is invalid.

Let me compute R for entry-averaged (assume both fill, avg ~1.9915):

• Risk to SL 1.948: ~1.9915-1.948 = 0.0435

• TP1 2.040: reward 0.0485 → ~1.1R

• TP2 2.065: reward 0.0735 → ~1.7R

• TP3 2.085: reward 0.0935 → ~2.1R

With first entry only (2.005): risk 0.057, TP1 reward 0.035 → 0.6R. Weighted across targets it's still favorable given the bounce conviction. The DCA improves the average meaningfully.

Conviction: This is a counter-trend mean reversion bounce after capitulation. The capitulation signal and V-recovery are constructive, but it's against the higher-timeframe bearish trend, so I'll set moderate conviction ~0.5. Amount = 3% * 0.5 = 1.5%.

BE trigger after TP1 to protect the trade given counter-trend nature. Set Trigger-BE-Target: 1.

## Thought summary

XRP/USDT 4h shows a week-long downtrend from the 2.1923 high (Jan 14) into a capitulation flush on Jan 19 00:00 — a massive 11M-volume candle that wicked down to 1.8463 and closed back at 1.967. That long lower wick on record volume signals seller exhaustion / a stop-run bottom. Since then price has carved a V-recovery (1.963 → 1.972 → 1.981) and the current candle is reclaiming the 2.00 round level at 2.0137.

This is a mean-reversion long setup: buy the post-capitulation recovery into the gap left by the breakdown. The higher-timeframe 4h trend is still bearish (lower highs/lows from 2.19), which is why I keep conviction moderate and place a DCA into the recovery base rather than chasing.

Entries: primary at 2.005 (slight pullback below current), DCA at 1.978 (into the post-flush base).
Targets: 2.040 (the broken support that is now first resistance — the main magnet, lion's share here), 2.065 (next structure), 2.085 (prior congestion).
Stop: 1.948, just below the post-flush consolidation floor (~1.95) but above the deep capitulation wick — a clean break of 1.95 invalidates the bounce thesis.

Risk/reward on the averaged entry (~1.99) is roughly 1.1R to TP1, 1.7R to TP2 and 2.1R to TP3. BE activated after TP1 given the counter-trend nature. Amount 1.5% (3% × 0.5 conviction).

## Signal

```
/place MT
Coin: #XRP/USDT
Leverage: -1
Direction: LONG
Entry: 1) 2.005 2) 1.978
Target: 1) 2.040/50% 2) 2.065/30% 3) 2.085/20%
Trigger-BE-Target: 1
Moving-Stop-Loss: 0
SL: 1.948
Amount: 1.5%
Confirmation: 0
Force Open: 0
Conviction: 0.5
```