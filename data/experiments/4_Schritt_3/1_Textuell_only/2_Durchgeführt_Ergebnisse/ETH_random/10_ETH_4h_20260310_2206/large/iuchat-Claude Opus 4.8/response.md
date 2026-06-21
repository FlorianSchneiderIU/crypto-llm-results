## Reasoning

Let me work through the ETH/USDT 4h data.

Current price: 2036.62

Recent price action / structure:

• The market had a strong rally from the 1911 low (2026-03-08 20:00) up to 2086 (2026-03-10 12:00 high), then rejected at 2090.27 (strong resistance rejection noted, 2.5% rejection). Last two candles: 2037.19 close then 2036.62 close — stalling right under resistance.

• Before that, there was a big drop from the 2198.94 swing high (2026-03-04 16:00) down to 1911.11 (2026-03-08 20:00). So we have a swing high 2198.94 and swing low 1911.11 — that's the Fib reference range.

• The recovery from 1911 to 2086 retraced about 61% of that down move (Fib 61.8% = 2021, Fib 50% = 2055). Current price 2036 sits between the 50% and 61.8% fib levels.

Moving averages (4h):

• ema5 = 2042.99, ema12 = 2027.24, ema26 = 2014.88, ema50 = 2008.84

• sma25 = 1993.32, sma50 = 2021.24, sma200 = 1993.06

• Price 2036 is above sma25, sma50, sma200, and above all EMAs except slightly below ema5. The EMA stack is bullish (ema5 > ema12 > ema26 > ema50). Short-term trend turned up after the rally.

MACD:

• MACD = 12.36, signal = 3.78, histogram = +8.58. MACD is positive and above signal — bullish momentum, but histogram is declining from +13.26 (two bars ago) to +10.76 to +8.58. Momentum is fading as price stalls under 2090 resistance.

RSI:

• rsi6 = 53.6, rsi12 = 54.6, rsi24 = 52.8. Neutral, cooled off from the rally peak (rsi6 hit 75 at the top). No oversold/overbought signal. Mid-range, room to move either direction.

ATR: ~45.75 on 4h. Decent volatility. Useful for stop sizing.

Candlestick patterns (most recent):

• 2026-03-10 20:00: doji bullish + spinning_top bearish — indecision at current level.

• 2026-03-10 16:00: engulfing_bearish — bearish reversal candle after the rejection at 2090.

• 2026-03-10 08:00: shooting_star bearish — at the top, classic reversal warning.

• These together suggest the rally has stalled and we may pull back.

Order blocks / FVG:

• bullish_order_block 2008.90–2086.00 (2026-03-10 12:00) — current price is inside this OB lower portion. This is supportive.

• bullish_order_block 1963.44–2032.84 (2026-03-09 12:00) — below current price, a deeper support zone.

• bearish_order_block 1966.28–2087.48 (2026-03-06 12:00) — overlapping resistance zone.

Pivots:

• pivot_high 2053.43 (2026-03-09 16:00) — local resistance just above.

• pivot_low 1989.20 (2026-03-09 20:00) — local support below.

• pivot_low 1911.11 — major swing low.

Volume: No fresh volume spikes in the recent rally — the rally to 2086 came on decreasing volume relative to the earlier sell-off spikes. The breakout volume on 03-10 12:00 (46637) was decent but the rejection followed.

Synthesis:

• Bigger picture: We had a big drop (2198 → 1911), then a bounce that retraced to ~61.8% fib and got rejected at 2090 resistance. This is a textbook resistance rejection within a fib retracement zone. The bearish engulfing + shooting star + the strong rejection at 2090.27 are bearish short-term signals.

• However, the underlying EMA structure is bullish (price above sma200, ema stack positive, MACD positive). So this is a conflicted picture: medium-term up bias from the bounce, but immediate exhaustion at resistance.

There are two plausible setups:

• SHORT the rejection at 2090 resistance/fib zone, targeting the 1989 pivot / lower OB.

• LONG a pullback into the 2008–2021 support (bullish OB + fib 61.8% + ema26/ema50 confluence), targeting a retest of 2086/2090.

Given the strong rejection at 2090, the bearish reversal candles, and fading MACD histogram, the immediate momentum favors a pullback. But the broader trend is up and price holding above key MAs.

I think the highest-probability, best R:R play is a LONG on a pullback into support. Reasoning: the trend off the 1911 low is up, price is above all major MAs and sma200, and there's strong confluence support at 2008–2021 (bullish OB 2008.90 lower bound, fib 61.8% 2021, ema26 2014.88, ema50 2008.84). A dip into that zone is a high-quality buy with a tight stop below the 1989 pivot. The risk with a short here is fighting the bullish MA structure and getting squeezed back up.

Let me design the LONG:

