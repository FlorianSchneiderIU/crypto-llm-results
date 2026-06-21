## Reasoning

Let me work through the 4h data.

Recent price action:

• Strong rally from ~111k (Oct 26) up to a high of 116,395 on Oct 27 04:00. That was the local top.

• Then a steady decline: 115.5k → 114k → 112k → and a sharp dump on Oct 30. The Oct 30 12:00–16:00 candles broke down hard: 109,720 → 107,333 low, then 106,314 low on the 16:00 candle. So we had a flush to ~106,314 (the swing low).

• Strong reversal/recovery from 106,314: bounced back to 110,027 (Oct 31 00:00), then 110,524, then 111,159 high (Oct 31 12:00).

• Since then, consolidation between ~109,300 and ~111,159. Last several candles are tight: 109,599–110,315 range. Current price 110,096.9.

Key levels:

• Swing low: 106,314 (Oct 30). Below that 107,333.

• Recent support zone: 109,300–109,700 (multiple lows around 109,213, 109,307, 109,386, 109,705). This is being held repeatedly = clear support.

• Resistance: 111,159 (Oct 31 high), then 111,613 (Oct 30 04:00), then the bigger 113k area.

• Current consolidation: 109,300–111,159.

Volume: The dump had huge volume (1141, 965). The recovery had decent volume (707). Recent consolidation candles have low volume (125–210), suggesting indecision/coiling after the flush.

Market structure interpretation:

• Macro: We had a sharp distribution from 116k down to 106k → bearish swing.

• But the bounce off 106,314 was strong and we are now consolidating in the upper half of that range, above the 109,300 support repeatedly. This looks like a base-building / accumulation after a capitulation flush.

• Price is sitting mid-range at 110,096, between support 109,300 and resistance 111,159.

Strategy choice:
Given the strong V-recovery off 106,314 and repeated defense of 109,300–109,700, a mean-reversion/range long looks favorable. I want to enter on dips toward the lower part of the range (support), targeting the upper range and breakout.

Plan: LONG with entries near current price and a DCA lower into the support zone.

• Entry 1: 109,900 (slightly below current, near mid-range)

• Entry 2 (DCA): 109,400 (into support zone)

• Entry 3 (DCA): 108,600 (deeper, near the Oct 31 16:00 low of 108,631)

Stop loss: Below the structural support but above the swing low capitulation candle would be too tight given volatility. Place SL below 108,200 — actually the recovery low cluster. The swing low is 106,314. I'll put SL at 107,800 — below the 108,200 area but giving room, while still well above the 106,314 capitulation. Actually if 108,631 low breaks decisively, structure weakens. Let me set SL at 107,500 — below the 107,889 wick low (Oct 30 04:00) but above 107,333/106,314. This gives a reasonable invalidation: if we lose 107.5k, the range-long thesis is broken.

Targets:

• TP1: 111,000 (just under resistance 111,159) — high probability given range

• TP2: 111,600 (resistance cluster)

• TP3: 113,200 (next supply zone, gap fill toward prior structure)

Risk/reward: Avg entry roughly weighted ~109,500. SL 107,500 = ~2,000 risk. TP1 111,000 = 1,500 reward (0.75R), TP2 111,600 = 2,100 (1.05R), TP3 113,200 = 3,700 (1.85R). Weighting more to TP1 for high winrate range trade.

Conviction: Moderate. It's a range/mean-reversion trade with clear support defense, but macro structure is bearish after the dump and BTC could break down. I'll set conviction ~0.5. Amount = 3% * 0.5 = 1.5%.

This is a reasonable winrate*R setup: high probability of tagging the upper range with first TP.

## Thought summary

On the 4h chart BTC topped at 116,395 (Oct 27) and sold off sharply into a capitulation flush to 106,314 on Oct 30, accompanied by the highest volume in the dataset (1141/965) — clearly bearish for the swing. However, the reaction off 106,314 was a strong V-recovery back above 110k, and price has since carved out a tight low-volume consolidation between ~109,300 support (defended repeatedly: lows at 109,213/109,307/109,386) and ~111,159 resistance (Oct 31 high). Current price 110,096 sits mid-range.

This is a base-building/accumulation setup after capitulation — favorable for a mean-reversion range long. I want to buy dips into the lower half of the range with DCA into the 109,400 and 108,600 support, targeting the top of the range and a push toward the 113k supply.

Bias: short-term bullish (range support holding) within a bearish macro swing — hence moderate conviction.

Entries: 109,900 (mid-range), DCA 109,400 (support), DCA 108,600 (deep support near 108,631 low).
Targets: 111,000 (under resistance, main TP), 111,600 (resistance cluster), 113,200 (supply zone).
Stop loss: 107,500 — below the 107,889 wick and the recovery-low cluster, invalidating the range-long thesis if lost, while staying above the 106,314 capitulation low.
Amount: 3% * 0.5 conviction = 1.5%.

## Signal

```
/place MT
Coin: #BTC/USDT
Leverage: -1
Direction: LONG
Entry: 1) 109900 2) 109400 3) 108600
Target: 1) 111000/50% 2) 111600/25% 3) 113200/25%
Trigger-BE-Target: 1
Moving-Stop-Loss: 0
SL: 107500
Amount: 1.5%
Confirmation: 0
Force Open: 0
Conviction: 0.5
```