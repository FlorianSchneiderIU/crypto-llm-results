## Reasoning

Let me work through the ETH/USDT 4h data and charts using SMC logic.

Macro context (full chart): ETH had a major downtrend from ~3050 (late Jan) down to a low of 1746.08 (~Feb 7), then chopped sideways in a broad range roughly 1800–2150 through late Feb/early March. SMA200 is way up at ~2059 and declining, so the larger trend is still bearish/recovering. Price is now testing that SMA200 region (~2059) right at current price 2054.77. This is significant — the 200 SMA on 4h is a major dynamic resistance.

Recent structure (last ~2 weeks): A range has formed between roughly 1800/1835 (range lows) and 2148.53 (range high, the swept high on Feb 25). Inside this range:

• 2148.53 is the obvious buy-side liquidity / range high (marked LIQ on chart at ~2150).

• Range lows around 1835–1887 and the deeper 1800.

• Recent pivots: pivot_low 1907.30 (Mar 1), pivot_high 1989.18 (Mar 2), pivot_low 1919.48 (Mar 2), pivot_high 2090.27 (Mar 2), pivot_low 1929.17 (Mar 3).

Current price action: The last candle (Mar 4 08:00) is a strong bullish engulfing, close 2054.77, high 2092.85, volume 52592 (volume spike, OBV bull). Price rallied from the 1929.17 pivot low (Mar 3) up through ~2054. This is a strong displacement leg up. RSI6 = 70.7, RSI12 = 61.8 — getting toward overbought on fast RSI. MACD histogram just turned positive (3.1), MACD crossed above signal — bullish momentum building.

Key resistance: The S/R event explicitly flags "Strong resistance rejection at 2090.27 (1.7% rejection, close 2054.77)". So price just tagged 2090.27 (the Mar 2 pivot high) and got rejected, closing back at 2054.77. This 2090 area = local supply / bearish order block (2063.66–1939.21 bearish OB to Feb 27, and the broader bearish OB 1929.13–2096.74 to Feb 15). Also Fib 23.6% = 2066.28 sits just above current price. Price is now in premium relative to the 2148/1800 swing (50% = 1974).

SMC interpretation: Current price is sitting at/just below confluent resistance: SMA200 (~2059), Fib 23.6% (2066), the 2090 rejection level, and the upper end of the bearish order block zone (up to ~2096). Price is in premium of the macro range. We just got a rejection wick at 2090. Above 2090 sits the range high liquidity at 2148.53 (buy-side liquidity / stops).

Two scenarios:

• Short the premium rejection: Price is in premium, tagged 2090 supply (bearish OB + SMA200 confluence), rejected 1.7%. Mean-reversion short back toward the range mid / discount (1974 / 1929 / 1907). This aligns with SMC: shorting in premium into a supply zone after a rejection, targeting downside liquidity (the equal lows / pivot lows at 1929, 1907, and deeper liquidity below 1887/1835).

• Long continuation toward 2148 liquidity: The last candle is a strong bullish engulfing with volume spike and OBV bull. Momentum (MACD turning up) is bullish. But longing here is buying into premium directly under a confirmed rejection at 2090 and the SMA200 — that's "longing high in premium" which the framework warns against unless breakout is clearly confirmed. We have a rejection, not a clean break above 2090. So a long here is lower-probability until 2090/2096 is reclaimed with displacement.

