## Reasoning

Let me work through the XRP/USDT 4h data.

Price action context:

• There was a strong rally from ~2.02 area to a swing high of 2.41664 (Jan 6 00:00). That's the recent peak.

• Since then, price has been declining and consolidating. Current price 2.07037.

• The decline took price from 2.416 down to ~2.02 (Fib swing low 2.02341), then a bounce, and now we're churning in the 2.05-2.11 range.

Trend indicators:

• SMA25 (2.0948) is now below... actually SMA25 = 2.0948, SMA50 = 2.1531, SMA200 = 1.977. Price (2.07) is below SMA25 and SMA50, but above SMA200. So short-term/medium-term momentum bearish, long-term still bullish.

• EMA5 (2.0736) ~ price; EMA12 (2.0809); EMA26 (2.0982); EMA50 (2.0961). Price below all the shorter EMAs except roughly at EMA5. The EMAs are stacked bearishly (EMA5<EMA12<EMA26... actually EMA5 2.0736 < EMA12 2.0809 < EMA26 2.0982). Bearish stack short term.

• MACD: -0.0173, signal -0.0174, histogram +0.000056 (just barely positive, flattening). MACD has been negative since ~Jan 9 but the histogram has been contracting from -0.033 toward zero — momentum decline is decelerating. This is a sign the downtrend is losing steam, possible base building.

• RSI6 44.7, RSI12 42.9, RSI24 46.8. Neutral-to-slightly-bearish, not oversold. Room either direction.

• ATR14 ~0.039 (about 1.9% of price). Decent volatility.

Structure:

• Fibonacci: swing high 2.41664, swing low 2.02341. Current 2.07 is near the 78.6% retracement (2.1076) — actually below it, near the low. So price has retraced almost the entire up move. It's sitting close to the 100% fib (2.02341).

• Range: Consolidation between ~2.04 (recent lows: 2.0451 on Jan11 20:00, 2.0368 Jan12 00:00, 2.0234 fib low) and resistance ~2.11 (pivot highs 2.0988, 2.1098, and S/R event "strong resistance rejection at 2.11").

• The latest candle (Jan12 16:00) shows a "strong resistance rejection at 2.11, close 2.07" — price got rejected at 2.11 and fell back. Bearish near-term.

• But Jan 12 12:00 had bullish engulfing (strength 100) off the low ~2.04.

Order blocks / FVG:

• bullish_order_block 2.1122-2.3686 (above price, broken)

