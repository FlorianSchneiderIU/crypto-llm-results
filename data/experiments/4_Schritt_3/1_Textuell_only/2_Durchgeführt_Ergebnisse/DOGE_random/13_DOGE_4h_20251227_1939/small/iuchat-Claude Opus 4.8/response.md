## Reasoning

Let me work through this DOGE/USDT data carefully.

Current price: 0.12294

Trend structure (4h):

• SMA200 = 0.138548, SMA50 = 0.128746, SMA25 = 0.125865. Price (0.1229) is below all major MAs. This is a clear downtrend on the 4h.

• EMA5 (0.123006) > EMA12 (0.123823)? No: EMA5 0.12301 < EMA12 0.12382 < EMA26 0.12562 < EMA50 0.12767. Full bearish EMA stack. Downtrend confirmed.

• The price has been declining since the 0.13535 swing high on 2025-12-22, dropping to a low of 0.12067 on 2025-12-26 16:00.

Recent price action:

• Low printed 0.12067 (2025-12-26 16:00).

• Since then, price has stabilized/consolidated: 0.12215, 0.12330, 0.12272, 0.12302, 0.12302, 0.12294. This is a tight basing/consolidation just above the 0.1207 low.

• The last several candles are very tight ranges (0.1230-0.1234 highs, 0.1224-0.1226 lows), suggesting selling pressure exhausting near-term.

Momentum:

• MACD is deeply negative (-0.001795) but the histogram is rising: -0.000499 → -0.000387 → -0.000320 → -0.000227 → -0.000142 → -0.000071. Six consecutive bars of improving histogram = bearish momentum decelerating. MACD line is curling up toward signal. This is an early bullish divergence in momentum.

• RSI6 = 37.8, RSI12 = 36.8, RSI24 = 39.7. Not oversold anymore — recovered from the 21-24 oversold readings on 12-26. RSI is basing in the high 30s.

• ATR14 = 0.001866, declining. Volatility contracting — consistent with consolidation before a move.

Key levels:

• Support: 0.12067 (recent swing low), 0.1207-0.1216 zone. Below that ~0.1200 psychological.

• Resistance: 0.1234 (local), then 0.1254 (EMA26), 0.12625 (SMA50), 0.1280-0.1285 prior structure, then SMA25 0.1259.

• The 0.1254-0.1262 cluster (EMA26 + SMA50) is the major overhead resistance and natural mean-reversion target.

Strategy decision:
The overall 4h trend is bearish (price below all MAs, bearish EMA stack, negative MACD). A trend-following short would align with the dominant trend, but price is currently consolidating just above a recent low with momentum decelerating (rising MACD histogram, RSI recovering off oversold). Entering a fresh short at 0.1229 right at the base of a consolidation/above support is poor R:R — high risk of a bounce squeeze toward the EMA26/SMA50.

The cleaner setup is a mean-reversion long: oversold bounce off the 0.1207 low, with MACD histogram converging and RSI lifting, targeting the mean (EMA26 ~0.1254, SMA50 ~0.1262). Volatility contraction supports an imminent expansion, and the base is holding. The stop goes below the 0.12067 swing low (with ATR buffer).

Entry plan: enter near current 0.1229 with a DCA closer to the low ~0.1216 to improve average and capture a deeper retest. SL below 0.1207 swing low minus buffer ~ 0.1198. Targets: 0.1245 (first resistance/quick scalp), 0.1254 (EMA26), 0.1262 (SMA50).

R:R check: Entry ~0.1229, SL 0.1198 = risk 0.0031. TP1 0.1245 = +0.0016 (0.5R), TP2 0.1254 = +0.0025 (0.8R), TP3 0.1262 = +0.0033 (1.06R). With DCA at 0.1216, average ~0.12225, risk to 0.1198 = 0.00245, TP3 reward 0.00395 ≈ 1.6R. Reasonable. This is a counter-trend mean-reversion play though, so conviction is moderate — not high. I'll set conviction ~0.45.

Amount = 3% * 0.45 ≈ 1.35%.

This is a counter-trend bounce trade. It's plausible but not high conviction because the dominant trend is down. I'll proceed with a modest-size mean-reversion long.

## Thought summary

On the 4h DOGE/USDT chart the structure is bearish: price (0.12294) sits below SMA25 (0.1259), SMA50 (0.1287→0.1287) and SMA200 (0.1385), with a full bearish EMA stack (EMA5 0.1230 < EMA12 0.1238 < EMA26 0.1256 < EMA50 0.1277). The leg down from the 0.13535 swing high (Dec-22) bottomed at 0.12067 (Dec-26 16:00).

However, the short-term picture shows a bullish setup for a counter-trend bounce. The MACD histogram has improved for six straight bars (-0.000499 → -0.000071), showing bearish momentum is decelerating and the MACD line is curling toward signal. RSI6/12/24 have recovered off the oversold 21-24 lows up to ~37-40 and are basing. ATR14 is contracting (0.00187), and the last several candles form a tight base just above the 0.1207 low — classic volatility-compression before expansion. Net: bearish higher-timeframe trend, but a bullish near-term mean-reversion signal off support.

I am playing a mean-reversion long off the 0.1207 base, targeting the mean (EMA26 0.1254 / SMA50 0.1262). Because this is counter to the dominant 4h downtrend, conviction is moderate.

Plan: Entry 1 at 0.1229 (current base), DCA at 0.1216 (deeper retest of the low). Targets: 0.1245 (first overhead supply), 0.1254 (EMA26), 0.1262 (SMA50). Stop below the 0.12067 swing low with an ATR buffer at 0.1198. Breakeven activates after TP1. Size scaled to conviction (~1.35%).

## Signal

```
/place MT
Coin: #DOGE/USDT
Leverage: -1
Direction: LONG
Entry: 1) 0.12294 2) 0.1216
Target: 1) 0.1245/40% 2) 0.1254/35% 3) 0.1262/25%
Trigger-BE-Target: 1
Moving-Stop-Loss: 0
SL: 0.1198
Amount: 1.35%
Confirmation: 0
Force Open: 0
Conviction: 0.45
```