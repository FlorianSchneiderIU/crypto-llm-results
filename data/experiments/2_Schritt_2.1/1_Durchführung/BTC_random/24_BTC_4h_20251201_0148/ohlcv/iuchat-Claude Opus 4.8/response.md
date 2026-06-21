## Reasoning

Let me work through the data carefully.

Current price: 86345.6. This is the close of the most recent 4h candle (2025-12-01 00:00), which opened at 90360.6 and crashed to a low of 86172.8, closing at 86345.6. That is a massive bearish candle: ~4015 points drop (-4.45%) in a single 4h bar, on the highest volume of the entire dataset (2755 vs Vol SMA ~700). This is a violent, high-volume breakdown.

Context of the prior structure:

• From Nov 23-24, price rose from ~84600 to ~88300.

• Nov 26-27 saw a strong impulse up to a high of 93105 (Nov 28 12:00 candle high). That was the local top.

• After 93105, price rejected hard and chopped down/sideways: 91xxx region from Nov 28 to Nov 30, building a range roughly 90170 - 92000.

• The Nov 30 20:00 candle started rolling over (close 90365), and then the Dec 1 00:00 candle obliterated support, dropping to 86172.

Key levels:

• Recent consolidation support was ~90170-90300 (multiple touches Nov 29). That has now been broken decisively.

• The crash went straight through the entire Nov 24-26 congestion zone (86000-88500) in one candle.

• Below current price, the next meaningful support is the Nov 23 area ~84252-84744 (the origin of the prior leg up). Also psychological 85000 and 84000.

• Above, broken support becomes resistance: 87000-87500 (prior congestion), then 88000, then 90000-90300.

Volume analysis: The breakdown candle prints the largest volume in the dataset. High-volume breakdowns generally indicate genuine distribution/liquidation rather than a fakeout, suggesting continuation lower or at least a retest from below before any recovery.

Momentum: This is a clear trend reversal from the uptrend. We went from 93105 top to 86172 low — roughly -7.5% peak to trough. The market is in strong bearish momentum.

Strategy options:

• Short continuation (trend following the breakdown): Enter on a retest of broken support (87000-87500 region) targeting lower (85000, 84200). Risk: chasing after a 4% candle, possible bounce first.

• Long mean reversion: After such a violent capitulation candle on max volume, there is often a relief bounce. The candle is hitting a prior support zone (84200-85000 not yet reached, but 86000 psychological). However, catching a falling knife against high-volume breakdown is dangerous without confirmation.

Given the constraint to maximize Winrate * R and produce a setup that works without further confirmation:

The dominant, highest-probability read here is bearish continuation. The structure broke a multi-day range on record volume. The cleanest trade is a SHORT on a retest of the broken support/resistance flip zone. The price often bounces to retest the breakdown area (87000-88000) before continuing down.

Plan a short with DCA entries on the retest:

• Entry 1: 87000 (immediate broken-support retest / current bounce area)

• Entry 2: 88000 (deeper retest into prior congestion)

• This gives a good average around the breakdown zone.

Stop loss: Above the consolidation that broke and above the round 90000. A logical invalidation is reclaiming the broken range. I'll put SL above 89600 (above the 89218 wick and below 90000 round, but to be safe place it above ~89600 — actually the breakdown candle opened 90360, reclaiming 90000+ fully invalidates the short). I'll set SL at 90100, above the round number 90000 and above the recent lower-high structure. This keeps risk defined: from avg entry ~87500 to SL 90100 = ~2600 points risk.

Targets (downside):

• TP1: 85300 (psychological 85000+ zone, partial)

• TP2: 84300 (Nov 23 origin support)

• TP3: 83200 (extension below the structure)

Risk/reward check from avg entry ~87500:

• Risk to 90100: ~2600

• TP1 85300: ~2200 (≈0.85R)

• TP2 84300: ~3200 (≈1.2R)

• TP3 83200: ~4300 (≈1.65R)

But note current price is 86345, already below entry 1 of 87000. For a short, entries above current price are limit/DCA-style retest entries — this is fine; we want to sell into a bounce. The trigger is a retest. This works without further confirmation as resting limit shorts.

Conviction: The breakdown is clear and high-volume (bearish), favoring continuation. But shorting after a 4.5% drop risks entering right before a relief bounce, and we are placing entries above for the retest which mitigates that. Overall moderate-high conviction. I'll set conviction 0.6. Amount = 3% * 0.6 = 1.8%.

Trigger-BE-Target: 1 (move to breakeven after TP1).

Direction SHORT.

Let me finalize percentages across 3 targets: 40% / 35% / 25%.

## Thought summary

BTC just printed a violent, record-volume breakdown on the latest 4h candle: open 90360, low 86172, close 86345 (-4.4% in one bar, volume 2755 vs Vol SMA ~700). On the chart this candle slices straight through the entire Nov 24-26 congestion (86k-88.5k) and breaks the multi-day range support at 90170-90300 that had held since Nov 29. The local top was the 93105 high on Nov 28, so this is a confirmed trend reversal off the highs — strongly bearish on the 4h.

The record volume on the breakdown signals genuine distribution/liquidation rather than a stop-hunt wick, which favors continuation lower, possibly after a relief retest of the broken zone. Broken support flips to resistance at 87000-88000, with the prior range floor at 90000-90300 acting as the structural invalidation.

Strategy: bearish trend-following / breakdown continuation. Rather than chasing the candle, I place resting limit shorts into a retest of the broken support-turned-resistance zone (87000 and 88000) to get a better average and improve R. Stop sits above the round 90000 / broken range floor at 90100 — a reclaim there fully invalidates the breakdown. Targets step down through the 85000 psychological zone, the Nov 23 origin support at 84300, and an extension toward 83200.

Average entry ~87500 gives roughly 2600 pts risk to SL, with TP2/TP3 offering ~1.2-1.65R. Conviction moderate-high (0.6) given the clean, high-volume structural break, tempered by the risk of a sharp relief bounce after such an extended single-bar move. Amount = 3% * 0.6 = 1.8%.

## Signal

```
/place MT
Coin: #BTC/USDT
Leverage: -1
Direction: SHORT
Entry: 1) 87000 2) 88000
Target: 1) 85300/40% 2) 84300/35% 3) 83200/25%
Trigger-BE-Target: 1
Moving-Stop-Loss: 0
SL: 90100
Amount: 1.8%
Confirmation: 0
Force Open: 0
Conviction: 0.6
```