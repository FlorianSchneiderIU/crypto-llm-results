## Reasoning

Let me work through the ETH/USDT 4h data to understand the market structure.

Let me identify the key swing points and the recent trend.

Macro move (the data window):

• Early Jan 4-7: Strong uptrend from ~3132 to a high of 3308.43 (Jan 6 12:00). That was the local top.

• After 3308 top, a sharp decline began: Jan 7 onwards we see lower highs and lower lows.

• The decline: 3296 → down through 3164, 3145, 3128, 3104, 3090... bottoming around 3054.93 (Jan 8 12:00 low) and 3058.65 (Jan 9 12:00 low). So ~3055-3058 is the swing low / support zone.

• From that low ~3055, price bounced and consolidated. Jan 10 shows very low volume (4299, 3761, 4166...) — a quiet, low-liquidity drift/consolidation between ~3078 and ~3103.

• Jan 11-12: Slight recovery, price pushed up to 3171.54 (Jan 12 00:00 high), then faded back. Current price 3121.90.

Current structure:

• The big picture from the 3308 top is a downtrend, but the last several days (Jan 9-12) look like a basing/consolidation range roughly 3055 (low) to 3171 (high), with a midpoint around 3110-3115.

• Current price 3121.9 sits right in the middle of this range.

• Recent attempt to break above 3171 failed (Jan 12 00:00 hit 3171.54 then closed 3152, then dropped to 3115/3121). The last candle (Jan 12 16:00) opened 3130, hit 3146, dropped to 3084, closed 3121.9 — a wide-range indecision candle with a long lower wick, closing near the open. Slightly constructive (rejected the lows at 3084) but no clear direction.

Key levels:

• Resistance: 3171 (recent swing high), then 3220-3229 (prior structure), then 3308 (major top).

• Support: 3084-3090 (recent lows / wick support), then 3055-3058 (swing low base).

• Mid-range pivot: ~3110-3115.

Volume read:

• Big sell volume on the down candles (50177 on the 3054 low candle, 40008 on the 3144 break). Buy volume on bounces is more modest. The Jan 12 00:00 up candle had decent volume (26231) but got faded.

Trend assessment:

• Higher timeframe bias is mildly bearish/neutral after the rejection from 3308 and the failure at 3171. But we have a clear, well-defined support base at 3055-3084 that held twice. Price is now sitting mid-range.

Strategy choice:
Given we're in a defined consolidation range (3055-3171) with current price at midpoint (3122), the highest-probability play is mean reversion at range extremes rather than chasing mid-range. Buying at the bottom of the range (near 3084-3090, with the swing low 3055 as protection) toward the range high is favorable R. Going long right at 3122 (mid-range) is poor R because both targets and stop are roughly equidistant.

Best setup: a mean-reversion LONG with entries staggered into the lower part of the range. First entry just below current price / near the recent wick support (~3090), DCA near the deeper support (~3060). Stop below the structural swing low (~3044, giving room beneath 3054). Targets at mid-range (3122 area is already here, so use 3145), then 3171 (range high), then an extended target if range breaks toward 3220.

Let me set:

• Entry 1: 3090 (recent support/wick zone)

• Entry 2 (DCA): 3062 (just above swing low base 3055-3058)

• SL: 3043 (below the 3054.93 swing low, buffer ~0.35%)

• Targets:
TP1: 3128 (back to mid-range, quick scalp profit)
TP2: 3158
TP3: 3171 (range high)
Possibly TP4: 3205 if range expands.

• TP1: 3128 (back to mid-range, quick scalp profit)

• TP2: 3158

• TP3: 3171 (range high)

• Possibly TP4: 3205 if range expands.

• TP1: 3128 (back to mid-range, quick scalp profit)

• TP2: 3158

• TP3: 3171 (range high)

• Possibly TP4: 3205 if range expands.

Risk/reward check from entry 1 (3090), SL 3043: risk = 47 points (1.52%).

• TP1 3128 = +38 (0.8R)

• TP2 3158 = +68 (1.4R)

• TP3 3171 = +81 (1.7R)

• With DCA at 3062 the average is better.

This is a solid range mean-reversion setup. Support has held twice, defined risk below swing low.

Conviction: moderate. The range is clear but HTF is mildly bearish and a range breakdown is possible. I'll set conviction ~0.55. Amount = 3% * 0.55 ≈ 1.65%.

Direction: LONG (buy the range support).

Let me finalize target percentages summing to 100%: weight earlier targets more since mid-range fills first. TP1 40%, TP2 30%, TP3 30%.

Trigger-BE-Target: 2 (activate breakeven after TP2, since TP1 is near entry/mid-range and we want the DCA structure protected after a solid move). Actually with DCA, BE after target 2 makes sense.

## Thought summary

ETH/USDT printed a local top at 3308 (Jan 6) and then sold off sharply on heavy volume, carving out a swing-low base at 3055-3058 that has held twice (Jan 8 and Jan 9 lows). Since then price has been consolidating in a defined range between roughly 3055 (support) and 3171 (resistance), with low-volume drift on Jan 10 indicating exhaustion of sellers. The last 4h candle (3130 open, 3084 low, 3121.9 close) is a wide indecision candle with a long lower wick, showing rejection of the lows — mildly constructive.

Current price 3121.9 sits squarely in the middle of the range, which gives poor risk/reward for a market entry in either direction. The cleaner, higher-expectancy play is a mean-reversion LONG positioned at the lower part of the range, where structure offers defined risk just below the 3055 swing low.

Plan: scale into longs near the wick-support at 3090 and add near the base at 3062. Stop below the structural swing low at 3043 (invalidates the range). Targets ladder back up through the mid-range (3128), into 3158, and to the range high at 3171. HTF bias is mildly bearish (rejection from 3308, failure at 3171), so conviction is moderate and the position is sized accordingly. Breakeven activates after the second target to protect the averaged entry.

Entries: 3090 / 3062. Targets: 3128 / 3158 / 3171. Stop: 3043.

## Signal

```
/place MT
Coin: #ETH/USDT
Leverage: -1
Direction: LONG
Entry: 1) 3090 2) 3062
Target: 1) 3128/40% 2) 3158/30% 3) 3171/30%
Trigger-BE-Target: 2
Moving-Stop-Loss: 0
SL: 3043
Amount: 1.65%
Confirmation: 0
Force Open: 0
Conviction: 0.55
```