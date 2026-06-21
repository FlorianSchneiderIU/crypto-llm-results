## Reasoning

Let me work through the 4h data for BTC/USDT.

Price action context:

• Strong rally from ~91,000 (Jan 12-13) up to a high of 97,958 (Jan 14 20:00). That was the swing high / local top.

• After the top, price chopped sideways/down: a clear distribution range between ~95,000-97,200 from Jan 15 to Jan 18.

• Then a decisive breakdown on Jan 18 20:00: candle from 95,380 open dropping to 93,617 low, closing 93,674 — large bearish candle with elevated volume (458 vs prior ~200s).

• Followed by continuation down Jan 19 00:00: 93,673 → 91,926 low, closing 92,690. Big bearish candle, volume 1028 (highest in recent session). This is impulsive selling.

• Since then, weak bounce: 92,841 → 93,191 → 93,069 → 93,107, but failed to reclaim 93,400. Then rolled over again: Jan 19 20:00 dropped to 92,135 low, closing 92,626. Current candle 92,626 → 92,435 close, making lower lows.

Structure read:

• The market topped at ~97,958 and has put in a series of lower highs (97,958 → 97,191 → 97,149 → 97,086 → 95,860 → 95,595 → ...) and now lower lows after breaking the 95k support.

• The 95,000-95,200 area was a strong support/consolidation floor for ~3 days; it broke decisively. That broken support becomes resistance.

• Recent swing low is 91,926 (Jan 19 00:00). Price bounced but the bounce is corrective/weak, currently fading toward that low again.

• Current price 92,435 is near the lower part of the recent range, above the 91,926 low.

Bias: Bearish. We have a clear breakdown of a multi-day range with strong volume, lower highs, lower lows. The bounce is weak and failing. This favors a short on a retrace, or a breakdown continuation below 91,926.

Two strategy options:

• Trend-following short on retest of broken support / lower-high zone. The bounce region 93,100-93,400 (recent failed highs) and deeper 94,200-94,600 are resistance. A sell into a bounce toward 93,100-93,400 makes sense with SL above the structure.

• Mean reversion long off 91,926 — but fighting the dominant bearish momentum after a high-volume impulse is lower probability. I'll avoid.

I'll go short. Entries:

• The market is at 92,435, near recent low. I want to sell into a bounce. Place first entry slightly above current at the immediate resistance ~92,900-93,100 (where the bounce stalled). DCA higher at the stronger lower-high / broken-support zone ~93,800 and ~94,500.

Let me set:

• Entry 1: 92,900 (immediate minor resistance / bounce zone)

• Entry 2: 93,700 (mid resistance, just below the failed bounce high 93,405)

• Entry 3: 94,500 (broken support retest, near 94,508-94,686 area)

Average entry roughly: (92,900+93,700+94,500)/3 = 93,700.

Stop loss: Above the broken support structure and the recent lower-high cluster. The last meaningful resistance shelf is ~95,000-95,300 (old support floor). A close back above 95,000 invalidates the breakdown. Put SL at 95,450 (above the 95,380/95,519 wick zone). This gives room above the broken-support-turned-resistance.

Targets (downside):

• TP1: 91,950 — just above the recent swing low 91,926 (take partial before that obvious level).

• TP2: 91,000 — round number / prior consolidation base from Jan 12.

• TP3: 90,128 — prior 4h low (Jan 12 12:00 low 90,128).

• TP4: 89,000 — extension target.

Risk/reward check from avg entry 93,700:

• Risk to SL 95,450 = 1,750.

• Reward to TP1 91,950 = 1,750 (1R), TP2 91,000 = 2,700 (1.5R), TP3 90,128 = 3,572 (2R), TP4 89,000 = 4,700 (2.7R).
Good asymmetric profile, especially since first entry is near current price and the structure is clearly bearish.

Allocate percentages weighting earlier targets a bit (most reliable) but keeping good runner: TP1 35%, TP2 25%, TP3 25%, TP4 15%.

Conviction: Breakdown is clean with strong volume, clear lower highs/lows, weak bounce — fairly high conviction. But we're shorting into a possible deeper bounce and price already extended down, so I'll set conviction 0.7.

Amount = 3% * 0.7 = 2.1%.

Trigger-BE-Target: 2 (activate breakeven after TP2, since first entry is near price and we want room).

## Thought summary

BTC topped at 97,958 (Jan 14) and built a multi-day distribution range between ~95,000 and ~97,200. On the 4h, that 95k floor — which held as support for roughly three days — broke decisively on Jan 18 20:00 with an outsized bearish candle, followed by a high-volume impulse down on Jan 19 (close 92,690, low 91,926, volume 1028, the largest of the recent session). That sequence of a range breakdown plus expanding bearish volume is clearly bearish for the intraday/swing timeframe.

The subsequent bounce has been weak and corrective: price failed to reclaim 93,400 and rolled over again into a fresh lower low (92,135), now printing 92,435. We have a confirmed series of lower highs and lower lows, and the broken 95k support now acts as overhead resistance.

I'm trading this as a trend-following short, selling into the corrective bounce rather than chasing the lows. First entry sits just above price at the minor 92,900 resistance, with DCA adds at the failed-bounce zone (93,700) and the broken-support retest (94,500), giving an average near 93,700. Stop is placed at 95,450, above the broken-support-turned-resistance shelf — a 4h close back above 95k would invalidate the breakdown thesis.

Targets stair-step down to structure: 91,950 (just above the 91,926 swing low), 91,000 (round/prior base), 90,128 (prior 4h low), and 89,000 (extension). From the average entry this yields roughly 1R/1.5R/2R/2.7R. Conviction is moderate-to-high at 0.7 (clean breakdown, but shorting into an already-extended move), sizing 2.1%, breakeven activated after TP2.

## Signal

```
/place MT
Coin: #BTC/USDT
Leverage: -1
Direction: SHORT
Entry: 1) 92900 2) 93700 3) 94500
Target: 1) 91950/35% 2) 91000/25% 3) 90128/25% 4) 89000/15%
Trigger-BE-Target: 2
Moving-Stop-Loss: 0
SL: 95450
Amount: 2.1%
Confirmation: 0
Force Open: 0
Conviction: 0.7
```