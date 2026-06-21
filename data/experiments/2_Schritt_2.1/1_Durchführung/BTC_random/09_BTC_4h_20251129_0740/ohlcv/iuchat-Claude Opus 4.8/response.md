## Reasoning

Let me analyze the BTC/USDT 4h chart and data.

Price action overview:

• Nov 21 was a capitulation low: candles wicked down to 80,646 and 81,500. That's the swing low of the range.

• From there, a clear recovery: higher lows and higher highs throughout Nov 22-24, climbing from ~84k to ~88k.

• Nov 25-26 morning: consolidation/pullback between 86k-88k, holding above the rising structure.

• Nov 26 16:00: a big bullish breakout candle (86,974 -> 89,960) on elevated volume (1738). This is the impulse leg.

• Nov 27: continued up to 91,897 high, then established a tight consolidation between ~90,450 and ~92,000.

• Nov 28 12:00: a spike to 93,105 high (the local high), but it closed at 92,368 and the next candle reversed hard to 91,156 — a clear rejection / failed breakout above 93k.

• Nov 28 16:00 onward: price has been declining. 93,105 -> 91,156 -> 90,895 -> 90,688 -> 90,563 (current). This is a steady fade lower on declining volume.

Current price: 90,563.

Volume analysis:

• Volume SMA(20) is clearly declining from ~2000 down to ~1000. The recent down-move from 93k is on very LOW volume (last candles 490, 580 — among the lowest on the chart). Low-volume pullback after a strong impulse leg is typically a healthy retracement, not aggressive distribution.

• The big up-impulse on Nov 26-27 was on decent volume.

Structure assessment:

• Macro trend (multi-day): bullish. Higher lows from 80,646, strong impulse breakout above 88k, then above 90k.

• Short-term (last 24h): corrective pullback from 93,105 rejection. Price faded from 92,368 to 90,563.

• Key support zone below: the breakout area around 89,500-90,100 (Nov 26-27 breakout candle range, and Nov 27 low at 90,103). This is the immediate support. Below that, 88,200-88,500 (prior consolidation top, now support). Then the 87k area.

• Key resistance: 91,900-92,000 (multiple rejections), then 93,105 (the local high).

Trade decision:
The dominant structure is bullish (strong uptrend off the Nov 21 low). The current pullback is on declining volume, suggesting profit-taking rather than reversal. The most favorable, high-probability setup is to buy the dip into the breakout-retest support zone.

Current price 90,563 is sitting right at the top of the support band. I'd prefer to enter slightly lower — into the 90,100-89,600 retest zone where the breakout occurred. A LONG with scaled entries:

• Entry 1: 90,100 (Nov 27 low / round-number support, just below current)

• Entry 2 (DCA): 89,500 (the breakout candle midpoint / impulse origin)

• Entry 3 (DCA): 88,400 (deeper retest into prior consolidation, strong support)

Stop loss: needs to be below the structural support. The 88,200 level is the key. If price breaks below 88,000 decisively, the bullish retest thesis is invalidated and we'd be looking at a deeper move toward 87k. I'll set SL at 87,650 — below the 88,053/88,255 support cluster and the Nov 24 swing area, giving room beyond the deepest DCA.

Targets (LONG):

• TP1: 91,400 (reclaim of mid-consolidation, just under resistance) — take chunk here

• TP2: 91,900 (the resistance cluster top)

• TP3: 93,000 (just under the local high 93,105)

• TP4: 94,500 (extension on breakout continuation)

Let me check risk/reward. Average entry roughly (90,100 + 89,500 + 88,400)/3 ≈ 89,333. SL 87,650 → risk ≈ 1,683. First meaningful target 91,400 → reward ≈ 2,067 from avg. R on full structure to TP3/TP4 is well above 2-3R. The trend is up and pullback is low-volume, so winrate on a retest-long is favorable. This is a good Winrate*R setup.

Conviction: The trend is clearly bullish and the pullback is healthy (low volume), but we are buying into a short-term downtick and there was a clear 93k rejection, so there's some short-term downside momentum risk. I'll set conviction at 0.7.

Amount: 3% * 0.7 = 2.1%.

BE trigger: after TP1 (set to 1)... but with multiple DCA I'll set Trigger-BE-Target to 2 to let it breathe after second target given scaled entries. Actually to protect, I'll use 1.

Strategy: trend-following pullback / breakout-retest long.

## Thought summary

BTC/USDT 4h is in a clean bullish structure off the Nov 21 capitulation low (wicks to 80,646/81,500), printing higher lows and higher highs into a strong Nov 26-27 impulse breakout that cleared 88k and then 90k. Macro/swing bias = bullish.

Short-term: price spiked to the local high 93,105 (Nov 28 12:00) but was immediately rejected (closed 92,368, next candle dumped to 91,156). Since then it has faded steadily to the current 90,563. Crucially, this pullback is occurring on sharply declining volume — the last few 4h candles (490, 580) are among the lowest on the chart, and Vol SMA(20) is rolling from ~2000 toward ~1000. That pattern reads as profit-taking / orderly retracement rather than distribution — bullish for a continuation thesis.

Plan: trend-following long on a retest of the breakout zone. Immediate support sits at 90,100 (Nov 27 low / round number), with the impulse origin near 89,500 and a deeper prior-consolidation support at 88,200-88,500. I'll scale entries into 90,100 / 89,500 / 88,400. Invalidation is a decisive break below the 88,000-88,200 support cluster, so SL goes to 87,650.

Targets ladder back into the overhead supply: 91,400 (mid-consolidation reclaim), 91,900 (resistance top, repeated rejections), 93,000 (just under the local high), and 94,500 (breakout extension). Average entry ≈ 89,300 vs SL 87,650 gives ~1,680 risk, with first target ~2,070 reward and the full ladder well beyond 2-3R — a favorable Winrate*R.

Bearish caveat keeping conviction moderate: we are buying into active short-term downside momentum following a clear 93k rejection; only a decisive 88k break kills the setup. Conviction 0.7, amount 2.1%.

## Signal

```
/place MT
Coin: #BTC/USDT
Leverage: -1
Direction: LONG
Entry: 1) 90100 2) 89500 3) 88400
Target: 1) 91400/30% 2) 91900/25% 3) 93000/25% 4) 94500/20%
Trigger-BE-Target: 1
Moving-Stop-Loss: 0
SL: 87650
Amount: 2.1%
Confirmation: 0
Force Open: 0
Conviction: 0.7
```