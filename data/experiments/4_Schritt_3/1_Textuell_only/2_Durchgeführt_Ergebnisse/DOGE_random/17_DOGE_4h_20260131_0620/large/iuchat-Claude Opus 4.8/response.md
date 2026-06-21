## Reasoning

Let me work through the DOGE/USDT 4h data carefully.

Current price: 0.11276

Trend context:

• SMA200 = 0.13293, SMA50 = 0.12172, SMA25 = 0.12026. Price is well below all major MAs. This is a clear downtrend on the 4h.

• EMA5 (0.11488) > price, EMA12 (0.11657), EMA26 (0.11896), EMA50 (0.12165). The EMAs are stacked bearishly (5<12<26<50) and price below all of them. Strongly bearish alignment.

• MACD = -0.002387, signal = -0.001955, histogram = -0.000433 and the histogram is expanding negative again (last few bars: -0.000343 → -0.000433). MACD crossed below signal and momentum is accelerating downward in the most recent candle.

• RSI6 = 26.3, RSI12 = 31.2, RSI24 = 35.1. Short-term RSI is approaching oversold but not extreme yet. RSI6 at 26 shows near-term sellers in control.

Recent price action: There was a sharp sell-off on 2026-01-29 (close 0.11619, big volume 14.7M) and 01-30 00:00 (0.11428, 26.7M volume — massive). Price bounced from the 0.11211 / 0.11215 low area. There were several bullish candlestick patterns around 01-30 (doji, harami, marubozu, spinning tops) suggesting a short-term bounce attempt. However, the most recent candle (01-31 04:00) closed at 0.11276 making a new local low at 0.11211 retest with close at 0.11276 — the bounce failed and price is rolling over again.

Key levels:

• Recent swing low: 0.11211 (01-30) and 0.11215 (Fib low). Strong support rejection noted at ~0.12 earlier but the more relevant recent low is 0.1121.

• The 01-31 04:00 candle had low of 0.12111... wait let me re-check: last row low = 0.112110, close 0.11276. So price tested 0.1121 area again and bounced slightly to 0.11276. This is a double-bottom-ish area near 0.1121.

• Fib retracement from swing high 0.1279 to swing low 0.11211: we're near the 100% (low). 23.6% = 0.12417, 38.2% = 0.12187.

Order blocks:

• bullish_order_block 0.113050-0.118710 (to 01-30 16:00) — price is currently below this, broke through it.

• bearish_order_block 0.114370-0.122340 and 0.115330-0.122420 overhead — these are resistance zones.

So price has broken below the bullish OB at 0.1130-0.1187, which is now resistance. That's bearish.

ATR14 = 0.002796. So roughly 0.0028 per 4h bar of volatility.

Decision: The dominant 4h trend is clearly bearish — price below all MAs, bearish EMA stack, MACD expanding negative, broke below bullish order block which now acts as resistance. The bounce attempt on 01-30 failed and price made another leg down.

Two strategy options:

• Mean reversion long off the 0.1121 double-bottom support with RSI near oversold and bullish candle patterns. Risk: trend is strongly down, catching falling knife.

• Trend-following short on a retrace into resistance (broken OB / EMAs).

Given the strong bearish structure, a trend-following short on a bounce into the broken support/OB zone offers better Winrate*R. Price is at 0.11276 right now, just under the 0.1130 OB lower bound. A retrace into the 0.1130-0.1145 zone (broken bullish OB / Fib 78.6% at 0.11549 / EMA26 0.11896) would be a high-probability short entry.

However, price is already near the lows. Shorting right at the lows risks a bounce. Better to set DCA entries on a bounce into resistance. Entry zone:

• Entry 1: 0.1135 (just into the broken OB)

• Entry 2: 0.1152 (Fib 78.6% 0.11549 + into OB)

• Entry 3: 0.1170 (deeper into OB / near pivot high 0.11769)

Targets to the downside:

