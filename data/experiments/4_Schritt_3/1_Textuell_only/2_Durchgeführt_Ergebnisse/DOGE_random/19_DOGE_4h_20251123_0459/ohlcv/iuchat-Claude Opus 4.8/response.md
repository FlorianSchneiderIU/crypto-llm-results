## Reasoning

Let me work through the DOGE/USDT 4h data.

Current price: 0.14291

Trend context: Strong downtrend over the dataset. Started ~0.1629 on Nov 15, dropped to a low of 0.13328 on Nov 21 12:00, with a capitulation candle on Nov 21 04:00 (open 0.14694 → low 0.13438, huge volume 49.8M). That looks like a flush/capitulation.

After the low (0.13328 on Nov 21 12:00), price has been basing and slowly recovering:

• Nov 21 12:00 low 0.13328

• Nov 22 lows around 0.1355-0.1356 (higher lows)

• Nov 23 00:00 high 0.14337, then 04:00 high 0.14470, close 0.14291

So we have a sequence of higher lows: 0.13328 → 0.13551 → 0.13564 → 0.13811 → 0.13869 → 0.13969. This is a clear short-term basing/recovery with higher lows. Price is now pushing through 0.143-0.144.

Volume analysis: The capitulation candle had peak volume (~50M and 59M on the dump candles). The recovery is on declining volume, which is typical of a relief bounce. Volume on the up moves is moderate (10-12M), not explosive. So conviction for a sustained reversal is limited, but the short-term structure is bullish.

Resistance levels overhead:

• 0.1447 (recent high Nov 23 04:00)

• 0.1496-0.1502 (Nov 20 area, prior support turned resistance)

• 0.1539-0.1554 (Nov 19-20 consolidation)

• 0.158 area (Nov 20 highs)

Support levels:

• 0.1386-0.1396 (recent consolidation lows)

• 0.1355-0.1356 (Nov 22 lows)

• 0.13328 (swing low / capitulation low)

• 0.13438 (capitulation candle low)

Setup decision: Current price 0.14291 is right at short-term resistance (just below 0.1447). The structure is higher lows = bullish short term. A trend-following long on the bounce makes sense, but I'd prefer entries on a slight pullback rather than chasing right at resistance.

Plan: LONG with first entry slightly below current (a small pullback into 0.1415) and a DCA lower near the 0.1386 support shelf, and a deeper DCA near 0.1356. This gives a good average and uses the higher-low structure as the basis. SL below the swing low 0.13328 → place at 0.1322.

Actually, let me reconsider entries. Current 0.14291. A pullback entry at 0.1418 (the breakout retest zone) is reasonable. DCA1 at 0.1388 (top of consolidation support), DCA2 at 0.1357 (Nov 22 low).

Targets:

• TP1: 0.1465 (just below 0.1447 resistance break → actually target the resistance retake; set 0.1462)

• TP2: 0.1500 (psychological + Nov 20 support-turned-resistance)

• TP3: 0.1540 (Nov 19-20 consolidation)

Let me check R:R. Average entry if all fill: (0.1418+0.1388+0.1357)/3 = 0.13877. SL 0.1322. Risk = 0.00657. TP1 0.1462 → reward 0.00743 from avg. That's roughly 1.1R to TP1. To TP2 0.1500 → 0.01123 ≈ 1.7R. To TP3 0.1540 → 0.01523 ≈ 2.3R. Decent.

If only first entry fills at 0.1418: risk to 0.1322 = 0.0096. TP1 0.1462 = 0.0044 = 0.46R. That's weak for TP1. So I should weight targets so that the structure works even on partial fill. The deeper DCA improves average meaningfully.

Conviction: This is a counter-trend bounce within a larger downtrend, but short-term structure (higher lows + capitulation flush) supports a long. Volume on the bounce is weak though. I'll rate conviction moderate, ~0.5. Amount = 3% * 0.5 = 1.5%.

Trigger-BE-Target: 2 (after TP1 hit when DCAs may be filled, but given partial fill risk, set BE after target 1 to protect — actually set 1 to be safe since it's a counter-trend trade). I'll use Trigger-BE-Target: 1 to de-risk quickly given the dominant downtrend.

Let me finalize targets percentages: TP1 40%, TP2 35%, TP3 25%.

SL: 0.1322 (below swing low 0.13328).

## Thought summary

DOGE/USDT on the 4h has been in a clear downtrend from ~0.163 (Nov 15) into a capitulation low of 0.13328 on Nov 21, marked by the high-volume flush candles (49.8M and 59.2M) — classic seller exhaustion. Since that low, price has carved a sequence of higher lows (0.13328 → 0.13551 → 0.13811 → 0.13969) and is now pressing into short-term resistance at 0.1447, currently trading 0.14291. This is bullish for the lower timeframe, but the recovery is on declining/moderate volume inside a larger bearish structure, so I treat this as a relief-bounce / counter-trend long rather than a confirmed reversal — hence moderate conviction.

Strategy: trend-following the short-term higher-low structure with scaled entries to get a favorable average instead of chasing at resistance. First entry on a shallow pullback into the breakout-retest zone (0.1418), a DCA at the consolidation support shelf (0.1388), and a deeper DCA at the Nov 22 swing low area (0.1357).

Targets are the overhead supply zones: TP1 0.1462 (reclaim above 0.1447 resistance), TP2 0.1500 (psychological + Nov 20 support-turned-resistance), TP3 0.1540 (Nov 19-20 consolidation).

Stop loss at 0.1322, placed below the 0.13328 capitulation swing low — a break there invalidates the higher-low structure and signals trend continuation.

Risk management: With all entries filled the average is ~0.1388, giving ~1.1R to TP1, ~1.7R to TP2 and ~2.3R to TP3. Breakeven activated after TP1 to de-risk quickly given the dominant downtrend. Amount sized at 1.5% (3% × 0.5 conviction).

## Signal

```
/place MT
Coin: #DOGE/USDT
Leverage: -1
Direction: LONG
Entry: 1) 0.1418 2) 0.1388 3) 0.1357
Target: 1) 0.1462/40% 2) 0.1500/35% 3) 0.1540/25%
Trigger-BE-Target: 1
Moving-Stop-Loss: 0
SL: 0.1322
Amount: 1.5%
Confirmation: 0
Force Open: 0
Conviction: 0.5
```