## Reasoning

Let me work through the BTC/USDT 4h data and chart.

Price action overview:

• From Jan 21 to Jan 24, BTC consolidated in a range roughly 88,500–90,600, with a slight downward drift. Highs around 90,600, support around 88,500-89,000.

• Jan 25 16:00 saw a sharp breakdown candle: open 88,453, low 86,196, close 86,493 (large red bearish candle on high volume 1866). This is a clear capitulation/flush.

• The low of the whole range was 86,081 (Jan 25 20:00).

• From there, a recovery: Jan 26 onward price climbed back, bottoming the dip and recovering to ~89,000-90,600 by Jan 28 (high 90,600 on Jan 28 16:00).

• Then Jan 29 00:00 a big red candle: open 89,300, low 87,707, close 88,054 (volume 1159), followed by minor recovery and now sitting at 87,846 (current).

So we have:

• A failed retest of the 90,600 resistance on Jan 28 (double top with Jan 21-22 highs around 90,590/90,600).

• Rejection from 90,600 and a sharp drop back to ~87,700-88,000.

• Currently at 87,846, in the lower-mid part of the range.

Key levels:

• Major resistance: 90,500-90,600 (double top region).

• Mid resistance: 89,000-89,500 (recent breakdown / pivot zone).

• Support: 87,700 (recent Jan 29 low), then 87,000-87,045 (Jan 27 low area), then 86,500/86,081 (capitulation low).

Current structure: After the rejection at 90,600 and a strong impulsive red candle on Jan 29, momentum is bearish short-term. Price is below the 89,000-89,500 pivot. We're at 87,846, just above the 87,700 recent low.

Trade thesis options:

• SHORT on a bounce back into the 88,500-89,200 resistance, targeting the 87,000 and 86,500 lows. This aligns with the trend (lower high formed at 90,600 then 90,600 rejection, bearish daily momentum).

• LONG at support 87,700/87,000 expecting a bounce.

Given the rejection from a clear double top (90,600) and the strong bearish impulse candle, the higher-probability setup is a SHORT on a retracement back to resistance. The market just got rejected and is rolling over. Selling the bounce into 88,600-89,200 gives a good R:R with a stop above 89,600 (above the structure that would invalidate the lower high) and targets at the prior lows.

However, current price is 87,846, and a short entry would be best at a bounce. Let me set:

• Entry 1: 88,550 (retest of the breakdown / mid resistance)

• Entry 2 (DCA): 89,200 (deeper into resistance, near pivot)

• SL: 89,750 (above the 89,630 high cluster and recent pivot, below the 90,600 top — invalidates the short-term lower high momentum)

Wait, I should make SL clearly above structure. The Jan 29 candle high was 89,345 and the recovery before was 89,892 (Jan 28 20:00). 90,600 is the major top. A stop at 90,000 would be safer (above the round number and the 89,892 swing high). Let me use 90,050.

Actually for a tighter R:R, with DCA at 89,200, SL needs to be comfortably above. The swing high cluster: 89,892 (Jan 28 20:00), then 90,600. Placing SL at 90,050 sits above 89,892 swing and below the 90,600 top — reasonable invalidation.

Targets:

• TP1: 87,000 (Jan 27 low / psychological)

• TP2: 86,500 (near capitulation recovery zone)

• TP3: 86,100 (the absolute range low at 86,081)

Let me compute R:R with average entry. If we get both fills: avg entry = (88,550 + 89,200)/2 = 88,875. SL 90,050 → risk = 1,175 from avg.
TP1 87,000 → reward 1,875 (1.6R), TP2 86,500 → 2,375 (2.0R), TP3 86,100 → 2,775 (2.36R).

That's a solid R profile for a trend-continuation short after a double-top rejection.

Conviction: The double top rejection + bearish impulse is a decent setup, but BTC has been ranging and choppy (lots of mean reversion bounces from the 86k area). The risk is another bounce off support. I'd rate conviction moderate ~0.55. Amount = 3% * 0.55 ≈ 1.65%.

Direction: SHORT.

Let me finalize entries. First entry at 88,550 requires price to bounce ~700 from current 87,846. That's reasonable given the choppiness. DCA at 89,200.

Trigger-BE-Target: after TP1 (first target) activate breakeven = 1. Given two entries, maybe set to 1 so first target locks in. I'll set 1.

Target distribution: TP1 50%, TP2 30%, TP3 20%.

## Thought summary

On the 4h chart, BTC printed a double top at ~90,600 (Jan 21-22 and again Jan 28), and was firmly rejected. The Jan 29 00:00 candle was a strong bearish impulse (open 89,300 → low 87,707, close 88,054) on elevated volume, breaking back below the 89,000-89,500 pivot zone. This confirms a short-term lower high and bearish momentum. Price now sits at 87,846, in the lower-mid of the range.

This is bearish for the 4h timeframe: failed retest of major resistance + impulsive breakdown below the pivot. The cleaner setup is therefore selling the bounce (trend continuation short) rather than chasing the dip.

Plan: Short into the 88,550-89,200 resistance/pivot zone (where the prior breakdown occurred). DCA second entry deeper at 89,200. Stop at 90,050 — above the 89,892 swing high and below the 90,600 double top, so a break there invalidates the lower-high thesis. Targets stack on the prior lows: 87,000 (Jan 27 low), 86,500, and the range low 86,100.

R:R with both fills (avg entry 88,875, risk 1,175): TP1 ≈1.6R, TP2 ≈2.0R, TP3 ≈2.36R. The main risk is the persistent choppiness and mean-reversion bounces off the 86k zone, so conviction is moderate (0.55), sizing 1.65%.

## Signal

```
/place MT
Coin: #BTC/USDT
Leverage: -1
Direction: SHORT
Entry: 1) 88550 2) 89200
Target: 1) 87000/50% 2) 86500/30% 3) 86100/20%
Trigger-BE-Target: 1
Moving-Stop-Loss: 0
SL: 90050
Amount: 1.65%
Confirmation: 0
Force Open: 0
Conviction: 0.55
```