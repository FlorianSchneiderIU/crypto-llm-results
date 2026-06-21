## Reasoning

Let me analyze the 4h data for BTC/USDT. Current price is 73548.5, which is at the most recent close.

Trend structure:
The market bottomed around 65625 (2026-03-08 20:00) and has been in a strong, persistent uptrend since then. From ~66000 to 73548 is roughly +11.5% over about 8 days. This is a clean trend-following environment.

Moving averages:

• sma25 = 71475, sma50 = 70231, sma200 = 68345

• Price (73548) > ema5 (73048) > ema12 (72296) > ema26 (71515) > ema50 (70703) > sma200 (68345)

• Perfect bullish MA stack. All EMAs aligned and fanning out upward. This is textbook strong uptrend.

MACD:

• macd = 780.4, signal = 574.5, histogram = +205.9 and rising again. The histogram had pulled back to slightly negative around 03-14 (consolidation) then turned positive and is now expanding strongly. This indicates renewed bullish momentum after a consolidation.

RSI:

• rsi6 = 82.1, rsi12 = 72.8, rsi24 = 64.1

• RSI6 is overbought (>80), RSI12 also overbought (>70). This signals strong momentum but also that price is extended in the very short term. A pullback or pause is plausible before continuation.

ATR:

• atr14 = 987. Volatility has picked up with the recent breakout (from ~850 to ~987). Typical 4h candle range ~1000.

Recent price action:

• Big breakout candles: 03-15 20:00 closed 72815 (range to 73194 high), 03-16 00:00 made high 74300, closed 73573, then 03-16 04:00 high 74446 (new local high), closed 73453, current candle 03-16 08:00 high 73846 close 73548.

• So we have a recent swing high at 74446. Price is now slightly off the highs (73548), consolidating just below resistance.

Key levels:

• Resistance: 74300-74446 (recent highs). A break above 74446 opens further upside.

• Support: ema12 ~72296, ema26 ~71515, prior breakout zone 72815, round 72000, and the consolidation region 70500-71200.

• The breakout level was ~71800-72000 (top of the prior multi-day range). This is now support.

Strategy decision:
Strong uptrend with bullish MA stack, MACD expanding. The risk is that RSI6/RSI12 are overbought and price is right at resistance. Rather than chase at 73548 right at the highs, a trend-following pullback-entry strategy is better. I want to buy dips into the breakout/EMA zone.

Entry plan:

• Entry 1: slight pullback near current price / minor dip ~72900 (near recent breakout candle close 72815 and ema between). Actually current price is 73548. A first entry slightly below current, around 72900, lets the overbought short-term cool off.

• DCA 2: deeper at ema26 / breakout retest ~71800 (which is also near sma25 area 71475 and prior range top ~71800).

• DCA 3: optional deeper at ~70900 (ema50 ~70703 / consolidation support).

Let me use 3 entries to give a good average and resilience.

Stop loss: Below the ema50 / consolidation structure. The consolidation low region was ~70318 (03-14 low). A stop below that structure, say ~70100, would invalidate the trend continuation thesis. ATR is ~987, so placing SL ~3300 below entry-3 gives room. Let me put SL at 70050, below the 70318 swing low and ema50.

Targets:

• TP1: retest of recent highs ~74300 (just under 74446 resistance).

• TP2: breakout extension ~75200.

• TP3: measured move ~76500.

• TP4: extended ~78000.

Let me check R/R. Average entry weighted: if fills mostly at 72900-71800. Say avg ~72500. SL 70050 → risk ~2450. TP1 74300 → reward 1800 (below 1R but high probability). TP2 75200 → 2700 (~1.1R). TP3 76500 → 4000 (~1.6R). With scaling out, this works. But TP1 being below 1R is fine for a high-probability first target with trailing.

Actually let me reconsider entries to keep them realistic relative to current price 73548. First entry at 72900 is ~0.9% below current — reasonable shallow pullback. That's fine.

Conviction: Trend is very strong and clean (bullish), MA stack perfect, MACD expanding. Counter: short-term overbought and at resistance. Overall conviction ~0.7. Amount = 3% * 0.7 = 2.1%.

Trigger-BE-Target: after TP1 (or 2). I'll use 1 to lock breakeven once first target hits, given overbought conditions warrant protecting the trade. Actually with multiple DCA entries, BE after target 1 might trigger early before all fills. I'll set it to 1 to be safe given overbought risk.

Direction: LONG.

## Thought summary

BTC/USDT on the 4h is in a clean, strong uptrend. Since the 65,625 swing low (Mar 8) price has rallied ~11.5% into the current 73,548. The MA structure is textbook bullish: price > EMA5 (73,048) > EMA12 (72,296) > EMA26 (71,515) > EMA50 (70,703) > SMA200 (68,345), all fanning upward. MACD has reset from its mid-March consolidation (histogram dipped slightly negative around Mar 14) and is now expanding strongly again (MACD 780 vs signal 574, histogram +206 and rising) — a bullish momentum re-acceleration.

The caution flag: RSI6 at 82 and RSI12 at 73 are overbought, and price is sitting just under fresh resistance at the 74,300–74,446 recent highs (Mar 16 highs). Chasing right at the highs into overbought RSI is poor R. So I favor a trend-following dip-buy rather than a breakout chase.

Plan: stagger limit longs into the breakout/EMA support zone. Entry 1 on a shallow pullback (~72,900, near the Mar 15 breakout close 72,815), DCA 2 at the EMA26 / range-top retest (~71,800, also near SMA25 71,475), DCA 3 at the EMA50 / consolidation support (~70,900). Stop below the Mar 14 swing low (70,318) and EMA50, at 70,050 — a break there invalidates the continuation thesis. Targets ladder from the recent highs (74,300) through breakout extensions (75,200 / 76,500) to a stretch target (78,000), scaling out along the way. Breakeven activates after TP1 to protect against the overbought-at-resistance risk.

Conviction 0.7 (strong clean trend, bullish stack and MACD; tempered by short-term overbought and proximity to resistance). Amount = 3% × 0.7 ≈ 2.1%.

## Signal

```
/place MT
Coin: #BTC/USDT
Leverage: -1
Direction: LONG
Entry: 1) 72900 2) 71800 3) 70900
Target: 1) 74300/30% 2) 75200/30% 3) 76500/25% 4) 78000/15%
Trigger-BE-Target: 1
Moving-Stop-Loss: 0
SL: 70050
Amount: 2.1%
Confirmation: 0
Force Open: 0
Conviction: 0.7
```