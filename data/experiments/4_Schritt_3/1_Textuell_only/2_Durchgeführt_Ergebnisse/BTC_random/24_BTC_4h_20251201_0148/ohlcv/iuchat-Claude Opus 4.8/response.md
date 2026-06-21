## Reasoning

Let me analyze the price action carefully.

Current price: 86345.6, which is the close of the last 4h candle (2025-12-01 00:00).

Recent structure:

• From Nov 22 low ~84252, BTC rallied strongly to a peak of 93105.6 on Nov 28 12:00.

• After that peak, price began rolling over: Nov 28 16:00 candle reversed hard (open 92368, high 92375, low 90203, close 91156) — a bearish engulfing/rejection candle from 93k.

• Nov 29-30: price consolidated in a tight range 90170-91967, basically chopping sideways between ~90300 and ~91900. Lower highs forming (93105 -> 92014 -> 91967 -> 91851 -> 91623).

• Then the last candle (Dec 1 00:00) is a massive bearish breakdown: open 90360, high 90424, low 86172, close 86345. That's a ~4000 point drop (~4.5%) in a single 4h candle on the highest volume (2755) of the recent set. This broke decisively below the multi-day consolidation support around 90200-90300.

This is a clear bearish breakdown. The consolidation support (90170-90300) that held for 2+ days has been violated with strong volume and a wide-range candle. Price closed at the lows of the candle, indicating continuation pressure rather than a wick rejection/reversal.

Key levels:

• Broken support now resistance: ~90200-90400 (the consolidation floor).

• Below: Nov 22 area low ~84252, and Nov 24 low 85276, Nov 25 low 86126/86183. There's a support cluster around 85700-86200 (Nov 24-25 lows). Price is currently sitting right at/below that 86126-86183 zone (current 86345).

• Next major support: ~84252 (Nov 22 low), and round number 84000.

The current price 86345 is right in a minor support zone (86126-86183 lows from late Nov). But the breakdown momentum is strong. We could see a small bounce/retest, but the dominant bias is bearish given the impulsive breakdown candle on high volume and lower-high structure.

Strategy options:

• Short the retest (bearish continuation / trend following). Wait for a pullback toward broken support 88000-90000 area and short into resistance, targeting 84000-85000.

• Short the breakdown momentum directly.

The cleanest R:R is to short on a retest. After such an impulsive down candle, a relief bounce to retest the broken zone is common. The broken support cluster is around 88000 (mid) up to 90200-90400 (top). I'll place DCA entries to catch a retest.

Entry plan (SHORT):

• Entry 1: near current price but slightly higher to allow a small bounce — 86800. Actually, current price is 86345. A first entry could be at a modest bounce ~87200 (prior minor support that may act as resistance, also the Nov 26/25 close area ~87092-87370).

• DCA 2: 88200 (mid of broken structure, prior consolidation).

• DCA 3: 89800 (near the bottom of the old consolidation range / strong resistance).

Stop loss: above the consolidation/structure. The breakdown originated from ~90360 open. A reclaim above 90400-91000 would invalidate the bearish breakdown. I'll set SL above 91100 to be safe beyond the broken floor and a bit of the range — say 91250. That gives room above the DCA3.

Let me reconsider: if entries average around 87200/88200/89800 and SL at 91250, risk from avg ~88400 is ~2850 points.

Targets:

• TP1: 84300 (Nov 22 low / round 84k zone) — primary.

• TP2: 83000 (extension below).

• TP3: 81500 (deeper measured move). The consolidation range was ~90200 to 92000 (~1800 wide); measured move from 90200 breakdown = ~88400... already hit. Larger structure from 93105 top. Let me be reasonable: 84300, 82800, 81000.

R:R check from first entry 87200, SL 91250 (risk 4050):

• TP1 84300: reward 2900 -> 0.72R

• TP2 82800: reward 4400 -> 1.09R

• TP3 81000: reward 6200 -> 1.53R

From average entry it's better. The DCA structure improves things since deeper entries have larger reward.

Conviction: The breakdown is clear and impulsive on high volume — bearish. But shorting after a 4.5% candle risks shorting into a bounce/the support cluster at 86k. The retest entries mitigate this. I'd rate conviction moderate-high, ~0.6. Amount = 3% * 0.6 = 1.8%.

Trigger-BE-Target: 1 (move to BE after TP1).

Direction: SHORT, trend-following the breakdown.

Weighting targets: front-load a bit. TP1 50%, TP2 30%, TP3 20%.

## Thought summary

On the 4h, BTC topped at 93,105 (Nov 28) and printed a clean lower-high sequence (93,105 → 92,014 → 91,967 → 91,851 → 91,623) while consolidating in a tight 90,200–91,900 box for ~2 days. The last candle (Dec 1 00:00) is a decisive bearish breakdown: a wide-range ~4.5% drop (90,360 → 86,345) on the highest volume of the sample (2,755), closing right on its lows. This violates the multi-day consolidation floor (~90,200–90,400), flipping it to resistance — bearish for the 4h timeframe and signaling momentum continuation rather than a wick rejection.

Price is now sitting on a minor support cluster (Nov 24–25 lows 85,700–86,200). Given the impulsive nature of the drop, I expect a possible relief bounce into the broken structure, which offers a higher-quality short entry than chasing here. I'll scale shorts into the retest: first entry on a small bounce (~87,200, prior close zone), DCA into the mid-structure (~88,200) and into the old range floor / strong resistance (~89,800).

Invalidation: a reclaim of the broken box (back above ~91,100) would negate the breakdown, so SL sits at 91,250.

Targets ride the continuation toward the late-Nov support: TP1 84,300 (Nov 22 low / 84k round level), TP2 82,800, TP3 81,000 (deeper measured move). This is a bearish trend-following continuation setup with moderate-high conviction (~0.6); amount sized at 1.8%. BE activated after TP1.

## Signal

```
/place MT
Coin: #BTC/USDT
Leverage: -1
Direction: SHORT
Entry: 1) 87200 2) 88200 3) 89800
Target: 1) 84300/50% 2) 82800/30% 3) 81000/20%
Trigger-BE-Target: 1
Moving-Stop-Loss: 0
SL: 91250
Amount: 1.8%
Confirmation: 0
Force Open: 0
Conviction: 0.6
```