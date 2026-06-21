## Reasoning

Let me analyze the 4h data for BTC/USDT, current price 70086.

Price history overview:

• Started high at ~74458 on Mar 18, then declined steadily.

• Major low formed Mar 22-23 around 67356 (low of 1774209600000 candle) and 67445.

• Strong reversal candle on Mar 23 08:00: open 68333, high 71493, close 70114 — huge volume (1651), a clear bullish reversal/absorption candle. Followed by another high-volume candle (1751) reaching 71811.

• Since then price has been ranging roughly 69300–71958.

• Recent action: Mar 25 saw a push to 72016 then rejection back to ~70800-71300. Mar 26 candles show fading: 71329 -> 70903 -> current 70086 with last candle low 69800.

So we have:

• Range support: ~67356-67900 (swing low)

• Mid support: ~69300-69500 (multiple touches: Mar 19, Mar 20, Mar 24 lows ~69288-69514)

• Resistance: ~71800-72016 (rejected twice Mar 23 and Mar 25)

• Current price 70086 sitting mid-range, just pulled back from the 72k rejection.

Structure: After the capitulation low at 67356 and strong reclaim, the market is in a recovery range. We have higher lows on a micro basis (67356 -> 69288 -> ... ) but recent rejection at 72k. Price is now mid-range and slightly weak (last candle closed at lows 70086, dropping from 70908).

Trade idea options:

• Long at mid-support ~69400-69500 expecting bounce back to range high 71800. This aligns with buying the demand zone that held multiple times.

• Short the rejection at 72k — but price already dropped from there, missed.

Given current price 70086, a long on a dip to the 69300-69500 demand zone offers good R:R. The zone has held 3+ times. Stop below the swing structure ~68800 (below 69288 lows but above 68232/67356 deeper). Actually to be safe, place SL below 68100 (below the Mar 22 low cluster 68117-68232) to avoid being too tight. But that widens risk. Let me think about cleaner SL.

The 69288-69514 zone is key. If it breaks, next is 68117-68232, then 67356. A stop just under 68900 would be reasonable but risky as 68900 is within noise. Better SL below 68100 (gives room) — but reduces R.

Let me define entries:

• Entry 1: 69850 (near current, slight dip)

• Entry 2 (DCA): 69400 (demand zone)

Targets:

• T1: 70900 (mid resistance, prior closes)

• T2: 71800 (range high / rejection zone)

• T3: 72400 (range high breakout extension)

SL: below 68100, say 68050.

Let me compute R:R. Average entry if both fill ~69625. Risk to 68050 = ~1575. Reward to T2 71800 = ~2175. R ~1.38. Decent but not huge.

Alternatively tighter: place entries lower closer to zone and SL just below 68900? That's risky given 68232 lows.

Conviction: range trade in choppy mid-range, recovery intact but recent weakness. Moderate conviction ~0.5-0.6. The setup is buying demand within a recovering range, winrate decent. I'll set conviction 0.55, amount = 3% * 0.55 = 1.65%.

Direction: LONG (mean reversion buy at support within recovery range).

BE trigger after T1.

Let me finalize entries and percentages.

• T1 70900 / 40%

• T2 71750 / 35%

• T3 72400 / 25%

SL 68050.

Amount: 1.65%.

## Thought summary

On the 4h chart BTC put in a capitulation low at 67,356 (Mar 22-23) and then printed a high-volume bullish reclaim candle (1,651 vol, 68,333 → 71,493) confirming demand. Since then price has traded in a recovery range with a defended demand zone at 69,300–69,500 (tested Mar 19/20/24) and a clear supply/rejection ceiling at 71,800–72,016 (rejected twice, Mar 23 and Mar 25).

Current price 70,086 is mid-range and showing short-term weakness — the last candles faded from 70,908 to close on the lows. This favors a mean-reversion long: buy the pullback into the proven demand zone rather than chasing. Structure overall is bullish (higher low above the 67k capitulation) for the swing, but neutral/slightly bearish intraday, which is exactly why I want a dip entry plus a DCA in the demand zone instead of market.

Plan: Long with an initial entry near current 69,850 and a DCA at 69,400 (heart of the demand zone). Targets are the range mid at 70,900, the range high / rejection zone at 71,750, and a slight breakout extension at 72,400. Stop placed at 68,050 — below the Mar 22 low cluster (68,117–68,232) so a clean demand-zone failure invalidates the idea while staying above the deeper 67,356 capitulation low. Average fill ~69,625 gives roughly 1.4R to the main target.

Conviction is moderate (0.55) because this is a chop/range mean-reversion play with recent intraday weakness, not a clean trend breakout. Amount = 3% × 0.55 ≈ 1.65%.

## Signal

```
/place MT
Coin: #BTC/USDT
Leverage: -1
Direction: LONG
Entry: 1) 69850 2) 69400
Target: 1) 70900/40% 2) 71750/35% 3) 72400/25%
Trigger-BE-Target: 1
Moving-Stop-Loss: 0
SL: 68050
Amount: 1.65%
Confirmation: 0
Force Open: 0
Conviction: 0.55
```