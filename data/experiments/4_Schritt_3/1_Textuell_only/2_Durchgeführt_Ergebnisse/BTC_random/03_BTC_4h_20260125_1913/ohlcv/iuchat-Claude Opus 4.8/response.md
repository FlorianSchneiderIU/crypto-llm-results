## Reasoning

Let me analyze the 4h BTC/USDT data.

Trend context:

• The data starts at ~95,500 on Jan 17 and ends at 86,493 on Jan 25. This is a clear, sustained downtrend over the period — roughly a 9.5% decline.

• The decline came in waves: 95.5k → 92.6k (Jan 18-19 dump), consolidation around 92-93k, then another leg down to ~88k (Jan 20-21), a bounce/consolidation in the 89-90k range (Jan 21-24), and now a fresh breakdown to 86.2k low with close at 86,493.

Recent action (most important):

• From Jan 22-24 the price built a consolidation/range between roughly 88,500 and 90,300. This looked like a distribution range.

• The last candle (Jan 25 16:00) is a massive bearish candle: open 88,453, high 88,453 (no upper wick — sold from the open), low 86,196, close 86,493. Volume 1866, the highest in recent candles. This is a strong impulsive breakdown candle breaking below the prior support around 88,135 (the Jan 25 08:00 low) and the broader 88.5k floor.

• Current price 86,493 is essentially at the lows. There is a small lower wick (low 86,196 vs close 86,493) showing a slight bounce off the low.

Market structure: Clear sequence of lower highs and lower lows. Lower highs: 95,645 → 93,673 → 93,405 → 90,973 → 90,590 → 91,226 → 90,357 → 89,971 → 89,090. Lower lows confirmed. This is a textbook downtrend. No bullish structure break has occurred.

Where are we now? We just had a fresh impulsive breakdown on high volume. The candle closed near its low. In a strong downtrend, breakdown candles typically see a brief relief bounce / retest of the broken level before continuation. The broken support zone is around 88,100-88,500.

Strategy choice: Given the dominant downtrend and a fresh high-volume breakdown, the highest probability play is a trend-following SHORT on a retracement back into the broken support (now resistance). Trying to long a falling knife at the lows here is low-probability against the trend.

Short setup:

• Entry zone: a bounce back to retest the breakdown level. First entry near 87,200-87,500 (immediate small pullback), DCA near 88,200 (the broken structure low / prior support now resistance), and a deeper DCA near 89,000 (the consolidation mid / VWAP-ish region) for a better average if the bounce is stronger.

• Actually, let me be careful. Price is 86,493. A short entry should be above current price to catch a bounce. Reasonable retest levels: 87,300 (minor), 88,200 (broken support), 89,000 (range low/POC).

• Targets: continuation lower. The next round support / target zones: 86,196 (today's low) is the immediate target. Below that, psychological 85,000, then 84,000, then ~82,500. Given strong momentum, TP1 = 86,000, TP2 = 84,500, TP3 = 82,800, TP4 = 81,000.

• Stop loss: above the breakdown structure. The Jan 22-24 range high was ~90,357 and Jan 23 16:00 spiked to 91,226. A stop above the consolidation high invalidates the breakdown. I'll place SL at 90,450 — above the range high but below the 91,226 wick, balancing risk. Actually to be safe from a deeper retest wick, 90,650 is reasonable. Let me set SL = 90,650.

Risk/Reward check:

• Average entry roughly (87,300 + 88,200 + 89,000)/3 ≈ 88,167. But weighting toward first entry. Let me compute weighted with most fill at entry 1.

• If only entry 1 fills at 87,300: risk to 90,650 = 3,350. Reward to TP1 86,000 = 1,300, to TP2 84,500 = 2,800, to TP3 82,800 = 4,500. Decent R on later targets.

• Weighted average entry if all fill ≈ 88,167: risk to SL = 2,483; reward to TP2 (84,500) = 3,667, TP3 (82,800)=5,367. Good R.

Conviction: The trend is clearly bearish and the breakdown is fresh and high-volume — solid conviction for a short on a retrace. But shorting after an already-extended down move at the lows carries some risk of a sharper relief rally, and entries are above market so fills aren't guaranteed. I'll set conviction at 0.7.

Amount = 3% * 0.7 = 2.1%.

TP distribution: front-load to lock profits given counter-bounce risk: TP1 40%, TP2 30%, TP3 20%, TP4 10%.

Trigger-BE-Target: 1 (activate breakeven after TP1, given counter-trend bounce risk on entries).

## Thought summary

The 4h BTC/USDT chart is in a clean, sustained downtrend from ~95.5k (Jan 17) to the current 86.5k, printing consistent lower highs and lower lows — bearish on the higher timeframe. After a distribution range between ~88.5k and 90.3k (Jan 22-24), the latest 4h candle is a decisive high-volume breakdown: it opened at 88,453 with no upper wick, sold straight down to 86,196, and closed at 86,493 on the largest volume of the recent series. That breaks the 88.1k-88.5k support floor, flipping it into resistance. This is bearish continuation structure, not a reversal — there is no bullish structure break.

Because price is already extended at the lows, I avoid chasing the short here and instead position for a relief bounce into the broken support to short the retest (trend-following). Entries are staggered: an immediate minor pullback at 87,300, the primary retest of broken support at 88,200, and a deeper retest at 89,000 (range low / POC) for a better average if the bounce extends.

Targets follow the path of least resistance lower: TP1 86,000 (just under today's low for a quick partial), TP2 84,500, TP3 82,800, TP4 81,000. Stop loss sits at 90,650 — above the Jan 22-24 range high, so a reclaim of the range invalidates the breakdown thesis. Weighted R/R is favorable (roughly 1.5R+ to TP2 and 2R+ beyond if all entries fill). Conviction is moderate (0.7): the trend and breakdown are strong, but shorting near the lows risks a sharp relief rally and limit entries may not all fill, so I front-load the take-profits and arm breakeven after TP1.

## Signal

```
/place MT
Coin: #BTC/USDT
Leverage: -1
Direction: SHORT
Entry: 1) 87300 2) 88200 3) 89000
Target: 1) 86000/40% 2) 84500/30% 3) 82800/20% 4) 81000/10%
Trigger-BE-Target: 1
Moving-Stop-Loss: 0
SL: 90650
Amount: 2.1%
Confirmation: 0
Force Open: 0
Conviction: 0.7
```