## Reasoning

Let me analyze the DOGE/USDT data carefully.

Current price: 0.12995

Trend context (4h):

• SMA200 is at ~0.1461 and declining steadily — price is well below it. Long-term downtrend.

• SMA50 ~0.1376, SMA25 ~0.1337 — price below both. All MAs stacked bearishly (200>50>25>price).

• EMA50 0.13608, EMA26 0.13340, EMA12 0.13141, EMA5 0.13062 — price is below all major EMAs. Bearish stacking.

Price action recent:

• Big drop from ~0.150 (Dec 9-10) down to 0.1266 low on Dec 15-16. Strong downtrend leg.

• Bounce from 0.1266 low to 0.13303 high (Dec 16 12:00), then rolled back over.

• Now sitting at 0.12995, having faded from the 0.132-0.133 bounce. The last few candles: 0.13205, 0.13178, 0.13123, 0.13089, 0.13029, 0.12995. Steady grind lower — failed bounce / lower highs.

MACD: Negative (-0.00199), histogram was recovering toward zero (Dec 16-17) but turning back down again last candle (+0.000108 vs +0.000125 prior — histogram peaked and rolling over). MACD line still firmly negative and below signal recently crossed... actually MACD -0.001988 vs signal -0.002096, MACD above signal (slightly), histogram positive but shrinking. The bounce momentum is fading.

RSI: rsi6 33.5, rsi12 36.4, rsi24 38.9. All sub-50, bearish but not deeply oversold. RSI6 declined from ~53 to 33 — momentum rolling back down.

ATR14: ~0.00277 (4h). This gives us a volatility measure for stops.

Key levels:

• Resistance: 0.1330 (recent bounce high / SMA25 ~0.1337), 0.1376 (SMA50), 0.140 round number.

• Support: 0.1266 (Dec 15-16 swing low), 0.1264. Below that 0.126 round.

• Immediate: price broke back below the EMA cluster (0.131-0.136).

Assessment:
The dominant picture is bearish: price below all MAs, MAs bearishly stacked, failed bounce off 0.1266, lower highs forming, MACD negative, RSI sub-50 and rolling over. The bounce to 0.133 was sold. We're now seeing a fade with renewed downward momentum.

A trend-following SHORT aligns with the dominant structure. The recent bounce high 0.1330-0.1337 (which coincides with SMA25 and prior structure) offers a logical area to add/short into on a retrace, with SL above the SMA50/recent structure.

However, price is at 0.12995, somewhat close to the 0.1266 support. Shorting right above support is not ideal R:R. But a failed bounce continuation play targeting a break of 0.1266 toward 0.124/0.122 is viable.

Strategy: Trend-following SHORT with DCA into the bounce.

• Entry 1: current 0.1300 (market, on the failed bounce / momentum roll-over).

• Entry 2 (DCA): 0.1322 (into the EMA12/26 retest area, lower high zone).

• Entry 3 (DCA): 0.1336 (SMA25 / prior bounce high — strongest resistance).

Average entry around 0.1319 if all fill.

Stop loss: Above the SMA50 (0.1376) and recent structure high. The bounce structure high was 0.13303 on Dec 16; but if we DCA up to 0.1336, SL needs to be above that. Above SMA50 ~0.1376, place SL at 0.1382 (above SMA50 + buffer, beyond the recent consolidation top). That invalidates the bearish thesis (price reclaiming SMA50). Using ATR: 0.1336 + ~1.7*ATR(0.00277)=~0.1383. SL = 0.1382.

Targets:

• TP1: 0.1268 — just above the 0.1266 swing low (front-run the support).

• TP2: 0.1240 — measured continuation below support.

• TP3: 0.1215 — extended target, prior demand zone / round 0.12.

R:R from avg entry 0.1319: risk to 0.1382 = 0.0063. Reward to TP2 0.1240 = 0.0079, to TP3 0.1215 = 0.0104. Decent.

If only entry 1 (0.1300) fills: risk 0.0082, reward to TP1 0.0032, TP2 0.0079, TP3 0.0085. Modest. The DCA improves the average.

Conviction: The trend is clearly bearish and aligned across MAs/MACD/RSI. But price is near support which adds risk of a bounce, and the setup is a continuation rather than a clean fresh breakdown. I'd rate conviction ~0.6.

Amount = 3% * 0.6 = 1.8%.

Trigger-BE-Target: after TP1 (when first/main target hits and we're below support), move to BE. Set to 1.

This is a favorable continuation setup. I'll issue the SHORT signal.

## Thought summary

DOGE/USDT is in a clear 4h downtrend. Price (0.12995) sits below every key moving average, and the MAs are bearishly stacked (SMA200 0.1461 > SMA50 0.1376 > SMA25 0.1337 > EMA cluster 0.131–0.136 > price). This is textbook bearish structure.

After the sharp leg down from 0.150 to the 0.1266 swing low (Dec 15-16), price staged a relief bounce that stalled exactly at 0.1330–0.1337 (SMA25 / prior structure) and was sold. The last six candles print steady lower closes (0.1320 → 0.1300), a failed bounce / lower-high pattern — bearish for the near term.

Momentum confirms: MACD remains negative (-0.0020) and the recovering histogram has just rolled back over; RSI6/12/24 are all sub-50 (33/36/39) and turning back down after the bounce faded. No bullish divergence, no MA reclaim — sellers in control.

Plan: trend-following SHORT, scaling into the failed-bounce resistance. First entry at market (0.1300) on the momentum roll-over, DCA adds at 0.1322 (EMA12/26 retest) and 0.1336 (SMA25 / bounce high). Stop placed at 0.1382, above the SMA50 and the recent consolidation top — a reclaim there invalidates the bearish thesis (roughly 1.7x ATR above the top DCA).

Targets: TP1 0.1268 (front-run the 0.1266 swing low), TP2 0.1240 (continuation below support), TP3 0.1215 (extended demand zone toward 0.12). Breakeven activates after TP1. Conviction 0.6 (trend strongly aligned, but price is close to support, so size is moderated): amount 1.8%.

## Signal

```
/place MT
Coin: #DOGE/USDT
Leverage: -1
Direction: SHORT
Entry: 1) 0.13000 2) 0.13220 3) 0.13360
Target: 1) 0.1268/40% 2) 0.1240/35% 3) 0.1215/25%
Trigger-BE-Target: 1
Moving-Stop-Loss: 0
SL: 0.1382
Amount: 1.8%
Confirmation: 0
Force Open: 0
Conviction: 0.6
```