## Reasoning

Let me work through the ETH/USDT 4h data and chart.

Current price: 1895.28. This is near the lows of the visible range.

Price structure:

• Range from mid-Feb: ETH traded mostly between ~1907 and ~2038 since Feb 16, a broad consolidation/distribution. The 2038.99 high (Feb 18) marked a lower high vs earlier 2091/2096 area.

• On Feb 23 00:00 there was a sharp dump: candle open 1957.90, low 1847.02, close 1863.00 on volume 45581 (a big spike). This broke below the prior consolidation floor (~1907/1923). That's a clear bearish breakdown.

• After the dump, there was a relief bounce: 1885.60 -> 1915.41 -> but then 1895.28 (current). So the bounce stalled below the broken support (~1907-1923 now acting as resistance), and the latest candle is back down to 1895.

Moving averages:

• ema5 (1907.94) > price (1895.28)? ema5 = 1907.94, price 1895.28 below ema5.

• ema12 = 1929.62, ema26 = 1948.24, ema50 = 1970.22. Price is below all of them. Strongly bearish stacking (ema5 < ema12 < ema26 < ema50).

• sma25 = 1950.75, sma50 = 1965.31, sma200 = 2318.84. Price massively below sma200 → larger downtrend.

MACD: macd = -18.61, signal = -10.86, histogram = -7.76 and expanding negative again after the brief recovery. The histogram had turned positive Feb 20-22 (small bounce attempt), but the Feb 23 dump flipped it sharply negative. Bearish momentum re-accelerating.

RSI: rsi6 = 36.94, rsi12 = 38.57, rsi24 = 41.68. On the dump RSI6 hit 16 (oversold) at the 1847 low, bounced, now rolling back down ~37. Not yet oversold again, room to fall. Bearish but not extreme.

ATR14 = ~34.94. Decent volatility, expanded with the dump.

Bollinger: price dumped to lower band (~1850 area), bounced toward mid band but failing. Bands widening = volatility expansion to downside.

Key levels:

• Resistance: 1907 (broken floor / FVG / prior LIQ zone), 1923-1929, ~1948 (ema26), ~1955-1968.

• Support: 1863 (Feb 23 close), 1847 (recent low), then psychological 1800.

Strategy decision:
The bias is clearly bearish: breakdown from range on heavy volume, bearish EMA stacking, MACD re-expanding negative, price below sma200. The current price (1895) is in a no-man's zone after a failed bounce.

For a high quality setup maximizing Winrate*R, I prefer to SHORT the retest of the broken support / resistance cluster rather than chase here. Ideal entries: a fill at current 1895 (small), and DCA higher into the 1907 broken floor and ~1923 resistance. This gives a better blended entry with the breakdown structure supporting continuation.

Stop loss: place above the resistance cluster. The bounce high was ~1915 intraday, ema26 at 1948, the broken structure ~1923-1929. A stop above 1948 (ema26 / structural) gives room. I'll set SL at 1952 (above ema26 and the 1948 swing area). Actually the Feb 23 bounce only reached 1928 high. A reclaim above ~1948 (ema26) would invalidate the breakdown thesis. SL = 1952.

Targets (continuation lower):

• TP1: 1863 (Feb 23 close, first support) — take a good chunk.

• TP2: 1847 (recent swing low).

• TP3: ~1820.

• TP4: 1800 psychological.

Let me check R. Blended entry: with entries 1895, 1908, 1922 — let's roughly average. If we use a 3-entry ladder, blended ~1908. SL 1952 → risk ~44 from blended. TP1 1863 → ~45 reward (≈1R), TP2 1847 → ~61, TP3 1820 → ~88 (2R), TP4 1800 → ~108. Reasonable R given the strong bearish structure.

Conviction: Bearish structure is strong (breakdown, EMA stacking, MACD), but price is near lows and a bounce already happened, plus RSI not confirming continuation forcefully yet. Moderate-high conviction ~0.6.

Amount = 3% * 0.6 = 1.8%.

Weighting targets: TP1 40%, TP2 25%, TP3 20%, TP4 15%.

Trigger-BE-Target: 1 (after TP1, move to BE since this is a short into a falling market and we want to protect on a possible bounce).

## Thought summary

ETH/USDT 4h is in a confirmed bearish breakdown. After a multi-day distribution range (~1907–2038), price dumped hard on the Feb 23 00:00 candle (open 1957.90, low 1847.02, close 1863.00) on a strong volume spike (~45.6k), slicing through the prior range floor at ~1907–1923. The subsequent relief bounce stalled near 1915–1928 and is already rolling over, with the latest print back at 1895.28 — a classic break-and-retest setup from the underside.

Trend/momentum is uniformly bearish: EMAs are stacked down (ema5 1907.9 < ema12 1929.6 < ema26 1948.2 < ema50 1970.2) with price below all of them, and price is far under sma200 (2318) confirming the higher-timeframe downtrend. MACD re-expanded to the downside (macd -18.6, signal -10.9, histogram -7.8) after the brief Feb 20–22 bounce attempt failed. RSI6 hit oversold (~16) at the 1847 low, bounced, and is now rolling back down to ~37 — bearish, with room before becoming extreme. Bollinger bands are widening with price hugging the lower half, confirming downside volatility expansion (ATR ~35).

Plan: short the retest of the broken floor / resistance cluster. I ladder entries from the current price up into the 1907 broken support and the ~1922 resistance for a better blended fill. Stop sits above the ema26 / structural invalidation at 1952 — a reclaim there would negate the breakdown. Targets step down to the Feb 23 close (1863), the recent swing low (1847), then extension levels at 1820 and the 1800 psychological round number. BE is activated after TP1 to protect against a sharp bounce. Conviction is moderate-high (0.6) given strong bearish structure but proximity to recent lows, sizing 1.8%.

Entries: 1895.0, 1908.0, 1922.0. Targets: 1863 / 1847 / 1820 / 1800. SL: 1952.

## Signal

```
/place MT
Coin: #ETH/USDT
Leverage: -1
Direction: SHORT
Entry: 1) 1895.0 2) 1908.0 3) 1922.0
Target: 1) 1863/40% 2) 1847/25% 3) 1820/20% 4) 1800/15%
Trigger-BE-Target: 1
Moving-Stop-Loss: 0
SL: 1952.0
Amount: 1.8%
Confirmation: 0
Force Open: 0
Conviction: 0.6
```