## Reasoning

Let me work through the ETH/USDT 4h data.

Current price: 1895.28.

Trend context:

• SMA200 (4h) = 2318.84, far above price. SMA50 = 1965.31, SMA25 = 1950.75. Price is below all major MAs. Macro structure is clearly bearish/downtrend (price < SMA200 by a wide margin, SMA200 declining from 2633 to 2318 over the window).

• EMA5 (1907.9) > price, EMA12 (1929.6), EMA26 (1948.2), EMA50 (1970.2). All EMAs stacked bearishly (EMA5 < EMA12 < EMA26 < EMA50), price below all. Short-term momentum is down.

Recent price action:

• From ~2096 high (Feb 15) price declined, consolidated around 1950-2000 for a week (Feb 17-22), then on Feb 23 00:00 there was a sharp dump: candle 1957.9 → 1863.0 with high volume (45581), a big bearish candle breaking the range. Low of 1847.02 set.

• After that dump, a bounce: 1885.6, then 1915.41 (Feb 23 08:00, green), then current candle 1915.31 → 1895.28 (Feb 23 12:00), a red candle forming a bearish harami (strength 100) at the top of the small bounce.

So the structure: strong impulsive down move, weak corrective bounce, now rejecting. The bearish harami at 1915-1895 suggests the bounce is stalling.

MACD: deeply negative (-18.6) and histogram negative (-7.76) and the MACD just crossed back below signal after the dump. Momentum strongly bearish on 4h.

RSI: rsi6 = 36.9, rsi12 = 38.6, rsi24 = 41.7. Recovered from oversold (rsi6 hit 16 on the dump candle) but still below 50. Room to fall further, not oversold.

ATR14 = 34.94. Decent volatility.

Fibonacci (Swing High 2096.74, Swing Low 1847.02):

• 23.6% = 2037.8

• 38.2% = 2001.3

• 50% = 1971.88

• 61.8% = 1942.41

• 78.6% = 1900.46

• Current price 1895.28 is just below the 78.6% retracement (1900.46). Interesting — price bounced toward the 78.6% fib of the prior swing down but that's a deep retracement. Wait, the swing high 2096 and low 1847 — that's the larger move. The 78.6% retracement level from low = 1900.46. Price bounced to 1915 (just above 78.6%) and is now rejecting back to 1895. Actually price is hovering right around the 78.6% fib zone.

Hmm, let me reconsider. The recent bounce reached 1928.26 (Feb 23 08:00 high) which is between 61.8% (1942) and 78.6% (1900). The bounce is weak — didn't even reach 61.8%. That's a sign of weakness, favoring continuation lower.

Pivot/structure levels:

• Recent pivot lows: 1935.00 (Feb 22 16:00), then the dump to 1847.02.

• Swing low 1847.02 is the key support / target.

• Resistance: 1928-1935 (recent bounce high + prior pivot low now resistance), 1955-1968 (order block / SMA25), 1942 (61.8% fib).

Order blocks:

• bullish_order_block 1931.05-1968.67 (Feb 20) — now overhead resistance since price is below.

• bearish_order_block 1929.13-2096.74 — overhead.

Candlestick: Feb 23 12:00 bearish harami (strength 100) — bearish continuation signal at the top of the bounce. Feb 22 12:00 bearish engulfing. Lots of bearish signals recently.

Synthesis: The dominant theme is bearish. Macro downtrend (below SMA200), bearish EMA stack, negative MACD, weak corrective bounce that failed below 61.8% fib, and a fresh bearish harami. This favors a SHORT continuation play.

Strategy: Trend-following short on the corrective bounce. I want to sell into the rally toward resistance.

Entry zone: Price is 1895.28. The bounce high was 1928. Resistance cluster: 1915-1942 (78.6% fib at 1900, recent high 1928, 61.8% fib at 1942). I'll place entries to sell into a bounce.

• Entry 1: 1905 (just above current price, near 78.6% fib reversion)

• Entry 2 (DCA): 1928 (recent bounce high / structure)

• Entry 3 (DCA): 1942 (61.8% fib resistance)

Actually current price 1895.28 already broke below 78.6% fib. If I want a clean short continuation, I could enter at market on the harami rejection or wait for a small retrace. Given the harami just formed at 1895-1915, a retrace toward 1905-1915 is plausible. Let me set entry 1 around 1903, DCA at 1925, DCA at 1941.