Decision: The cleaner SMC setup is the short from premium. We have: liquidity context (price reaching up toward 2148 sell-side hunt area but rejected at 2090 supply), premium location, a confirmed strong resistance rejection at 2090.27, SMA200 dynamic resistance, and a bearish order block zone. The invalidation is a clean break/close above 2090–2096 (better SL above the 2148.53 range high to avoid the obvious 2090 stop hunt — but that's a wide stop; place SL above 2096 OB / above the rejection structure, with buffer above ~2100).

Actually, for R-multiple optimization: if I short near current 2054.77 with a DCA higher into the 2080–2090 supply, and stop above ~2100 (above the bearish OB top 2096.74 + buffer), targets at the downside liquidity pools.

Let me define entries:

• Entry 1: 2066 (Fib 23.6%, into the supply — slightly above market, a retrace into imbalance/OB; current price 2054.77 so this is a limit short on a small bounce).

• Entry 2 (DCA): 2086 (deeper into the 2090 rejection / supply zone).

This gives a better average short fill in premium rather than chasing.

Stop loss: above the bearish OB top (2096.74) and above the 2090 rejection. A close above invalidates the supply. The range high 2148.53 is the ultimate invalidation but that's too wide. Given the rejection structure, I'll place SL at 2101.5 — just above 2096.74 OB / 2100 round, beyond the immediate liquidity. This keeps it beyond the OB invalidation but not at the most obvious 2090.

Targets (downside liquidity pools):

• TP1: 2008 (near the 1996–2008 minor support / above pivots) — actually let me use the recent pivot lows.

• TP1: 1989 (pivot high Mar 2, now interim support / round level area)

• TP2: 1929 (pivot low Mar 3, sell-side liquidity)

• TP3: 1907 (pivot low Mar 1, deeper sell-side liquidity)

• TP4: 1887 (range low liquidity)

Let me compute R. Average entry: (2066 + 2086)/2 = 2076. SL 2101.5 → risk ≈ 25.5.

• TP1 1989 → reward 87 (~3.4R)

• TP2 1929 → 147 (~5.8R)

• TP3 1907 → 169 (~6.6R)
Good R-multiples.

But wait — momentum is currently bullish (engulfing, MACD turning up, OBV bull). There's genuine risk of a push to 2148 liquidity first. That lowers conviction on the short. However the explicit strong rejection at 2090 and premium positioning support the mean-reversion short. I'll moderate conviction to ~0.55–0.6 because the immediate momentum is up against me and we're countertrend to the very last candle. The DCA into 2086 helps capture a retest.

Conviction 0.55 → Amount = 3% * 0.55 ≈ 1.65%.

Let me set Trigger-BE-Target = 1 (move to BE after TP1, sensible given countertrend risk). Moving-Stop-Loss 0.

Target percentages: TP1 1989/40%, TP2 1929/30%, TP3 1907/20%, TP4 1887/10%.

This is a mean-reversion short from premium/supply with clear liquidity targets.

## Thought summary

Macro (full chart): ETH is in a recovery range after the Jan–Feb selloff that bottomed at 1746. The 4h SMA200 (~2059, still sloping down) sits right at current price, acting as major dynamic resistance. Price is range-bound roughly 1800–2148, and right now we are in the upper third (premium) of that range.

Structure (recent): The range high / buy-side liquidity is 2148.53 (the swept high marked LIQ). The latest leg pushed from the Mar 3 pivot low 1929.17 up to 2092.85, where it was rejected — the data explicitly flags a strong resistance rejection at 2090.27 (1.7% rejection, close 2054.77). That 2090 zone is confluent supply: top of the bearish order block (up to ~2096.74), the Mar 2 pivot high 2090.27, the SMA200 (~2059), and Fib 23.6% at 2066. Price is therefore parked in premium directly under a confirmed rejection.

Read: This is a textbook SMC mean-reversion short from premium into supply. Bearish factors: rejection at 2090 supply/OB, price in premium of the macro range, SMA200 dynamic resistance overhead, and clean downside liquidity pools resting at the prior pivot lows (1929, 1907) and range lows (1887). Bullish caveat (why conviction is moderate, not high): the last 4h candle is a strong bullish engulfing with a volume spike and OBV bull print, and MACD just crossed up with a positive histogram — short-term momentum is up, and a sweep of 2148 liquidity before reversal is possible. To manage that, I sell into strength with a layered entry (limit short at Fib 23.6% 2066 and a DCA deeper into the 2086 supply) and place the stop above the 2096 order-block top / 2100 round, beyond the immediate liquidity rather than at the obvious 2090 level.

Plan: Average short ~2076, invalidation 2101.5 (close above the supply OB negates the rejection thesis). Targets walk down the liquidity ladder: 1989 (interim pivot), 1929 (sell-side liquidity), 1907 (deeper pivot), 1887 (range-low liquidity). Risk ≈ 25 pts, with TP2 alone ~5.8R, giving a strong Winrate×R profile despite countertrend timing. Conviction 0.55; size 1.65%. BE after TP1 given the countertrend nature.

## Signal

/place MT
Coin: #ETH/USDT
Leverage: -1
Direction: SHORT
Entry: 1) 2066 2) 2086
Target: 1) 1989/40% 2) 1929/30% 3) 1907/20% 4) 1887/10%
Trigger-BE-Target: 1
Moving-Stop-Loss: 0
SL: 2101.5
Amount: 1.65%
Confirmation: 0
Force Open: 0
Conviction: 0.55