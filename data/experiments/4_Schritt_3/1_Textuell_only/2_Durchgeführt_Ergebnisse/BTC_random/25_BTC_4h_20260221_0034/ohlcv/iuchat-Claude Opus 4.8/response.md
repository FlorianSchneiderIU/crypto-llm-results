## Reasoning

Let me analyze the 4h data for BTC/USDT. Current price 67664.5.

Let me identify the key structure:

• Major swing high: 70973.6 (Feb 15 08:00), with a strong rejection. Price topped out around 70900-70970 on Feb 15.

• After the top, price sold off: 70298 -> 69099 -> 68290, a clear distribution and breakdown.

• Recent swing low: 65636.5 (Feb 19 12:00) and 65857.9 (Feb 18 16:00). So there's a support zone around 65640-65860.

• Another important low: 66049/66178 area (Feb 18 20:00).

Recent action (last ~10 candles from Feb 19 12:00 onward):

• 66403, 67050, 66998, 67365, 67822, 67324, 67582, 67646, 68020, 67664.

• This is a recovery/consolidation. Price bounced off the 65636 low and is now grinding up. It made higher lows: 65636 -> 66453 -> 66944 -> 67117 -> 67284 -> 66453 -> 66950 -> 67520 -> 67538.

So short-term structure is bullish recovery — higher lows being formed. Price reclaimed 67500-68000 zone. The 68000-68340 area is now near-term resistance (multiple rejections: 68313, 68079, 68234, 68090). Above that 68469-68979.

The bigger picture: After topping at ~71000, BTC dropped to 65636 and is now mid-range. We're at 67664, roughly the middle of the 65636-70970 range.

Range analysis:

• Range high: ~70970

• Range low: ~65636

• Mid: ~68300

• Current 67664 is just below mid.

Short term bias: bullish recovery from the lows with higher lows on the 4h. Momentum building. The last candle pulled back slightly (68020 -> 67664) — a normal pullback within the uptrend.

Strategy options:

• Trend following long on the recovery, buying the pullback. Entry near current 67664 with a DCA lower near the higher-low support around 66950-67100. SL below the recent structural support cluster (66453/66345) or below the 65636 swing low for safety.

• Mean reversion short at range high (~70970) — too far, not actionable now.

I'll go with a long. Recovery off 65636 low, higher lows on 4h, holding above 67500.

Entry 1: 67664 (current, on the pullback)
Entry 2 (DCA): 67050 (prior higher-low and breakout area)
Entry 3 (DCA): 66450 (deeper higher-low support)

Targets:

• TP1: 68300 (range mid / immediate resistance)

• TP2: 69050 (next resistance, prior consolidation)

• TP3: 69850 (prior swing area)

• TP4: 70500 (toward range high)

Stop loss: below 65636 swing low, give some buffer -> 65350. That's a fairly wide stop but the DCA structure lowers the average entry. Actually let me reconsider. If I want a tighter, higher-conviction setup, I could put SL below 66345 (the Feb 19 swing low cluster) at ~66150. But the most recent significant low at 65636 is the structural invalidation. If price breaks 65636, the recovery thesis is dead. I'll use 65350 to be safe below that.

Risk/reward check with single entry 67664, SL 65350: risk = 2314.

• TP1 68300: reward 636 -> 0.27R

• TP2 69050: 1386 -> 0.6R

• TP3 69850: 2186 -> 0.94R

• TP4 70500: 2836 -> 1.22R

With DCA filling, average entry lower improves R. If average entry ~67050 (assuming fills), risk to 65350 = 1700.

• TP3 69850: 2800 -> 1.65R

• TP4 70500: 3450 -> 2R

Conviction: This is a moderate setup. The recovery is real (higher lows), but we're in the middle of a range, not at a strong demand zone, so entering at mid-range has chop risk. I'd rate conviction ~0.5-0.55. The DCA entries help. Amount = 3% * 0.5 = 1.5%.

Let me weight targets so most exit happens before the harder resistance (range high is heavy). Front-load: TP1 30%, TP2 30%, TP3 25%, TP4 15%.

Trigger-BE-Target: 2 (after TP2 fills, move to breakeven, since the average entry with DCA needs cushion).

This is a reasonable trend-continuation long buying the dip in the recovery leg.

## Thought summary

BTC on the 4h printed a swing top at ~70970 (Feb 15) and sold off into a swing low of 65636 (Feb 19). Since that low, the chart shows a clean series of higher lows (65636 → 66453 → 66944 → 67284 → 67538), which is a bullish recovery structure. Price has reclaimed the 67500–68000 zone and is currently consolidating just under range mid (~68300). The last candle (68020 → 67664) is a minor pullback inside this up-leg, offering a dip-buy entry.

Structure read:

• Bullish (short term, 4h): higher lows off 65636, momentum recovering, holding 67500.

• Resistance cluster: 68080–68340 (immediate), then 69050, 69850, and range high ~70970.

• Support: 67050 (breakout/HL), 66450 (HL cluster), and the structural invalidation at 65636.

Plan: Trend-continuation LONG buying the pullback. Primary entry at market (67664) with two DCA layers at the prior higher-low supports (67050 and 66450) to improve average price if the dip extends. Targets ladder up through the resistances toward the range high, front-loaded so most size is banked before the heavy 70k zone. Stop placed below the 65636 swing low at 65350 — a break there invalidates the higher-low recovery thesis.

Risk/reward: From the averaged entry zone the setup offers roughly 1.5–2R to the upper targets with a solid winrate given the established higher-low structure. Because we're entering near range mid (chop risk) rather than at a deep demand zone, conviction is moderate (~0.5), sizing scaled accordingly. BE activated after TP2 to protect the position once it works.

## Signal

```
/place MT
Coin: #BTC/USDT
Leverage: -1
Direction: LONG
Entry: 1) 67664.5 2) 67050 3) 66450
Target: 1) 68300/30% 2) 69050/30% 3) 69850/25% 4) 70500/15%
Trigger-BE-Target: 2
Moving-Stop-Loss: 0
SL: 65350
Amount: 1.5%
Confirmation: 0
Force Open: 0
Conviction: 0.5
```