## Reasoning

Let me analyze the DOGE/USDT 4h data.

Price action / trend:

• Current price 0.15283.

• The data shows a clear strong uptrend that began around 2025-12-31/2026-01-01. From a low of ~0.116 (Dec 31 16:00), price rallied to ~0.1545 by Jan 6. That's a ~33% rally.

• Recent candles (Jan 4-6) are consolidating in the 0.1476-0.1545 range, basically a tight range near the highs.

Moving averages:

• ema5 0.151365, ema12 0.149439, ema26 0.144174, ema50 0.138295. All stacked bullishly (5>12>26>50). Price above all of them.

• sma25 0.144642, sma50 0.133859, sma200 0.134283. Price well above sma25 and sma200. sma50 just crossed above sma200 region. Strong bullish alignment.

MACD:

• MACD 0.005265, signal 0.005653, histogram -0.000388. The histogram has been negative since Jan 5 08:00 and is fading. MACD is still positive but momentum is decelerating — histogram turned negative meaning the rally momentum has slowed during the consolidation. This is a warning of short-term exhaustion/cooling, but not a reversal yet (MACD still well above zero).

RSI:

• rsi6 70.6, rsi12 71.0, rsi24 69.3. RSI is elevated (overbought-ish) but coming off the consolidation. Still strong. rsi6 dipped to 49 on Jan 5 08:00 then recovered to 70. Shows pullbacks are being bought.

ATR:

• atr14 ~0.003775 (4h). Decent volatility.

Structure / levels:

• Resistance: 0.1543 (high Jan 4), 0.15445 (Jan 6 high). Recent swing highs cluster around 0.1543-0.1545. Breaking above opens room higher.

• Support: 0.1476 (Jan 5 low), 0.1488, ema26 ~0.1442. Below that the consolidation base around 0.1428.

• The latest close 0.15283 is near the top of the range, and current price 0.15283 = same as last close basically.

Interpretation:
The macro picture is strongly bullish (trend following). Price is consolidating just below the 0.1544 resistance after a strong impulse. Momentum (MACD histogram) is cooling but the trend structure is intact and dips are bought. This looks like a bull-flag / consolidation near highs, which typically resolves upward in a strong trend.

Strategy choice:
Trend-following long, buying the consolidation with a DCA into the support zone. Given the strong uptrend with higher lows, a long is favored. I'll set:

• Entry 1 near current/slight dip: 0.1518 (around ema5/recent support intraday).

• Entry 2 (DCA) deeper into support: 0.1490 (Jan 5 low zone / ema12-ema26 area).

Wait — current price is 0.15283. A limit entry at 0.1518 would be below market, good for a pullback entry. Entry 2 at 0.1490.

Stop loss:
Below the consolidation base. The Jan 5 low was 0.14584. A clean structural invalidation would be below 0.1458. Using ATR ~0.0038, place SL a bit below: 0.1445. That sits below ema26 (0.1442 close) — actually 0.1445 is right at ema26. Let me put SL at 0.1438, below ema26 and the 0.1458 swing low, giving buffer. Below ema26 would signal trend weakening. SL = 0.1438.

Targets:

• TP1: 0.1543 (range high / first resistance) — quick scalp portion.

• TP2: 0.1575 (measured move extension above range).

• TP3: 0.1620

• TP4: 0.1680 (continuation of impulse).

Let me check R:R. Average entry assume fills: blended ~0.1504 if both fill. From entry 0.1518 to SL 0.1438 = risk 0.008. To TP1 0.1543 = +0.0025 (small). To TP2 0.1575 = +0.0057. TP3 0.162 = +0.0102. TP4 0.168 = +0.0162. The bigger targets give good R.

Conviction: trend is strong and clear, but MACD histogram cooling and RSI elevated reduce certainty slightly. I'll set conviction 0.7. Amount = 3% * 0.7 = 2.1%.

Weighting targets: front-load somewhat but let winners run. TP1 30%, TP2 30%, TP3 25%, TP4 15%.

Trigger-BE-Target: 1 (after TP1, move to breakeven). Given DCA strategy with two entries, BE after TP1 protects.

This is a favorable trend-following setup. Proceeding.

## Thought summary

DOGE/USDT on the 4h is in a strong, clean uptrend. Since the 0.116 low on Dec 31, price has rallied ~33% and now consolidates tightly between 0.1476 and 0.1545 just under resistance. The MA stack is fully bullish (ema5 0.1514 > ema12 0.1494 > ema26 0.1442 > ema50 0.1383, price above sma25/sma50/sma200), confirming trend strength and that dips are being bought (rsi6 bounced from 49 back to ~70).

Bullish read: tight bull-flag consolidation at the highs in a strong impulsive trend typically resolves upward. Caution flags: MACD histogram has turned slightly negative (0.005265 vs signal 0.005653) showing momentum is cooling during the range, and RSI is elevated (rsi12 ~71), so I want to buy a pullback rather than chase the top, and add via DCA into the support zone.

Plan: trend-following long with a limit entry at 0.1518 (intraday support/ema5 area) and a DCA at 0.1490 (Jan 5 low zone / ema12-26 region). Stop loss at 0.1438, placed below the 0.14584 swing low and below ema26 — a close there invalidates the bullish structure. Targets: 0.1543 (range high), 0.1575 (measured move), 0.1620 and 0.1680 (impulse continuation). Breakeven activated after TP1. Conviction 0.7 → amount 2.1%.

## Signal

```
/place MT
Coin: #DOGE/USDT
Leverage: -1
Direction: LONG
Entry: 1) 0.1518 2) 0.1490
Target: 1) 0.1543/30% 2) 0.1575/30% 3) 0.1620/25% 4) 0.1680/15%
Trigger-BE-Target: 1
Moving-Stop-Loss: 0
SL: 0.1438
Amount: 2.1%
Confirmation: 0
Force Open: 0
Conviction: 0.7
```