• bearish_order_block 2.0451-2.1098 (this is the current range — we're inside it). This bearish OB caps upside around 2.11.

• Below: bullish OB 1.997-2.0616 — a support zone just below current price.

So the picture: Price is range-bound between ~2.04 support and ~2.11 resistance, sitting in the middle/lower part. MACD histogram flattening suggests downside momentum exhausting. RSI neutral. We just got rejected at 2.11 resistance.

Two scenarios:

• Range short from resistance 2.11 — but we already fell from there, price now 2.07, mid-range, poor R:R for a short entry here (would need to wait for retest of 2.10-2.11).

• Range long from support 2.04-2.05 — buying the lower band where the bearish OB bottom and recent pivot lows / bullish OB top converge (~2.046-2.06). With stop below the 2.0234 fib low / swing low.

Given the long-term uptrend (price above SMA200), the MACD histogram turning up (decelerating downside), and a clear support confluence at 2.04-2.06 (recent lows + bullish OB top 2.0616 + fib 100% 2.0234 below), I prefer a mean-reversion / range LONG buying the dip toward support, targeting the mid-to-upper range (2.10-2.11) and a possible extension.

Let me define a long setup:

• Entry 1: near 2.058 (just above the bullish OB top / recent pivot lows cluster, gives a fill on a small dip)

• Entry 2 (DCA): 2.040 (deeper into support, at the recent lows zone)

• Possibly entry 3: 2.026 near fib 100% / swing low — but that's getting close to invalidation. I'll use two entries.

Actually current price is 2.07037. Entry 1 at 2.058 requires a small pullback. That's fine for a limit setup.

Stop loss: below the swing low 2.02341. ATR ~0.039. Place SL at 2.012 (below 2.0234 with buffer ~ half ATR). That protects against a clean breakdown of the range.

Targets:

• TP1: 2.098 (pivot high / mid-resistance) — take majority

• TP2: 2.110 (top of range / resistance rejection level)

• TP3: 2.135 (above range, into the bearish OB / prior consolidation)

Let me compute R:R from avg entry. If both entries fill: avg = (2.058+2.040)/2 = 2.049. Risk to SL 2.012 = 0.037.

• TP1 2.098: reward 0.049 → R 1.32

• TP2 2.110: reward 0.061 → R 1.65

• TP3 2.135: reward 0.086 → R 2.32

If only entry1 fills at 2.058, risk = 0.046, TP1 reward 0.040 → R 0.87. That's weak on the first target. Let me push TP weighting more to TP2/TP3 and tighten somewhat. Alternatively reduce entry spread.

Let me reconsider stop. Recent lows: 2.0451, 2.0368, 2.0234. The 2.0234 is the key swing low. A stop just under 2.020 makes sense. With entry1 2.058 risk 0.038; that's reasonable.

I'll weight: TP1 2.096 / 40%, TP2 2.110 / 35%, TP3 2.134 / 25%.

Conviction: This is a range/mean-reversion long against a still-soft short-term trend. Support confluence is decent, MACD decelerating, long-term uptrend intact. But we just got rejected at resistance and short-term EMAs bearish, so it's not high conviction. I'll set conviction ~0.5. Amount = 3% * 0.5 = 1.5%.

Trigger-BE-Target: 1 (move to breakeven after TP1).
Moving-Stop-Loss: 0.
Leverage: -1.

This is a favorable enough setup (R > 1.3 weighted, buying support confluence in a long-term uptrend). I'll issue the signal.

## Thought summary

XRP/USDT (4h) is in a corrective range after rejecting the 2.41664 swing high and retracing nearly the full impulse down to the 2.0234 swing low (≈100% Fib). Price is now consolidating between support at ~2.04–2.06 and resistance at ~2.11.

Bearish/neutral near-term signals: price trades below SMA25 (2.095) and SMA50 (2.153) with a bearish short-EMA stack, and the latest 4h candle printed a strong resistance rejection at 2.11 (closing 2.07). RSI is neutral (RSI12 ~43), not yet oversold.

Bullish/stabilizing signals: price remains well above SMA200 (1.977), keeping the higher-timeframe trend up. The MACD histogram has contracted from -0.033 toward zero (now ~flat/positive), showing downside momentum is exhausting. There is strong support confluence into 2.04–2.06: recent pivot lows (2.0451/2.0368), the top of the bullish order block (2.0616), and the Jan-12 12:00 bullish engulfing off ~2.04.

Strategy: range/mean-reversion LONG, buying the lower band of the range with a DCA into the support cluster, targeting the mid-to-upper range and a small breakout extension. Invalidation is a clean break below the 2.0234 swing low.

Entries: 2.058 (initial) and 2.040 (DCA into support). Stop loss 2.0195 (below swing low 2.0234 with buffer). Targets: 2.096 (mid-range pivot, 40%), 2.110 (range top/rejection level, 35%), 2.134 (breakout extension into bearish OB, 25%). Breakeven activated after TP1. Conviction moderate (~0.5) given the fresh resistance rejection and soft short-term trend, so size at 1.5%.

## Signal

```
/place MT
Coin: #XRP/USDT
Leverage: -1
Direction: LONG
Entry: 1) 2.058 2) 2.040
Target: 1) 2.096/40% 2) 2.110/35% 3) 2.134/25%
Trigger-BE-Target: 1
Moving-Stop-Loss: 0
SL: 2.0195
Amount: 1.5%
Confirmation: 0
Force Open: 0
Conviction: 0.5
```