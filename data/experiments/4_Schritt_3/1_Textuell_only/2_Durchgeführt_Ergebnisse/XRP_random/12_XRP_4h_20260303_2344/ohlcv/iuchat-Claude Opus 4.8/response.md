## Reasoning

Let me work through the 4h data for XRP/USDT, current price 1.36058.

Recent price action context:

• Late Feb saw a strong rally peaking at 1.4768 (2026-02-25 16:00), then rejection down to 1.41-1.40.

• A sharp flush on 2026-02-28 04:00-08:00 down to 1.27029 (the swing low). Big volume spike (8.76M, 9.12M).

• Strong V-recovery back up to 1.43304 (2026-03-01 00:00).

• Since then, choppy range-bound between ~1.336 and ~1.423.

Let me map the range:

• Recent swing high: 1.42323 (2026-03-02 16:00), prior 1.43304.

• Recent swing lows: 1.33370 (2026-03-02 12:00), 1.33805 (2026-03-02 04:00), 1.33655 (2026-03-03 12:00), 1.34229 (2026-03-03 08:00).

• The 1.336-1.338 zone has been tested multiple times and held — clear support.

• Current price 1.36058 sits mid-range, slightly below the middle.

Recent candles (last several):

• 1772539200 (12:00): 1.35299 → 1.36458, high 1.37062, low 1.33655 (bounced off support strongly, closed green)

• 1772553600 (16:00): 1.36449 → 1.36250, high 1.38686 (rejected at 1.387), low 1.35339

• 1772568000 (20:00): 1.36277 → 1.36058, high 1.36933, low 1.34869

So the most recent action: price probed up to 1.387, got rejected, and is now drifting down to 1.360. The low of last candle 1.34869 is higher than the 1.336 support. We have higher lows forming since the 1.336 base (1.33655 → 1.34869).

Volume: declining on the recent pullback (6.56M vs 9.87M, 9.22M), suggesting selling pressure is fading near support.

Range structure: I see a consolidation between 1.336 support and 1.423 resistance. Mid-range pivot ~1.378. Current price 1.360 is in lower-mid range.

Strategy consideration:

• Mean reversion long from support zone: enter near 1.348-1.336, target mid-range 1.378 and upper range 1.41-1.42. The support is well-defined and has held 4+ times. This gives good R:R with SL below 1.336 (say 1.328 below the swing low cluster).

• Current price 1.360 is a bit above ideal entry. A scaled-in long with first entry near 1.352 (just above support) and DCA at 1.340 makes sense.

Let me define a mean-reversion long:

• Entry 1: 1.3520 (slight pullback)

• Entry 2 (DCA): 1.3400 (near support top)

• This averages closer to support.

• SL: below the 1.33655/1.33370 cluster and the 1.32789 low — set 1.3270.

• Targets: TP1 1.378 (mid pivot/recent supply), TP2 1.398-1.40 (where heavy supply sits), TP3 1.420 (range high).

R:R check with entry avg ~1.346:

• Risk to SL 1.327 = ~0.019

• TP1 1.378 = +0.032 → ~1.7R

• TP2 1.400 = +0.054

• TP3 1.420 = +0.074

This is a favorable range-trade. Support is firm, momentum near support is fading on the sell side, higher lows forming. Bullish bias within range.

Conviction: moderate. The range is choppy and the macro flush to 1.27 shows downside risk exists, but support 1.336 is solid with multiple holds. I'll set conviction ~0.6. Amount = 3% * 0.6 = 1.8%.

Trigger-BE-Target: 2 (activate breakeven after TP2 since first entry may not fill and we want room). Actually since we have DCA, set BE after target 1 is conservative; but to give the trade room with DCA I'll set BE-Target 1 once TP1 hit. I'll use 1.

Direction: LONG.

## Thought summary

On the 4h XRP/USDT chart, price is consolidating in a well-defined range between strong support at 1.336–1.338 (tested and held 4+ times: 1.33805, 1.33370, 1.33655) and resistance at 1.420–1.423 (recent swing highs 1.43304 / 1.42323). The mid-range pivot sits around 1.378.

Bullish observations: After the capitulation flush to 1.27029 on Feb 28 (peak volume), price V-recovered sharply and has been building higher lows off the 1.336 base (1.33655 → 1.34869 on the latest candle). Selling volume on the current pullback is declining (6.56M vs prior 9.2–9.9M), signaling fading downside pressure near support. The latest candle bounced off 1.34869 and the 1.336 floor remains intact.

Bearish/cautionary observations: The range is choppy, upside attempts to 1.387 and 1.423 keep getting rejected, and the macro flush shows real downside tail risk. Price is mid-range (1.360), not at an extreme.

Strategy: Mean-reversion long from the lower portion of the range. I scale in with a first entry on a small pullback to 1.352 and a DCA near the top of support at 1.340, averaging close to the demand zone. Stop loss goes to 1.3270, just below the 1.33370/1.32789 swing low cluster, invalidating the range-support thesis if breached. Targets are staged at the mid pivot 1.378, the heavy supply at 1.400, and the range high 1.420. This yields roughly 1.7R to TP1 and more on the extended targets — a favorable Winrate × R setup given the firm support.

Conviction moderate at 0.6 due to choppy range conditions; amount sized to 1.8% (3% × 0.6).

## Signal

```
/place MT
Coin: #XRP/USDT
Leverage: -1
Direction: LONG
Entry: 1) 1.352 2) 1.340
Target: 1) 1.378/40% 2) 1.400/35% 3) 1.420/25%
Trigger-BE-Target: 1
Moving-Stop-Loss: 0
SL: 1.327
Amount: 1.8%
Confirmation: 0
Force Open: 0
Conviction: 0.6
```