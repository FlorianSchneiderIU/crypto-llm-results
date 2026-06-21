## Reasoning

Let me analyze the ETH/USDT 4h data carefully.

Price action overview:
The data shows a clear sequence. ETH bottomed around 2073-2096 in mid-March, then exploded upward in a strong rally from ~2096 (Mar 15 20:00) all the way to a peak of 2385.96 high (Mar 16 20:00), with close at 2352.87. That's a massive ~13% rally in about a day. Then it consolidated around 2316-2352 for a couple days (Mar 17-18 early), forming a top.

Then a sharp reversal: from 2340 (Mar 18 00:00) it dropped hard. Mar 18 08:00 closed 2269, Mar 18 12:00 dumped to close 2187 (low 2170), continuing down. The decline continued: Mar 19 12:00 low 2099, close 2118. Then a bounce/stabilization around 2118-2157.

Current price 2157.27, last close 2157.27.

Recent structure (last ~10 candles):
After the drop to 2099 low (Mar 19 12:00), price has been recovering and consolidating in a range roughly 2116-2167. The last several candles: 2151, 2150, 2141, 2134, 2132, 2146, 2153, 2155, 2157. This looks like a slow grind up / base building near 2150. Lower volume on these candles (3068, 3816, 5684) — declining volume, low conviction grind.

Moving averages:

• Price 2157 is BELOW sma25 (2202), BELOW sma50 (2183), but well ABOVE sma200 (2036).

• ema5 = 2151.7, ema12 = 2157.7, ema26 = 2174.9, ema50 = 2164.7.

• Price is below ema26 and ema50. The short EMAs are clustered around price (2151-2175), suggesting compression.

• sma25 (2202) is above sma50 (2183) still, but they are converging — the 25 has been falling sharply (was 2250 a few candles ago, now 2202) while 50 is flatter. A potential bearish cross of sma25 below sma50 could be forming as 25 drops fast.

So MA structure: short-term bearish (price below 25/50 SMA and below ema26/50), long-term still bullish (above sma200). Mid-term momentum has rolled over from the big rally.

MACD:
MACD = -17.16, signal = -14.86, histogram = -2.30. MACD is negative but histogram has been improving (becoming less negative): -9.17, -6.46, -4.20, -2.30. So bearish momentum is fading — histogram contracting toward zero. This suggests the downward momentum is decelerating and a potential bullish crossover could be approaching, but MACD still below signal and below zero (bearish bias overall).

RSI:
rsi6 = 51.48, rsi12 = 44.59, rsi24 = 48.70. RSI6 recovered from oversold (was 17.36 at the low) back to ~51, neutral. rsi12 at 44.6 (slightly bearish/neutral). These are mid-range, recovering. Not overbought, not oversold. Neutral with slight recovery.

ATR:
ATR14 = 38.25, declining from ~51 during the drop. Volatility contracting. ATR as % of price = 38.25/2157 ≈ 1.77%. This is useful for stops.

Key levels:

• Recent swing low: 2099.02 (Mar 19 12:00), also 2104.96. Strong support zone ~2099-2105.

• Below that: 2078-2068 (the early-March base around 2068-2096), and round 2100.

• Resistance: 2167-2177 (recent local highs and ema26/ema50 cluster), then 2202 (sma25), then 2220, then the 2270-2290 area, then the 2385 peak.

• Current price sits right in the middle of a 2099-2177 range, near the lower part of the prior consolidation.

Synthesis / Strategy decision:

The big picture: a strong impulsive rally to 2385, then a ~12% correction to 2099, now consolidating around 2150. The correction retraced a large portion of the rally. The 2099 low held and price is grinding back up with fading bearish momentum (MACD histogram contracting, RSI recovering from oversold).

Long-term trend (sma200) is still up. The question is whether this is a higher low forming (bullish continuation) or a lower-high before more downside.

Bearish factors:

• Price below sma25, sma50, ema26, ema50.

• MACD still negative and below signal.

• Declining volume on the bounce = weak demand.

• sma25 falling toward sma50.

Bullish factors:

• Above sma200 (macro uptrend intact).

• MACD histogram improving (momentum deceleration).

• RSI recovered off oversold.

• 2099 support held; price building a base.

• The grind-up over last 5 candles is slow but positive.