Targets (downside):

• Swing low 1847.02 — first major target. T1 ~1850.

• Below that, extension. The prior bearish order block lower bound 1817.15. T2 ~1818.

• Extension target: measured move. The range before the dump was ~1935-2000. Breakdown projects lower. ATR-based: continued decline. T3 ~1785 (round + extension below 1817 OB).

Stop loss: Above the resistance cluster and invalidation. Bounce high 1928, 61.8% fib 1942, order block top 1968. If price reclaims above ~1970 (SMA50/61.8%+ region and back into the OB), the short thesis (continuation down) is invalidated. I'll set SL above 1970, say 1972. But with DCA at 1941, a stop at 1972 gives ~31 pts from last entry — less than 1 ATR. That's a bit tight given ATR=35. Let me set SL at 1980 (above the bullish order block 1968.67 and SMA50 1965, clearly invalidating bearish continuation).

Let me check R:R. Average entry roughly (1903+1925+1941)/3 = 1923. SL 1980 → risk ~57 pts. T1 1850 → reward 73 pts (1.28R). T2 1818 → 105 pts (1.84R). T3 1785 → 138 pts (2.4R). Reasonable.

Actually entry 1 at 1903 is only 8 pts below current — fine for a limit short slightly above market on a small bounce. But if price keeps dropping without bouncing, only entry 1 won't fill if it's above. 1903 > 1895.28 so it's a sell limit above market - good, fills on a bounce. Good.

Conviction: Multiple confluences bearish (macro trend, EMA stack, MACD, weak bounce, harami). But price already dropped a lot and is near swing low, so some bounce risk. Bounce was weak though. I'll set conviction 0.65.

Amount = 3% * 0.65 = 1.95% → ~1.95%.

Trigger-BE-Target: 1 (after T1 hits at 1850, move to breakeven).

Target percentages: T1 40%, T2 35%, T3 25%.

Direction: SHORT.

This is a favorable trend-following continuation setup. Let me finalize.

## Thought summary

ETH/USDT 4h is in a clear downtrend: price (1895) sits far below the SMA200 (2319) and below SMA25/50 (1951/1965), with a fully bearish EMA stack (EMA5<12<26<50) and a deeply negative MACD (-18.6) whose histogram turned more negative after the latest dump. This is bearish on the higher 4h timeframe.

The key event is the Feb 23 00:00 impulsive breakdown candle (1958→1863 on a 45k volume spike, ~4x), which cracked the week-long 1935–2000 range and printed a new swing low at 1847.02. The subsequent bounce has been corrective and weak — it only reached 1928, failing well short of the 61.8% fib (1942) and stalling around the 78.6% fib (1900). A fresh bearish harami (strength 100) just printed on the latest 4h candle (1915→1895), signaling the bounce is rolling over. RSI (rsi6 37, rsi12 39, rsi24 42) recovered from oversold but remains sub-50 with room to fall — not a reversal, just relief.

Overhead supply is well defined: recent bounce high 1928, 61.8% fib 1942, and the 1931–1968 bullish order block / SMA50 zone, which is now resistance. This is a textbook trend-following short setup: sell the weak corrective bounce into resistance, targeting a retest and break of the swing low.

Plan: scale short entries into the bounce at 1903 / 1925 / 1941 (78.6% fib up to 61.8% fib resistance). Targets are the swing low 1847 (T1), the lower bearish order block edge ~1818 (T2), and a measured-move extension at ~1785 (T3). Invalidation is a reclaim of the order block / SMA50, so the stop sits above at 1980, where the bearish continuation thesis breaks. This yields roughly 1.3R to 2.4R across targets. Conviction is moderate (0.65) — strong trend/momentum confluence, tempered by proximity to the swing low and bounce risk. Breakeven activates after T1.

## Signal

```
/place MT
Coin: #ETH/USDT
Leverage: -1
Direction: SHORT
Entry: 1) 1903 2) 1925 3) 1941
Target: 1) 1847/40% 2) 1818/35% 3) 1785/25%
Trigger-BE-Target: 1
Moving-Stop-Loss: 0
SL: 1980
Amount: 1.95%
Confirmation: 0
Force Open: 0
Conviction: 0.65
```