• TP1: 0.1112 (just above swing low 0.11211, take partial before support) — actually slightly above the low to ensure fill. Use 0.1115.

• TP2: 0.1095 (psychological + measured move below the low)

• TP3: 0.1075

Stop loss: above the resistance / invalidation. The recent pivot high is 0.11769, the bearish OB tops at 0.12234. A stop above ~0.1195 (above EMA26 0.11896 and the OB) invalidates the short thesis. Let me place SL at 0.1198.

Let me check R:R for blended entry. Average entry roughly (0.1135+0.1152+0.1170)/3 = 0.11523. SL 0.1198 → risk = 0.00457.
TP1 0.1115 → reward 0.00373 (0.82R). TP2 0.1095 → 0.00573 (1.25R). TP3 0.1075 → 0.00773 (1.69R).
With first entry filling at higher price, R improves. This is decent.

But wait — is the bounce going to happen? Price is at 0.11276. RSI6=26, oversold-ish, and bullish candle patterns appeared. There's a real chance of a bounce into 0.1135-0.1155 which is exactly where we want to short. The broken bullish OB 0.1130-0.1187 provides natural resistance for the bounce to stall.

Conviction: Trend is clearly bearish (high confidence on direction), but we're shorting near a major support/double-bottom which adds risk of a deeper bounce or a base forming. I'll set conviction at 0.55. Amount = 3% * 0.55 = 1.65%.

Trigger-BE-Target: after TP1 (set to 1) — but since entries are staggered and first TP is close, I'll use BE after target 1. Actually with DCA shorts I prefer BE after target 2 to give room. I'll set Trigger-BE-Target: 1 to lock in quickly given knife-catch risk on the bounce side... Actually for a short into resistance, once TP1 hits move to BE makes sense. Set to 1.

Let me finalize the percentages: TP1 40%, TP2 35%, TP3 25%.

Final sanity: direction SHORT, entries above current price (we're selling into a bounce), all good. SL above invalidation 0.1198.

## Thought summary

DOGE/USDT 4h is in a clean downtrend. Price (0.11276) sits below SMA25/50/200 and below a bearishly stacked EMA ribbon (EMA5<12<26<50), with MACD freshly re-expanding to the downside (hist -0.000433, accelerating). The pair sold off hard on 01-29/01-30 on huge volume (26.7M bar) and broke below the bullish order block at 0.11305–0.11871, which now flips to overhead resistance. A bounce attempt around 01-30 (doji/harami/marubozu) failed, and the latest candle rolled back over after retesting the 0.1121 swing low. This is bearish for the 4h timeframe.

I favor a trend-following short on a relief bounce rather than chasing the lows. I want to sell into the broken order block / Fib confluence: first entry at 0.1135 (lower OB edge), DCA at 0.1152 (Fib 78.6% 0.11549) and 0.1170 (deeper into OB, near pivot high 0.11769). Invalidation is a reclaim above the order block and EMA26, so stop at 0.1198.

Targets ride the prevailing trend back toward and through the 0.1121 base: TP1 0.1115 (just above the double-bottom, partial), TP2 0.1095 (measured break of the low), TP3 0.1075. Blended R is favorable (~0.8R / 1.25R / 1.7R from average entry, better if only upper entries fill).

Caveat: we are shorting just above a tested double-bottom (0.1121) with RSI6 near oversold, so a deeper bounce/base is a genuine risk — hence moderate conviction (0.55) and reduced size (1.65%), with breakeven moved up after TP1.

## Signal

/place MT
Coin: #DOGE/USDT
Leverage: -1
Direction: SHORT
Entry: 1) 0.1135 2) 0.1152 3) 0.1170
Target: 1) 0.1115/40% 2) 0.1095/35% 3) 0.1075/25%
Trigger-BE-Target: 1
Moving-Stop-Loss: 0
SL: 0.1198
Amount: 1.65%
Confirmation: 0
Force Open: 0
Conviction: 0.55