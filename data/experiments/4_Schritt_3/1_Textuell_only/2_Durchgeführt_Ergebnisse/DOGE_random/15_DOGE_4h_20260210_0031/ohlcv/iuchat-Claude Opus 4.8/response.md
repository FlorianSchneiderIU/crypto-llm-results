## Reasoning

Let me work through the DOGE/USDT data.

Current price: 0.09487

Recent price action context:

• Early Feb the coin was trading around 0.104–0.110 (a higher range).

• A sharp selloff happened on Feb 5–6: price collapsed from ~0.103 down to a low of 0.0799 on the 2026-02-06 00:00 candle (huge volume 92.7M — capitulation/flush low).

• After that flush low at 0.0799, strong reversal: price rallied back to 0.102 high on Feb 6 16:00, then settled.

• Since Feb 7, price has been chopping in a range roughly 0.0948–0.0992, with a slight downward drift over the last ~24h.

Key levels:

• Major support / capitulation low: 0.0799 (the 92M volume flush). This is the swing low.

• Intermediate support: ~0.0924–0.0948 (recent consolidation lows on Feb 9–10).

• Resistance: ~0.099–0.102 (multiple rejections at 0.099, and the 0.102 swing high from Feb 6 rebound).

• Above that 0.110 is the prior range high.

Current structure: After the capitulation low at 0.0799 and rebound to 0.102, the price has been consolidating/digesting between ~0.094 and 0.099. The last few candles show a slow grind down toward the lower end of the consolidation (0.09487 current, after touching 0.09423 low). This is a higher low compared to 0.0799, so the bigger picture since the flush is constructive (higher low forming).

Let me think about momentum. The last 24h:

• 0.09729, 0.09772, 0.09662, 0.09713, 0.09531, 0.09318, 0.09517, 0.09629, 0.09601, 0.09487.
There was a dip to 0.0924 (Feb 9 08:00) which was bought back up to 0.0967, but now drifting back down again to 0.0948. So we're testing the lower support zone 0.0924–0.0948 again.

Trade idea: This is a consolidation after a capitulation flush. The 0.0924–0.0948 zone is being tested as support. A mean-reversion long from this support zone targeting the top of the range (0.099–0.102) makes sense, with a stop below the consolidation lows. The risk is a breakdown back toward 0.0799.

The bigger risk: overall trend from early Feb is down (price fell from 0.110 to 0.080). The rebound is corrective. But since the flush low at 0.0799, structure shows a higher low base building. A bounce play within the range is reasonable.

Entry plan (LONG mean reversion at support):

• Entry 1: 0.0950 (near current price 0.09487, at support)

• DCA Entry 2: 0.0928 (at the consolidation low / Feb 9 dip area)

• Optional DCA Entry 3: 0.0905 (deeper, between consolidation low and flush rebound)

Targets:

• T1: 0.0975 (mid-range, prior chop highs)

• T2: 0.0990 (range resistance, repeated rejection zone)

• T3: 0.1010 (top of post-flush rebound)

Stop loss: Below the structure. The consolidation low is ~0.0924. The flush rebound base. If I have DCA at 0.0928 and 0.0905, I need SL clearly below. Place SL at 0.0875 — below the deeper DCA and giving room above the 0.0799 capitulation low. Actually 0.0875 is between current consolidation and the flush low. A break below 0.090 would suggest the higher-low base is failing. SL at 0.0879 gives breathing room.

Let me reconsider SL. Entry 0.0950, DCA 0.0928, 0.0905. Average if all fill ~0.0928. SL at 0.0875. Risk from avg ~0.0928 to 0.0875 = ~5.7%. Reward to T1 0.0975 from avg = ~5%, to T2 0.099 = ~6.7%, to T3 0.101 = ~8.8%. Decent R given partial targets.

Conviction: This is a counter-trend / range bounce. The broader move was bearish but a higher-low base has formed since the capitulation. Medium conviction. I'll set conviction 0.5. Amount = 3% * 0.5 = 1.5%.

Let me set Trigger-BE-Target at 1 (after T1, move to breakeven to protect, since it's counter-trend).

Targets percentages: T1 40%, T2 35%, T3 25%.

This is a favorable setup: support test after capitulation, defined risk, room to range high. R is favorable with scaled entries.

## Thought summary

DOGE/USDT on the 4h printed a capitulation flush on Feb 6 down to 0.0799 on massive volume (~93M), which marked a clean swing low. Price sharply rebounded to 0.102 and has since been consolidating in a 0.0924–0.0992 range, building a higher low above the flush low — constructive base structure. Currently price (0.09487) is drifting back into the lower part of that range, retesting the 0.0924–0.0950 support zone that was bought up twice (Feb 9 dip to 0.0924 reclaimed).

Bias: The macro move from early Feb (0.110 → 0.080) is bearish/corrective, but since the capitulation low the higher-low base supports a range mean-reversion long off support. The repeated 0.099 rejection is the key resistance overhead, with 0.102 as the post-flush rebound ceiling.

Plan: Mean-reversion long scaling into the 0.0950 / 0.0928 / 0.0905 support zone. Targets at the mid-range (0.0975), the range resistance (0.0990), and the rebound top (0.1010). Stop below 0.0875 — beneath the deeper DCA and the higher-low base; a break there invalidates the base and opens a retest of 0.0799. Counter-trend nature keeps conviction moderate (0.5), so size is reduced and BE is activated after T1.

Entries: 0.0950, 0.0928, 0.0905
Targets: 0.0975 (40%), 0.0990 (35%), 0.1010 (25%)
Stop: 0.0875

## Signal

```
/place MT
Coin: #DOGE/USDT
Leverage: -1
Direction: LONG
Entry: 1) 0.0950 2) 0.0928 3) 0.0905
Target: 1) 0.0975/40% 2) 0.0990/35% 3) 0.1010/25%
Trigger-BE-Target: 1
Moving-Stop-Loss: 0
SL: 0.0875
Amount: 1.5%
Confirmation: 0
Force Open: 0
Conviction: 0.5
```