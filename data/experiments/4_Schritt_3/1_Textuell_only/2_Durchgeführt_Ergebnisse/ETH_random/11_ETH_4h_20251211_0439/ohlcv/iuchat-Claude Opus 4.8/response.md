## Reasoning

Let me work through the ETH/USDT 4h data to understand the current structure.

Recent price action / structure:

• Early December: ETH was rangebound ~3000-3210, with a notable dip to 2983 (Dec 5 16:00) and even a wick to 2910 (Dec 7 12:00). These are the swing lows.

• From Dec 7 onwards, base building around 3030-3140.

• Dec 9 12:00: massive bullish breakout candle (3118 → 3245, high 3256) on rising volume (14162).

• Dec 9 16:00: continuation candle 3245 → 3357, high 3397, volume 18912. Strong impulse.

• Dec 10 16:00: another push, high 3436, close 3389.

• Dec 10 20:00: high 3447 (local top), but closed weak at 3324 — that's a big upper wick / rejection.

• Dec 11 00:00: strong bearish candle 3324 → 3191, low 3167, volume 14566. Sharp pullback.

• Dec 11 04:00 (latest): 3191 → 3201, low 3180. Small recovery candle.

Current price: 3201.51

So we had a strong impulsive rally from ~3100 to 3447 (about +11%), then a sharp rejection from 3447 down to 3167, now bouncing slightly to ~3201.

Key levels:

• Resistance: 3447 (local high), 3397/3436 cluster.

• Support: 3167 (recent swing low Dec 11), then the breakout zone ~3120-3140, then 3100.

• The breakout candle origin was around 3118-3245. A retest of the breakout zone (~3140-3190) would be a natural support.

Fib retracement of the impulse (3100 low to 3447 high):

• Range = 347.

• 38.2% retrace = 3447 - 132.5 = 3314.

• 50% = 3447 - 173.5 = 3273.

• 61.8% = 3447 - 214.5 = 3232.

• 78.6% = 3447 - 272.7 = 3174.

Current price 3201 has retraced roughly 70% of the impulse — fairly deep. It's near the 78.6% area (3174) and just below 61.8% (3232). The 3167-3180 zone aligns with both the swing low and the 78.6% fib, making it a strong support confluence.

Interpretation:
The bigger picture is bullish — strong impulsive breakout from a multi-day base, higher highs, higher lows on the macro view. The recent pullback is sharp but is testing a confluence support zone (3167-3180, breakout retest + 78.6% fib). The last candle shows a small recovery from the lows.

Two ways to play:

• Mean reversion long at the support confluence (~3180-3200), targeting a bounce back toward 3280-3360, with SL below 3160.

• Wait for a deeper flush.

Given strong prior impulse and we're sitting right at confluence support after a sharp drop, I favor a long. The current price 3201 is right at the zone. I can set a primary entry near current price and a DCA lower at the 3167 swing low retest / slightly below to catch a deeper wick.

Let me be careful about the SL. The swing low is 3167, deeper wick risk. If I want the trade to survive a wick to 3167, SL should be below it. The Dec 7 base around 3120-3140 is the next support. I'd put SL at ~3148 (below 3167 swing low and the round 3150). Actually a wick to 3167 already happened; a clean break below 3160 invalidates the bounce thesis. Let me set SL at 3147.

Entries:

• Entry 1: 3201 (current, at confluence)

• Entry 2 (DCA): 3172 (retest of swing low 3167 + 78.6% fib)

Average around 3186.5.

Targets: Bounce targets back into the impulse.

• TP1: 3262 (50%/61.8% fib region, prior consolidation) — take majority here given mean reversion.

• TP2: 3320 (38.2% fib + Dec 10 close area)

• TP3: 3390 (Dec 10 high area)

Risk/reward check:
Avg entry ~3186.5, SL 3147 → risk ~39.5 points.
TP1 3262 → reward ~75.5 → ~1.9R. Good.
TP2 3320 → ~3.4R.
TP3 3390 → ~5.1R.

This is a favorable mean-reversion/dip-buy setup at confluence support within a bullish structure. Winrate decent because deep retrace into strong support after impulse, R is good. Conviction moderate — the drop was sharp and could continue, but support confluence is solid. Conviction ~0.6.

Amount = 3% * 0.6 = 1.8%.

Weighting targets: front-load TP1 since mean reversion. 50% at TP1, 30% at TP2, 20% at TP3.

Trigger-BE-Target: 1 (move to BE after TP1).

## Thought summary

ETH printed a strong impulsive breakout on the 4h from a multi-day base, ripping from ~3100 to a local high of 3447 (Dec 10 20:00) on expanding volume — clearly bullish on the higher timeframe structure (higher highs/higher lows). That candle, however, closed deep off its high (3447 → 3324) signaling exhaustion, followed by a sharp bearish candle (3324 → 3167) that flushed price down to 3167. The latest 4h candle (close 3201, low 3180) shows a small recovery attempt.

Price is now sitting on a strong confluence support zone: the 3167-3180 swing low coincides with the ~78.6% retracement of the 3100→3447 impulse and the breakout-retest area. With the macro structure still bullish and price testing this confluence after a deep but controlled pullback, I favor a dip-buy / mean-reversion long.

Plan: primary long near current price (3201) at the confluence, with a DCA at 3172 to capture a deeper retest of the 3167 swing low. Stop below the swing low and the round 3150 at 3147 (a clean break there invalidates the bounce thesis). Targets are staggered back into the prior impulse: 3262 (50/61.8% fib + prior consolidation, main TP), 3320 (38.2% fib + Dec 10 close cluster), and 3390 (Dec 10 high). Average entry ~3186, risk ~40 pts, giving ~1.9R at TP1 and up to ~5R at TP3.

Conviction is moderate (0.6) — the drop was sharp and momentum could extend lower, but the support confluence within a bullish structure justifies the long. Amount = 3% × 0.6 ≈ 1.8%. Breakeven activated after TP1.

## Signal

```
/place MT
Coin: #ETH/USDT
Leverage: -1
Direction: LONG
Entry: 1) 3201 2) 3172
Target: 1) 3262/50% 2) 3320/30% 3) 3390/20%
Trigger-BE-Target: 1
Moving-Stop-Loss: 0
SL: 3147
Amount: 1.8%
Confirmation: 0
Force Open: 0
Conviction: 0.6
```