## Reasoning

Let me work through the DOGE/USDT 4h data and chart.

Current price: 0.11276 (near the lows of the recent selloff).

Trend context:

• SMA200 = 0.1329, SMA50 = 0.1217, SMA25 = 0.1203. Price is well below all major MAs. Clear downtrend on 4h.

• EMA5 = 0.11488, EMA12 = 0.11657, EMA26 = 0.11896, EMA50 = 0.12165. Price below all EMAs in proper bearish stacking (EMA5 < EMA12 < EMA26 < EMA50). Strong bearish alignment.

• MACD = -0.002387, signal = -0.001955, histogram = -0.000433 (negative and expanding again after a brief recovery into Jan 28). The MACD crossed back below signal around Jan 29, confirming renewed downside momentum.

Price action:

• From Jan 23 the market drifted down from ~0.1255 to a relief bounce on Jan 27-28 peaking at 0.1277 (RSI hit ~65-72, overbought-ish on 4h).

• Then a sharp rejection: Jan 29 12:00 candle dumped from 0.1211 to 0.1162 on huge volume (14.6M), then 0.1156, continuation down to 0.11215 low on Jan 30 with massive 26.7M volume capitulation candle.

• A small bounce to 0.1187/0.1177 region, then rolled back over. Current candle Jan 31 04:00 closed 0.11276 with a low of 0.12211... wait low 0.11211, near the cycle low 0.11215.

So price is retesting the recent lows around 0.1121-0.1125.

FVG zones visible on chart: there are two bearish FVG (fair value gaps) marked overhead — one around 0.122-0.124 and another around 0.119-0.121. These act as resistance / supply zones where a bounce would likely get sold.

RSI6 = 26.3, RSI12 = 31.2, RSI24 = 35.0. RSI is in/near oversold on the fast timeframe but not extreme. The trend remains down.

ATR14 = 0.002796 — roughly 2.5% volatility per 4h candle, fairly elevated due to the selloff.

Volume: capitulation-style volume on the down candles (26M, 20M, 16M), but no clear bullish absorption / reversal volume yet. OBV is declining and below its SMA, confirming distribution.

Key levels:

• Support: 0.1121 (recent low), then 0.11215/0.1121. Below that opens psychological 0.110 and further down.

• Resistance: 0.1156-0.1162 (recent breakdown area), then EMA12 ~0.1166, then the lower FVG 0.119-0.121, EMA50/0.1217.

Strategy decision:
The dominant structure is bearish: price below all MAs, bearish MACD reopening, OBV falling, lower FVGs acting as supply. A trend-following short on a bounce into resistance offers the best Winrate*R. Shorting at current price (0.11276) right at support is poor R:R (would be chasing into a possible bounce).

Better: place short entries on a retracement into the resistance/FVG band. Entry 1 around 0.1156 (the breakdown retest / EMA confluence area), DCA at ~0.1188 (into the lower FVG), and possibly a third deeper at ~0.1210 (EMA50 + FVG). This gives a clean short into supply.

Stop loss: above the FVG and EMA50, above ~0.1230 invalidation (where the breakdown structure would be negated and price re-enters the prior range). Place SL at 0.1235.

Targets: down toward the recent low 0.1121 first (TP1), then 0.110 (TP2), then 0.1075 / extension (TP3).

• TP1: 0.1135 (just above prior low to ensure fill) — actually let me target below: TP1 = 0.1125, TP2 = 0.1100, TP3 = 0.1075.

Let me set TPs: 0.1130 / 0.1095 / 0.1060.

Let me check R:R with average entry. If entry 1 = 0.1156, DCA 0.1188, DCA 0.1210. If only first fills: risk = 0.1235-0.1156 = 0.0079. Reward to TP1 0.1130 = 0.0026 (small, 0.33R), to TP2 0.1095 = 0.0061 (0.77R), to TP3 0.1060 = 0.0096 (1.2R). The R is modest on first entry alone but improves with DCA averaging up the short. With average entry ~0.118 (if all fill), risk to 0.1235 = 0.0055, reward to TP3 = 0.0120 = 2.2R.

This is a reasonable trend-continuation short. Conviction: moderate — trend is clearly bearish and we're entering on retracement into supply, but DOGE near oversold RSI could bounce hard. I'll set conviction ~0.6.

Amount = 3% * 0.6 = 1.8%.

Trigger-BE-Target: 1 (after TP1 move stop to BE).

This is a valid favorable setup. Proceed with the short.

## Thought summary

DOGE/USDT on the 4h is in a clean downtrend. Price (0.11276) sits below SMA25/50/200 and below the full EMA stack (EMA5 0.1149 < EMA12 0.1166 < EMA26 0.1190 < EMA50 0.1217), a textbook bearish alignment. After a relief rally into Jan 27-28 that pushed RSI to ~65-72 (overbought on 4h), price was sharply rejected and broke down on Jan 29-30 with capitulation-scale volume (26.7M, 20M, 16M candles), printing a low at 0.11215. MACD rolled back below its signal and the histogram is negative and re-expanding, while OBV is falling below its SMA — momentum and flow both bearish. The chart also shows two overhead bearish FVG/supply zones (~0.119-0.121 and ~0.122-0.124) that should cap any bounce.

Shorting right here at support (0.1121-0.1125) offers poor R:R, so the higher-quality play is a trend-continuation short on a retracement back into the breakdown/supply zone. I'm staggering entries: first short at the 0.1156 breakdown retest, a DCA into the lower FVG ~0.1188, and a deeper DCA at the EMA50/upper FVG ~0.1210. Invalidation is a reclaim back into the prior range, so the stop sits above the FVG/EMA50 at 0.1235.

Targets step down with the trend: TP1 0.1130 (just above the prior low), TP2 0.1095 (psychological 0.110 break), TP3 0.1060 (extension). BE is activated after TP1. Conviction is moderate (0.6) because the trend is firmly bearish but fast-RSI is near oversold (risk of a sharp bounce), hence sizing at 1.8%.

## Signal

```
/place MT
Coin: #DOGE/USDT
Leverage: -1
Direction: SHORT
Entry: 1) 0.1156 2) 0.1188 3) 0.1210
Target: 1) 0.1130/30% 2) 0.1095/40% 3) 0.1060/30%
Trigger-BE-Target: 1
Moving-Stop-Loss: 0
SL: 0.1235
Amount: 1.8%
Confirmation: 0
Force Open: 0
Conviction: 0.6
```