• Entry 1: 2018 (near fib 61.8% 2021 / ema26 2014.88, top of confluence)

• Entry 2 (DCA): 2002 (bullish OB upper region / ema50 2008.84 area, deeper into OB 2008.90 — actually let me put it at 2005, inside OB and at ema50)

• Let me set Entry 1 = 2019, Entry 2 = 2002.

Stop loss: below the 1989 pivot low and the OB. The 1989.20 pivot is key support. A break below invalidates the bullish thesis. Place SL below at ~1978 (below pivot, gives buffer ~ATR distance from DCA entry). 1989 - some buffer. ATR is ~46. From DCA entry 2002, a stop at 1978 = 24 points (about 0.5 ATR) — maybe too tight given 4h ATR. Let me place SL at 1972 (below fib 78.6% 1972.7 and below the 1989 pivot comfortably). From entry 2002, that's 30 points; from entry 2019 that's 47 points (~1 ATR). Reasonable.

Actually, let me reconsider — placing SL just under 1972.7 fib gives strong structural protection. SL = 1971.

Targets (LONG):

• TP1: 2053 (pivot high 2026-03-09, fib... actually just under fib 50% 2055) — first resistance.

• TP2: 2086 (top of bullish OB, prior high)

• TP3: 2090 (resistance) — too close to TP2. Let me use TP3 = 2105 (above resistance, fib 38.2% 2088.99 broken, extension toward 2130 fib 23.6%).

• Let me set TP1 = 2052, TP2 = 2086, TP3 = 2110.

R:R check using weighted: Entry avg ~ (2019+2002)/2 = 2010.5. SL 1971 → risk 39.5.

• TP1 2052 → +41.5 (1.05R)

• TP2 2086 → +75.5 (1.9R)

• TP3 2110 → +99.5 (2.5R)
Reasonable R distribution.

Allocate percentages: TP1 40%, TP2 35%, TP3 25%.

Conviction: The setup is conflicted (bullish MA structure vs bearish rejection candles). It's a pullback-buy that requires price to come down to support first; entry is contingent. Trend-following with the medium bias. I'd rate conviction moderate, ~0.5. Amount = 3% * 0.5 = 1.5%.

Trigger-BE-Target: 1 (activate breakeven after TP1).

This is a solid plan. Let me write it.

## Thought summary

ETH/USDT 4h is at a decision point. From the 1911.11 swing low (03-08 20:00) price bounced to 2086 (03-10 12:00) but got firmly rejected at the 2090.27 resistance (2.5% rejection), printing a shooting star (03-10 08:00) and a bearish engulfing (03-10 16:00), with the latest doji/spinning top showing indecision right under resistance — short-term bearish/exhaustion signals. MACD remains positive (12.36 > signal 3.78) but the histogram is fading (13.26 → 10.76 → 8.58), confirming momentum is cooling into the resistance.

Despite the immediate stall, the underlying structure is bullish: price (2036) holds above sma200 (1993), sma50 (2021) and the full EMA stack is positive (ema5 2043 > ema12 2027 > ema26 2015 > ema50 2009). The bounce stalled near the 61.8% fib (2021) / 50% fib (2055) zone, leaving a strong confluence support band at 2008–2021: bullish order block (2008.90 lower bound), ema26/ema50, and fib 61.8%.

Strategy: trend-following pullback LONG. Rather than chase or fight the bullish MA structure with a short, I want to buy a dip into the 2008–2021 confluence support, which offers the best Winrate × R. Entry 1 at 2019 (top of confluence / fib 61.8% / ema26), DCA Entry 2 at 2002 (into the bullish OB / ema50). Stop below the 1989 pivot low and the 78.6% fib (1972.7) at 1971 — a break there invalidates the bullish recovery. Targets: TP1 2052 (just under fib 50% / pivot-high cluster), TP2 2086 (prior high / top of OB), TP3 2110 (resistance breakout extension toward the 23.6% fib at 2131). Breakeven activated after TP1.

Weighted entry ~2010.5, SL 1971 → ~39.5 risk; TP1 ≈ 1.05R, TP2 ≈ 1.9R, TP3 ≈ 2.5R. Conviction moderate (0.5) due to the conflict between bullish MA structure and the bearish rejection candles, and because entry is contingent on a pullback. Amount = 3% × 0.5 = 1.5%.

## Signal

```
/place MT
Coin: #ETH/USDT
Leverage: -1
Direction: LONG
Entry: 1) 2019 2) 2002
Target: 1) 2052/40% 2) 2086/35% 3) 2110/25%
Trigger-BE-Target: 1
Moving-Stop-Loss: 0
SL: 1971
Amount: 1.5%
Confirmation: 0
Force Open: 0
Conviction: 0.5
```