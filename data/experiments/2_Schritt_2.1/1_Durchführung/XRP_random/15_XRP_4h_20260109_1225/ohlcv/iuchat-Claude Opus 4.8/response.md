## Reasoning

Let me work through the XRP/USDT 4h data and chart.

Price action overview:

• Strong uptrend from ~1.84 (Jan 1) to a peak of 2.4166 (Jan 6 00:00). That's a ~31% rally over ~5 days.

• After the 2.4166 high, price reversed sharply. Big distribution: 2.348 -> 2.205 (the large red candle on Jan 6 16:00 with massive volume 10.4M, the biggest volume bar in the dataset). This is a clear bearish reversal / blow-off top with climactic volume.

• Since the top, we have a clear downtrend: lower highs and lower lows. 2.4166 -> 2.3995 -> 2.3204 -> 2.2911 ... down to a low of 2.066 (Jan 8 12:00 area), then a bounce/consolidation around 2.10-2.14.

• Current price 2.11742.

Recent structure (Jan 8 - Jan 9):

• Low at 2.066 (Jan 8 08:00 low 2.08137, but the labeled low 2.0663 is the wick). Actually the low candle: Jan 8 04:00 low 2.097, Jan 8 08:00 low 2.08137. The 2.0663 label on chart marks the local bottom wick.

• After the low, price bounced and is consolidating in a range ~2.08 - 2.17.

• Last candles: 2.135 -> 2.120 -> 2.102 -> 2.117. Last candle Jan 9 12:00: open 2.1029, high 2.16173, low 2.07923, close 2.11742. Big range candle (wicked both sides), closing roughly mid. Volume picking up (5.3M).

Trend assessment:

• Macro (whole chart): was bullish, now in correction after blow-off top.

• 4h trend since Jan 6: bearish (lower highs, lower lows) but appears to be stabilizing / basing in the 2.07-2.17 zone over the last ~1.5 days.

• The 2.066-2.08 zone has held as support twice. The 2.16-2.17 zone is resistance (multiple rejections: 2.1663, 2.1692).

Key levels:

• Support: 2.080 / 2.066 (recent lows), then 2.006-2.018 (prior consolidation breakout zone).

• Resistance: 2.135-2.140, 2.166-2.169, then 2.20-2.23, then 2.29.

Setup options:

• Mean reversion long off the 2.07-2.08 support zone targeting the range top 2.16-2.17. The current candle dipped to 2.079 and recovered to 2.117 — support is holding. This range trade has decent R if entered near support.

• Short the range top / continuation of downtrend, but price is mid-range now (2.117) and momentum stalling on downside, basing — shorting here is mediocre R.

Given the downtrend has stalled and we have a clear, twice-tested support at 2.066-2.08 with a strong rejection wick on the last candle (low 2.079, close 2.117), the higher-probability play is a mean-reversion long from the support zone. Entry near current price with a DCA lower toward 2.085, target the range high 2.16, then 2.20.

Entries:

• Entry 1: 2.105 (near current, slight dip)

• Entry 2 (DCA): 2.086 (just above the 2.079/2.066 support wicks)

Stop loss: below the structural support. Recent low wick 2.066; give buffer below to ~2.045. That protects against support break.

Targets:

• TP1: 2.140 (intra-range resistance / mid)

• TP2: 2.166 (range top)

• TP3: 2.198 (toward 2.20 supply)

Let me compute R roughly. Avg entry if both fill ~2.0955. SL 2.045 -> risk ~0.0505.

• TP1 2.140 -> +0.0445 (~0.88R)

• TP2 2.166 -> +0.0705 (~1.4R)

• TP3 2.198 -> +0.1025 (~2.0R)
Weighted reasonable. Given range-bound nature and the fact this is counter to the recent 4h downtrend (mean reversion), conviction is moderate. I'll set conviction 0.5.

Amount = 3% * 0.5 = 1.5%.

Trigger-BE-Target: 1 (move to BE after TP1, sensible in a range trade).

This is a reasonable favorable setup. I'll provide a long signal.

## Thought summary

XRP/USDT 4h printed a textbook blow-off top: a strong impulsive rally from 1.84 to 2.4166 (Jan 6) capped by a climactic distribution candle on Jan 6 16:00 (close 2.205 on the dataset's largest volume bar, 10.4M). That signaled exhaustion and kicked off a corrective leg lower marked by clean lower highs and lower lows (2.4166 → 2.3995 → 2.3204 → 2.2911) into a swing low at 2.066–2.08.

Over the last ~1.5 days the downtrend has stalled and price is basing in a 2.07–2.17 range. The 2.066/2.08 support has been tested twice and held; the most recent 4h candle wicked down to 2.079 and recovered to close at 2.1174, a bullish rejection of support. Range resistance sits at 2.135–2.140 and the range top 2.166–2.169 (rejected twice), with heavier supply at 2.20–2.23.

This is a mean-reversion long off the lower edge of the range. It is counter to the prevailing 4h corrective trend, so I keep conviction moderate. I want to buy near the support zone, scaling lower toward 2.086, target the range mid/top, and cut if the 2.066 floor gives way.

Entries: 2.105, DCA 2.086 (avg ~2.0955).
Targets: 2.140 (range mid), 2.166 (range top), 2.198 (sub-2.20 supply).
Stop: 2.045, below the 2.066 swing low with buffer (~2.4% from avg entry; R ≈ 0.9 / 1.4 / 2.0 to the three targets).
Move stop to breakeven after TP1.

## Signal

```
/place MT
Coin: #XRP/USDT
Leverage: -1
Direction: LONG
Entry: 1) 2.105 2) 2.086
Target: 1) 2.140/40% 2) 2.166/35% 3) 2.198/25%
Trigger-BE-Target: 1
Moving-Stop-Loss: 0
SL: 2.045
Amount: 1.5%
Confirmation: 0
Force Open: 0
Conviction: 0.5
```