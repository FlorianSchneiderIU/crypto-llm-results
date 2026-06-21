## Reasoning

Let me analyze the DOGE/USDT 4h data carefully.

Current price: 0.13802

Recent price action:

• Dec 3: Price was around 0.150-0.153 (local highs)

• Dec 5-7: Sharp drop to lows of 0.13483 (Dec 7 area)

• Dec 8-9: Recovery to 0.14687 high

• Dec 9-10: Big rally to 0.15316 (Dec 9 16:00 high), then 0.15032 (Dec 10 16:00)

• Dec 10 20:00: Major rejection, dropped from 0.15032 high to 0.14237 low - bearish engulfing

• Dec 11: Continued down to 0.13721 low, currently at 0.13802

Key observations:

• Trend: The chart shows a clear lower-high pattern. Dec 3 high 0.15337 > Dec 9 high 0.15316 > now rejection. Bearish structure on 4h.

• EMAs: Price (0.13802) is below EMA12 (0.14238), EMA26 (0.14296), EMA50 (0.14359). All EMAs above price = bearish.

• SMA200: 0.15347 - far above, long-term bearish.

• MACD: Just crossed below signal line again (-0.000587 vs 0.000293), histogram negative and expanding (-0.000880). Bearish momentum.

• RSI: RSI6 at 26.58 (oversold), RSI12 at 36.99, RSI24 at 42.42. Oversold on short-term but not extreme on longer.

• Bollinger Bands: Price near/at lower band (chart shows price near lower BB at ~0.137).

• ATR14: 0.00337 - elevated volatility.

• Volume: Heavy selling volume on Dec 10-11 drop. OBV trending down.

• FVG: Chart shows a red FVG (bearish gap) around 0.144-0.145 area that filled, and current FVG forming on the way down.

Key levels:

• Support: 0.13721 (recent low), 0.13483 (Dec 7 low), 0.13281 if it breaks

• Resistance: 0.14010 (immediate), 0.14237 (Dec 10 low - now resistance), 0.14459, 0.14600 area (gap fill / EMA cluster)

Setup considerations:

• Short setup: Trend is bearish, MACD just turned negative, but RSI6 already oversold at 26. Risk of bounce.

• Long setup (mean reversion): RSI6 oversold, price at lower BB, near previous support 0.13483. But fighting the trend.

Given:

• Strong rejection from 0.15032 with high volume

• Bearish MACD cross

• Lower highs structure

• But oversold RSI6 and near support

The cleanest setup: Wait for a bounce to short into resistance. Price likely to bounce to 0.140-0.142 area (previous support now resistance, also near EMA12/26). Then short with target back to lows.

Alternative: Mean reversion long from current oversold area targeting 0.142-0.144.

Given the strong bearish momentum + bearish structure on higher timeframe (price below all EMAs, SMA200 way above), I'll lean toward a short setup on a bounce. However, with RSI6 at 26, there's risk of immediate bounce.

Let me consider a SHORT on bounce:

• Entry 1: 0.1402 (near EMA12)

• Entry 2: 0.1425 (near Dec 10 low / EMA26)

• SL above: 0.1455 (above EMA50 and recent structure)

• Targets: 0.1375, 0.1348, 0.1320

Risk: from 0.1402 entry to 0.1455 SL = 0.0053 risk
Reward to 0.1348 = 0.0054 = 1R, to 0.1320 = 0.0082 = 1.5R

Average entry if both fill: (0.1402+0.1425)/2 = 0.14135
Risk: 0.1455 - 0.14135 = 0.00415
Reward to 0.1348: 0.00655 = 1.6R
Reward to 0.1320: 0.00935 = 2.25R

This looks acceptable. Conviction moderate ~0.55 because oversold could lead to deeper bounce or reversal.

Amount: 3% * 0.55 = 1.65%

## Thought summary

DOGE/USDT 4h shows a clearly bearish structure. The chart prints lower highs (0.15337 on Dec 3 → 0.15316 on Dec 9) with a sharp rejection wick from 0.15032 on Dec 10 16:00 followed by a strong bearish engulfing 4h candle on heavy volume (26.7M), confirming distribution at the EMA50/SMA50 confluence. Price has now broken back below all major EMAs (EMA12 0.1424, EMA26 0.1430, EMA50 0.1436) and is trading at 0.13802, well under the SMA200 (0.1535). MACD has flipped negative again with the histogram expanding to the downside (-0.00088), and OBV is making fresh lows, confirming sellers are in control. The previous bullish FVG around 0.144-0.145 has been fully filled and rejected, turning that zone into resistance. RSI6 at 26.58 is oversold short-term, so I expect a relief bounce into the 0.140-0.143 resistance cluster (broken support + EMA12/26 + Dec 10 swing low at 0.14237) before continuation lower. Strategy: fade the bounce with a scaled short. First entry at 0.1402 (immediate EMA12 retest), DCA at 0.1424 (Dec 10 swing low retest / EMA26). Stop above the EMA50 and prior consolidation at 0.1455 (above the bearish engulfing midpoint and structure). Targets: 0.1375 (recent low) for partial, 0.1348 (Dec 7 swing low) main target, 0.1320 (extension into prior demand) runner. Activating BE after TP2. Conviction moderate (0.55) given oversold short-term RSI and proximity to support could produce a violent bounce that fails to tag the upper entry.

## Signal

```
/place MT
Coin: #DOGE/USDT
Leverage: -1
Direction: SHORT
Entry: 1) 0.1402 2) 0.1424
Target: 1) 0.1375/30% 2) 0.1348/45% 3) 0.1320/25%
Trigger-BE-Target: 2
Moving-Stop-Loss: 0
SL: 0.1455
Amount: 1.65%
Force Open: 0
Conviction: 0.55
```