This is a mixed/choppy environment. For maximizing Winrate * R, I want a high-probability setup. A clean approach here: the 2099-2105 zone is a well-defined support that held the correction. A mean-reversion / support-bounce long entering on a pullback toward that zone offers good R:R, because the macro trend is still up (above sma200) and momentum is decelerating bearishly.

Rather than chase the grind at 2157 (which is mid-range, right under resistance at 2167-2177), I'd prefer to enter on a dip. I'll structure a long with a primary entry slightly below current price near range support, and a DCA at the strong 2099-2105 support.

Entry plan (LONG, support reclaim / pullback):

• Entry 1: ~2138 (near the lower consolidation / recent closes, slight discount to current)

• Entry 2 (DCA): ~2105 (top of the strong 2099-2105 support zone)

Targets (resistance levels above):

• TP1: 2177 (ema26/recent local high cluster) — take majority here given choppy tape.

• TP2: 2202 (sma25)

• TP3: 2240 (mid-resistance)

Stop loss: Must be below the 2099 swing low to invalidate the bullish base. With ATR ~38, place SL below 2099 with a buffer: ~2078 (below the early-March base low of ~2078.72 and clearly below 2099). I'll use 2078.

Let me compute R:R for entry 1 at 2138, SL 2078: risk = 60. To TP1 2177 = +39 (0.65R), TP2 2202 = +64 (1.07R), TP3 2240 = +102 (1.7R). With DCA at 2105 averaging entry lower, R improves. Average entry if both fill (equal): (2138+2105)/2 = 2121.5, risk to 2078 = 43.5. To TP1 2177 = +55.5 (1.28R), TP2 2202 = +80.5 (1.85R), TP3 2240 = +118.5 (2.7R). Good.

Given the mixed signals (price below short MAs, MACD still negative), conviction is moderate. I'll set conviction ~0.5. Amount = 3% * 0.5 = 1.5%.

Trigger-BE-Target: after TP1 (level 1) move to BE — protect against the chop. Set to 1.

This is a reasonable mean-reversion-to-trend long off support. Let me weight targets: front-load given choppy market — TP1 50%, TP2 30%, TP3 20%.

## Thought summary

ETH printed a strong impulsive 4h rally from ~2096 to a peak of 2386 (Mar 16), then corrected ~12% into a 2099 swing low (Mar 19) before stabilizing. Price now trades at 2157, in the lower half of a 2099–2177 range.

Trend read by timeframe:

• Macro (sma200 at 2036): bullish — price comfortably above, uptrend intact.

• Mid/short MAs: bearish — price is below sma25 (2202), sma50 (2183), ema26 (2175) and ema50 (2165); sma25 is falling fast toward sma50, reflecting the correction.

• Momentum: improving from bearish extreme. MACD histogram has contracted four candles in a row (-9.2 → -6.5 → -4.2 → -2.3), so downside momentum is decelerating, though MACD (-17.2) is still below signal and below zero. RSI6 recovered from 17 (oversold at the low) back to ~51, RSI12 ~45 — neutral, recovering. ATR14 contracting (51 → 38), volatility cooling.

Net: macro-bullish, short-term corrective but stabilizing on a held 2099–2105 support with fading bearish momentum and contracting volatility — a textbook spot for a support-based long into the prevailing higher-timeframe uptrend. Caveat: the bounce is on declining volume (weak demand) and price sits under short MAs, so conviction is only moderate; I prefer to buy a dip rather than chase the mid-range grind.

Plan: LONG with a primary entry at 2138 (slight discount to spot, near range base) and a DCA at 2105 (top of the strong 2099–2105 support that capped the correction). Targets at resistance: 2177 (ema26/local high cluster), 2202 (sma25), 2240 (mid-resistance), front-loaded given the choppy tape. Stop at 2078 — below the 2099 swing low and the early-March 2079 base, invalidating the bullish structure. Average-entry R:R reaches ~1.3R/1.8R/2.7R. Breakeven activated after TP1. Conviction 0.5, so amount 1.5%.

## Signal

/place MT
Coin: #ETH/USDT
Leverage: -1
Direction: LONG
Entry: 1) 2138 2) 2105
Target: 1) 2177/50% 2) 2202/30% 3) 2240/20%
Trigger-BE-Target: 1
Moving-Stop-Loss: 0
SL: 2078
Amount: 1.5%
Confirmation: 0
Force Open: 0
Conviction: 0.5