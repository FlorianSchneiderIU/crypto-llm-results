## Reasoning

Let me work through the data.

Current price: 2.07037. The 4h table ends at 2026-01-12 16:00 close 2.07037 (2.070370).

Trend context (4h):

• SMA25 = 2.0948, SMA50 = 2.1531, SMA200 = 1.9774. Price (2.070) is below SMA25 and SMA50 but well above SMA200. So macro uptrend intact, but the recent swing from the early-Jan top (~2.4166 high on 2026-01-06) has been a corrective downtrend.

• The peak was 2.41664 on Jan 6 00:00. Since then price has bled down to ~2.05-2.07 range. That's roughly a 15% pullback.

• EMA5 (2.0736) ≈ EMA12 (2.0809) ≈ EMA26 (2.0982) ≈ EMA50 (2.0961). Short EMAs are below medium EMAs - bearish stack but compressing/flattening.

Momentum:

• MACD = -0.0173, signal = -0.0174, histogram = +0.00006 (just flipped slightly positive). The MACD histogram has been steadily contracting from -0.0331 (Jan 8) toward zero, indicating downside momentum is fading. This is a bullish divergence/deceleration in momentum.

• RSI6 = 44.7, RSI12 = 42.96, RSI24 = 46.8. Mid-range, not oversold, not overbought. Neutral.

Price action recent (last ~10 bars): Price has been consolidating in a tight range 2.045 - 2.110 for the past day+. Lows tested: 2.0454 (Jan 11 20:00), 2.0369 (Jan 12 00:00), 2.0234 (Jan 12 08:00). So a clear support cluster around 2.023-2.045. The 2.0234 low on Jan 12 08:00 was bought back aggressively (next bar closed 2.0941, a strong bullish engulfing from 2.0486 to 2.0941). Then it pulled back to 2.0704.

So we have: a swing low at 2.0234, a strong rejection bounce, MACD histogram turning, and price now sitting mid-range. SMA200 at 1.977 is far below — macro support.

Key levels:

• Support: 2.045 (range low cluster), 2.0234 (swing low Jan 12), then 1.977 (SMA200).

• Resistance: 2.094-2.108 (recent range top / EMA26), 2.135 (prior consolidation), 2.165, then 2.20+.

ATR14 ≈ 0.039. So expected 4h candle range ~0.04.

Strategy choice: The setup is a consolidation after a pullback within a larger uptrend, with momentum decelerating (MACD histogram flipping positive) and a defended swing low at 2.0234. This favors a mean-reversion / range-long from support with targets at the range highs. Price is currently mid-range at 2.070, not at an ideal entry. A better entry is on a dip toward 2.05-2.045 support, with a deeper DCA near the 2.024 swing low.

Long bias makes sense given: macro above SMA200, MACD deceleration, defended swing low, RSI neutral (room to run up). Risk: price below SMA25/50 and EMAs stacked bearish, so it could be a bear flag and break down. Hence moderate conviction.

Entry plan (LONG):

• Entry 1: 2.050 (top of support cluster / slightly above range low)

• Entry 2 (DCA): 2.030 (just above the 2.0234 swing low to get filled)

SL: below the swing low 2.0234 with buffer. Use ~2.005 (below 2.0234 minus ~0.018, accounting for ATR). Let's set SL = 2.004.

Targets:

• T1: 2.094 (EMA26 / range mid-top) — take majority

• T2: 2.135 (prior consolidation resistance)

• T3: 2.165 (next resistance)

Let me check R:R from blended entry. Avg entry if both fill ≈ 2.040. SL 2.004 → risk 0.036. T1 2.094 → reward 0.054 (1.5R), T2 2.135 → 0.095 (2.6R), T3 2.165 → 0.125 (3.5R). Decent.

If only entry 1 fills at 2.050: risk to 2.004 = 0.046; T1 2.094 reward 0.044 ≈ 1R. T2 = 1.85R, T3 = 2.5R. Acceptable.

Conviction: This is a counter-shorter-term-trend mean reversion long supported by momentum deceleration and macro uptrend, but the bearish EMA stack and below-SMA position add risk. I'd set conviction ~0.5.

Amount = 3% * 0.5 = 1.5%.

Trigger-BE-Target: 1 (move to BE after T1).

Target percentages: T1 50%, T2 30%, T3 20%.

This is a favorable setup, so I'll issue a signal.

## Thought summary

XRP/USDT is in a macro uptrend (price 2.070 sits well above the 4h SMA200 at 1.977) but has been in a corrective pullback off the 2.4166 high (Jan 6), shedding ~15%. Over the last day-plus, price has compressed into a tight 2.045–2.110 range. On the 4h, the MACD histogram has steadily contracted from -0.033 (Jan 8) to roughly flat/just positive (+0.00006), signaling that downside momentum is exhausting — a bullish deceleration. RSI sits neutral (RSI12 ≈ 43, RSI24 ≈ 47), leaving room to the upside.

The bearish counterweight: price is below SMA25 (2.095) and SMA50 (2.153) and the short EMAs are still stacked under the medium EMAs (EMA5 2.074 < EMA26 2.098), so the structure could still be a bear flag.

Key reference levels: a defended swing low at 2.0234 (Jan 12 08:00, sharply bought back into a 2.094 close — bullish engulfing), a support cluster at 2.045, range top/EMA26 resistance near 2.094–2.108, then 2.135 and 2.165. ATR14 ≈ 0.039.

Plan: mean-reversion LONG from the support cluster rather than chasing mid-range price. Primary entry at 2.050 with a DCA at 2.030 to capture a flush toward the swing low. Stop below the 2.0234 swing low at 2.004 (clears the low with ATR buffer). Targets at the range top 2.094 (T1, banking the bulk), prior consolidation 2.135 (T2), and 2.165 (T3). Blended R:R is roughly 1.5R / 2.6R / 3.5R. Given the supportive momentum/macro picture offset by the bearish short-term EMA stack, conviction is moderate (~0.5), sizing 1.5%. BE moved up after T1.

## Signal

```
/place MT
Coin: #XRP/USDT
Leverage: -1
Direction: LONG
Entry: 1) 2.050 2) 2.030
Target: 1) 2.094/50% 2) 2.135/30% 3) 2.165/20%
Trigger-BE-Target: 1
Moving-Stop-Loss: 0
SL: 2.004
Amount: 1.5%
Confirmation: 0
Force Open: 0
Conviction: 0.5
```