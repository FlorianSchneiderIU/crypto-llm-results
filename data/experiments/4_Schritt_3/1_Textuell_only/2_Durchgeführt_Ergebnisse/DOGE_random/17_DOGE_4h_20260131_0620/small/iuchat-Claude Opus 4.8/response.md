## Reasoning

Let me work through the DOGE/USDT data carefully.

Current price: 0.11276. The last candle (2026-01-31 04:00) closed at 0.11276 with a low of 0.11211. So we're sitting right near the lows.

Trend structure (4h):

• SMA200 = 0.13293, SMA50 = 0.12172, SMA25 = 0.12026. Price (0.11276) is well below all major MAs. This is a clear downtrend on the 4h.

• EMA stack: ema5=0.11488, ema12=0.11657, ema26=0.11896, ema50=0.12165. Fully bearish stacked (price < ema5 < ema12 < ema26 < ema50). Strong bearish alignment.

• MACD = -0.002387, signal = -0.001955, histogram = -0.000433 and turning more negative again. MACD is below signal and histogram is expanding negative — momentum is bearish and re-accelerating to the downside after a brief bounce.

Recent price action:

• There was a rally from ~0.116 (Jan 27) to a high of 0.1277 (Jan 28 08:00). Then a sharp rejection.

• From Jan 29 onward, strong selloff: 0.125 -> 0.116 -> 0.114 -> recovered to ~0.1177 -> now back down to 0.11276. Lower highs and lower lows.

• Key recent swing low: 0.11215 (Jan 30 00:00) and 0.11224 (Jan 30 04:00). Current candle low 0.11211 just matched/slightly broke this support zone (~0.1121-0.1122).

• Volume on down candles is high (26M, 20M, 14M) — distribution/selling pressure confirmed.

RSI:

• rsi6 = 26.3, rsi12 = 31.2, rsi24 = 35.1. Short-term RSI is oversold-ish but not extreme. RSI24 still 35, room to fall. The trend RSIs are bearish but the rsi6 oversold suggests possible short-term bounce risk.

ATR: ~0.0028 (4h). Volatility elevated due to the selloff.

Decision:
The dominant read is bearish: price below all MAs, bearish EMA stack, MACD expanding negative, lower highs/lower lows, high-volume selling. The cleanest high-probability play is trend-following short on rallies (sell into strength toward broken support/resistance).

However, price is currently sitting right at the support zone 0.1121-0.1122 with rsi6 oversold (26). Shorting right here at the lows risks a bounce. A trend-following short with DCA entries on a retrace into resistance offers better R.

Resistance levels for short entries:

• ema12 ≈ 0.1166, ema26 ≈ 0.1190

• Prior breakdown zone 0.1155-0.1158 (Jan 29 close area)

• Stronger resistance 0.1177 (Jan 30 16:00 high), 0.1180-0.1190

Entry plan (short, scaling into a bounce):

• Entry 1: 0.1150 (retest of broken support-turned-resistance / near ema toward 0.1155)

• Entry 2: 0.1178 (retest of the Jan 30 swing high zone / near ema26)

Targets (downside):

• The breakdown target. Below 0.1121 the next support comes from the measured move. The selloff has been strong.

• TP1: 0.1121 (recent low) — partial

• TP2: 0.1100 (round number, psychological)

• TP3: 0.1075

• TP4: 0.1050

Stop loss: Above the structure. The recent bounce high was 0.1187 (Jan 30 16:00) and the larger swing high was 0.1277. If price reclaims above ema50 (~0.1216) and the 0.1190 area decisively, the short thesis weakens. I'll place SL at 0.1215 (above ema50 and above the recent bounce highs). This gives DCA2 at 0.1178 a buffer of ~0.0037.

Let me check R:R. Average entry if both fill: (0.1150+0.1178)/2 = 0.1164. SL 0.1215 -> risk ~0.0051. TP toward 0.1075-0.1050 -> reward ~0.009-0.011. R ~1.8-2.1. Reasonable. If only entry 1 fills at 0.1150, SL 0.1215 risk 0.0065, to TP3 0.1075 reward 0.0075, R~1.15; to TP4 R~1.5.

Conviction: The trend is clearly bearish and aligned across MAs/MACD — that supports the short. But rsi6 oversold at the lows and price sitting on support means a bounce could be shallow (entries may not fill) or the support could hold and reverse. Medium conviction. I'll set conviction 0.55.

Amount = 3% * 0.55 = 1.65%.

Trigger-BE-Target: 1 (after TP1 hits at 0.1121, move to breakeven to protect the scaled position).

This is a trend-following short into a bounce. Favorable.

## Thought summary

DOGE/USDT is in a clear 4h downtrend. Price (0.11276) trades below SMA25/50/200 and below a fully bearish-stacked EMA ribbon (ema5 0.1149 < ema12 0.1166 < ema26 0.1190 < ema50 0.1217). MACD is below signal with the histogram expanding negative again (-0.00043) after a failed bounce — momentum is re-accelerating down. Structure shows clean lower highs / lower lows since the 0.1277 rejection on Jan 28, with the selloff on heavy volume (26M, 20M, 14M on down candles = distribution).

Price is now resting on the 0.1121–0.1122 support zone, and rsi6 is oversold at 26 — so shorting right at the lows risks a bounce. The higher-quality setup is a trend-following short that scales into a relief rally toward broken support-turned-resistance: 0.1150 (first reaction zone) and 0.1178 (Jan 30 swing high / near ema26). This is bearish for the 4h timeframe and the entries sell strength rather than chase the lows.

Stop is placed at 0.1215, just above ema50 and the recent bounce highs — a decisive reclaim there invalidates the breakdown thesis. Targets ride the downtrend: 0.1121 (recent low, take partial and move to BE), then 0.1100 (round number), 0.1075 and 0.1050 as the measured continuation. Blended R:R on both entries is roughly 1.8–2.1.

Conviction is medium (0.55): trend, MA alignment and MACD all favor shorts, but oversold short-term RSI at support could produce a shallow bounce that doesn't fully fill the DCA, or a temporary hold of support. Amount sized accordingly at ~1.65%.

## Signal

```
/place MT
Coin: #DOGE/USDT
Leverage: -1
Direction: SHORT
Entry: 1) 0.1150 2) 0.1178
Target: 1) 0.1121/30% 2) 0.1100/30% 3) 0.1075/20% 4) 0.1050/20%
Trigger-BE-Target: 1
Moving-Stop-Loss: 0
SL: 0.1215
Amount: 1.65%
Confirmation: 0
Force Open: 0
Conviction: 0.55
```