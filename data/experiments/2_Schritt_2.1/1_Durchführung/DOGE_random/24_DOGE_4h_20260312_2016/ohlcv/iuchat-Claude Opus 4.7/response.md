## Reasoning

Wait — the user says current market price is 0.09472, but the last 4h candles show prices around 0.0947. Let me re-read. Last close is 0.094720 at 2026-03-12 20:00. Current price 0.09472 matches.

Let me analyze the structure:

• Strong drop from 0.10428 (Mar 4) down to a low of 0.08668 on Mar 8/9 (capitulation wick)

• Recovery rally: from 0.08668 to 0.10041 on Mar 10 (failed breakout/spike, rejected)

• Pullback from 0.10041 to ~0.09124 on Mar 11

• Now consolidating in range 0.0918-0.0958, currently 0.09472

Key levels:

• Resistance: 0.0958 (recent swing high Mar 12), 0.0970 (intraday top Mar 12), 0.10041 (failed breakout), 0.10428 (prior high)

• Support: 0.0918-0.0922 (recent swing low Mar 11), 0.0900 (psychological + previous lows Mar 6/7), 0.08668 (capitulation low)

Recent price action: After the rejected spike to 0.10041, price found support at 0.0918, then started making higher lows. Mar 12 shows 4 green candles in a row from 0.0921 → 0.0947, suggesting accumulation. Volume is moderate.

The structure looks like a potential higher-low formation after sweep of lows. Bullish bias short-term but stuck below 0.0958 resistance and the heavier 0.0970-0.10041 supply zone.

Strategy considerations:

• Long bias on dip toward 0.0935-0.0925 (HL area), targeting 0.0958 / 0.0970 / 0.10041

• Risk: SL below 0.0918 swing low, say 0.0908

• Current price 0.09472 is mid-range, not a great entry

Risk/reward calc for long entry at 0.0940 DCA 0.0925, SL 0.0908, TP1 0.0958, TP2 0.0985, TP3 0.0998:

• Entry 1 risk: 0.0940-0.0908 = 0.0032; reward to 0.0958 = 0.0018 (poor R)

• Need TPs further out

Alternative: enter on breakout above 0.0958 long. But that's chasing.

Actually, the price action looks like a bullish reversal after the capitulation wick at 0.08668. The Mar 12 sequence is consistently higher closes. Momentum is up. A simple trend-following long with limit entries on a pullback makes sense.

Entry 1: 0.0942 (just below current, expect minor dip)
Entry 2: 0.0928 (HL retest)
SL: 0.0905 (below 0.0918 swing low with buffer)
TP1: 0.0958 (recent resistance)
TP2: 0.0985 (mid of supply zone)
TP3: 0.1000 (psychological + supply zone top)

R calculation with avg entry ~0.0935: risk = 0.0030, reward to TP1 = 0.0023, TP2 = 0.0050, TP3 = 0.0065. Mixed but reasonable with weighted TPs.

Conviction: moderate. The setup has confluence (HL structure, capitulation low swept, multiple green candles), but resistance overhead is heavy. ~0.5 conviction. Amount = 3% * 0.5 = 1.5%.

## Thought summary

DOGE/USDT 4h analysis: After a sharp decline from 0.10428 to a capitulation wick low at 0.08668 on Mar 9, price staged a strong recovery to 0.10041 on Mar 10 which was sharply rejected (long upper wick on high volume — classic failed breakout / liquidity grab). Price then pulled back to a higher low at 0.0918 on Mar 11 and has been building a bullish sequence on Mar 12 (four consecutive higher closes from 0.0921 to 0.0947), suggesting accumulation above the prior swing low. Structure is now: HL at 0.0918 vs prior low 0.08668 — short-term bullish. Immediate resistance sits at 0.0958 (Mar 12 high), then a heavy supply zone 0.0970–0.1004 where the failed breakout occurred. Volume has cooled to below SMA(20), consistent with a constructive pullback rather than active distribution.

Plan: trend-following long via limit entries on a shallow pullback into the 0.0942 area and a deeper DCA at 0.0928 (the HL retest zone). Stop below the 0.0918 swing low at 0.0905 to invalidate the higher-low structure. Targets stacked into resistance: TP1 0.0958 (range high, take majority off here), TP2 0.0985 (inside supply zone), TP3 0.0999 (just below 0.10041 failed-breakout wick to front-run sellers). Conviction moderate (0.5) given overhead supply is heavy and price is mid-range rather than at clean support — sizing therefore reduced to 1.5%.

## Signal

```
/place MT
Coin: #DOGE/USDT
Leverage: -1
Direction: LONG
Entry: 1) 0.0942 2) 0.0928
Target: 1) 0.0958/55% 2) 0.0985/30% 3) 0.0999/15%
Trigger-BE-Target: 1
Moving-Stop-Loss: 0
SL: 0.0905
Amount: 1.5%
Confirmation: 0
Force Open: 0
Conviction: 0.5
```