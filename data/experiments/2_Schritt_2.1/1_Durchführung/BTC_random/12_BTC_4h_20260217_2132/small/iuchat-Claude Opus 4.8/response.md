## Reasoning

Let me work through the BTC/USDT 4h data and chart.

Current price: 67502.7 (the last close).

Price structure / recent action:

• There was a strong rally Feb 13-15: from a low of ~65117 (Feb 12 16:00) up to a high of 70973 (Feb 15 08:00). That was an impulsive bullish leg.

• Since the Feb 15 peak (~70973), price has been declining steadily. From 70973 down to 67388 (Feb 17 12:00 low), then a small bounce to 67502.7 close.

• So we're now in a clear pullback/downtrend over the last ~2 days off the local top.

Moving averages (4h):

• EMA5 = 67767, EMA12 = 68124, EMA26 = 68414, EMA50 = 69021. Price (67502) is below ALL of them. EMAs are stacked bearishly (5 < 12 < 26 < 50). This is bearish short-term.

• SMA25 = 68874, SMA50 = 68405, SMA200 = 79925. Price below SMA25 and SMA50. SMA200 way above (79925) — the larger trend is down/bearish on this dataset (price far below the 200).

MACD (4h):

• MACD = -290, signal = -137, histogram = -153 and getting more negative (last few: -117, -127, -163, -151, -153). MACD crossed back below signal around Feb 16 and histogram is expanding negative. Bearish momentum building again.

RSI (4h):

• RSI6 = 37, RSI12 = 42, RSI24 = 44. Below 50, weakening. Not oversold yet (above 30). Room to fall more. Bearish but not extreme.

Bollinger / volatility:

• ATR14 ≈ 1106. Decent volatility.

• On the chart there's a marked FVG / supply zone around 69240-70117 (red box), which acted as resistance — the bounce on Feb 15 got rejected there. There's also a smaller FVG around 68062 area.

Key levels:

• Resistance: ~68400-68500 (EMA26/SMA50 cluster), then 69000-69240 (EMA50 + FVG supply box), then 70117/70573 highs.

• Support: 67388 (recent low Feb 17 12:00), then 67297 (Feb 16 12:00 low), then ~66520/66674, then 65757, then 65117 (major swing low).

Overall read:

• The structure is bearish short-term: lower highs since Feb 15, price below all EMAs, MACD rolling over negative, RSI below 50. The bigger picture (price below SMA200) is also bearish.

• We had a bounce attempt but it's stalling right under the EMA cluster.

Strategy choice: Trend-following SHORT on a retrace into resistance. The ideal setup is to short rallies into the EMA12/EMA26 cluster (68100-68500) and the larger FVG/EMA50 zone (69000-69240) which is strong overhead supply. Stop above the structure (above ~69300-69400, above the FVG and EMA50, beyond the last lower high region). Targets back toward the recent lows and lower.

This gives a clean trend-continuation setup with defined risk above the supply zone.

Entries (SHORT, scaling into resistance):

• Entry 1: 67900 (just above current price / minor resistance, near EMA5/EMA12 area)

• Entry 2: 68450 (EMA26/SMA50 cluster)

• Entry 3: 69100 (EMA50 + lower edge of FVG supply)

Average entry roughly ~68480.

Stop loss: above the FVG supply box and EMA50, above the structure. Last meaningful lower high zone is ~69240-69476. Place SL at 69650 (above the FVG top 69240 and giving ATR buffer ~1100 above avg entry / above the recent swing structure). Above 69650 the short thesis (lower highs, below EMAs) would be invalidated as price reclaims the supply zone.

Targets (downside):

• TP1: 67300 (recent low / first support) — take a good chunk here

• TP2: 66674 (next support)

• TP3: 65800 (near the 65757 swing low area)

• TP4: 65150 (major swing low)

Risk/reward check from avg entry ~68480:

• Risk to SL 69650 = ~1170 pts.

• TP1 67300 = ~1180 reward (1R), TP2 66674 ~1.5R, TP3 65800 ~2.3R, TP4 65150 ~2.8R. Favorable skew, winrate good because TP1 is at a very near support already tested.

Conviction: Bearish alignment is solid (EMAs stacked, MACD negative, below SMA200) but RSI not extreme and there could be a relief bounce first. I'll set conviction ~0.6. Amount = 3% * 0.6 = 1.8%.

Trigger-BE-Target: 1 (after TP1, move to breakeven), reasonable given near support.

## Thought summary

BTC/USDT 4h is in a short-term downtrend after rejecting the 70973 top (Feb 15). Price (67502) is trading below all EMAs (EMA5 67767, EMA12 68124, EMA26 68414, EMA50 69021), which are stacked bearishly — a textbook trend-following short backdrop. MACD has rolled back below signal with an expanding negative histogram (-153), confirming renewed bearish momentum, and RSI12 at ~42 is sub-50 with room lower (not yet oversold). On the bigger picture, price remains far below the SMA200 (~79925), so the dominant trend is down.

The chart shows a clear supply/FVG zone at roughly 69240-70117 that capped the last bounce, with the EMA50 reinforcing resistance around 69000. This is where I want to sell rallies. Below, support sits at 67388/67297 (recent lows), 66674, 65757 and the major 65117 swing low.

Plan: scale into a SHORT on retraces into the EMA cluster and the FVG supply (67900 / 68450 / 69100), with a stop at 69650 — above the FVG top and EMA50, where the lower-high structure would be invalidated. Targets ride the trend down to 67300, 66674, 65800 and 65150. Risk/reward is favorable (TP1 ~1R at near support, scaling out to ~2.8R at the swing low). Conviction moderate (0.6) since a relief bounce into resistance is possible before continuation; sizing at 1.8%.

## Signal

```
/place MT
Coin: #BTC/USDT
Leverage: -1
Direction: SHORT
Entry: 1) 67900 2) 68450 3) 69100
Target: 1) 67300/40% 2) 66674/25% 3) 65800/20% 4) 65150/15%
Trigger-BE-Target: 1
Moving-Stop-Loss: 0
SL: 69650
Amount: 1.8%
Confirmation: 0
Force Open: 0
Conviction: 0.6
```