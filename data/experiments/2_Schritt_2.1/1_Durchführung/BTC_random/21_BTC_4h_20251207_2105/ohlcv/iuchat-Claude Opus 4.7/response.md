## Reasoning

Let me analyze the BTC/USDT 4h chart data:

Price action overview:

• Started Nov 29 around 91,000

• Massive crash on Dec 1: dropped from ~90,400 to 83,827 (low) — capitulation wick

• Strong recovery from Dec 2-3: rallied back to 94,152 high on Dec 4

• Rejection and downtrend: From 94,152 high, sold off to 88,088 low on Dec 5

• Consolidation Dec 6-7 around 89,000-89,700

• Recent action: Dec 7 16:00 candle showed strong bullish reversal — went from 89,548 to high of 91,753, closing at 91,414 (large green candle on high volume 1,396)

• Last candle (Dec 7 20:00): Opened 91,415, high 91,509, low 88,973, closed 90,395 — bearish rejection from 91,500 area with long upper wick, current price 90,395

Key levels:

• Resistance: 91,500-91,750 (recent rejection), 92,200-92,300, 93,500-94,150 (major)

• Support: 89,000-89,200 (recent consolidation lows), 88,088 (Dec 5 low), 87,719 (Dec 7 low), 83,827 (Dec 1 capitulation low)

• Current price: 90,395 in middle of range

Volume analysis:

• Dec 1 dump had massive volume (2755, 2552) — capitulation

• Dec 2-3 recovery on decent volume

• Recent Dec 7 bounce on 1,396 volume then rejection on 1,606 — sellers stepped in at 91,500

Pattern interpretation:

• After the Dec 1 flash crash to 83,827, market rallied to retest 94,150 but failed

• Now we're in a 88,000-94,000 range

• The latest 4h candle is a clear bearish rejection wick from 91,500 — showing supply at that level

• Below, 89,000-89,200 has acted as support multiple times (Dec 6 consolidation)

• The structure shows lower highs (94,152 -> 93,615 -> 91,753 -> 91,509) — bearish short-term

• But higher lows on the daily after 83,827 capitulation

Strategy consideration:
Given the recent bearish rejection from 91,500 with a long upper wick on increased volume, and lower highs forming, a short-bias setup looks favorable. However, we're near the middle of the range so the R:R for shorting from here isn't optimal.

Better setup: Wait for a retest of the 91,400-91,750 resistance zone for a short entry, targeting the 89,000 support and potentially 88,000.

Alternative: Long from 89,000-88,100 support zone, but price is already 90,395, so we'd need a pullback.

Given the very recent bearish rejection wick (high 91,509, closed at 90,395 - long upper wick on the highest volume candle in days), I'll go with a SHORT setup:

• Entry 1: 90,800 (small retracement)

• Entry 2: 91,400 (retest of broken level)

• Target 1: 89,500 (recent consolidation area)

• Target 2: 88,500 (above Dec 5 low)

• Target 3: 87,800 (Dec 7 low area)

• Stop loss: 92,000 (above the rejection wick high of 91,750 with buffer, above prior consolidation)

R:R calculation:

• Avg entry: ~91,100

• SL: 92,000 → risk ~900

• TP1: 89,500 → reward 1,600 → ~1.78R

• TP2: 88,500 → reward 2,600 → ~2.9R

• TP3: 87,800 → reward 3,300 → ~3.7R

Conviction: Moderate. The rejection wick is clear and on volume, lower highs structure is forming, but we're in a chop range after capitulation, which can have whipsaws. Conviction ~0.5.

Amount: 3% * 0.5 = 1.5%

## Thought summary

On the 4h chart, BTC suffered a capitulation flash-crash on Dec 1 from ~90,400 down to 83,827 on massive volume (2755), then recovered sharply to a 94,152 high on Dec 4. Since then the structure has degraded into a sequence of lower highs: 94,152 → 93,615 → 91,753 → 91,509, indicating supply is stepping in at progressively lower levels. The most recent 4h candle (Dec 7 20:00) is a clear bearish rejection wick: opened 91,415, tagged 91,509, then sold off to a low of 88,973 before closing back at 90,395 — a long upper wick on the highest volume of the last 24h (1,606), signaling sellers defended the 91,500 zone aggressively. Below, the 89,000–89,200 area has acted as a pivot during Dec 6 consolidation, and 88,088 (Dec 5 low) / 87,719 (Dec 7 low) sit just under as the next demand cluster.

Setup: SHORT on a retest of the rejected supply zone. Entry 1 at 90,800 (shallow pullback into the body of the rejection candle), Entry 2 (DCA) at 91,400 (retest of the wick body high). Stop loss at 92,000 — sits above the 91,750 wick high and the prior intraday consolidation, invalidates the lower-high structure. Targets ladder into the demand stack: TP1 89,500 (Dec 6 consolidation pivot), TP2 88,500 (above Dec 5 low), TP3 87,800 (Dec 7 swing low). Avg entry ~91,100 gives R of ~900 vs TP3 reward ~3,300 → ~3.7R on the runner, TP1 alone ~1.78R. Bearish for the short-term 4h timeframe; conviction is moderate (0.5) because we are inside a post-capitulation range that can produce whipsaws, so amount sized at 1.5%.

## Signal

```
/place MT
Coin: #BTC/USDT
Leverage: -1
Direction: SHORT
Entry: 1) 90800 2) 91400
Target: 1) 89500/40% 2) 88500/35% 3) 87800/25%
Trigger-BE-Target: 1
Moving-Stop-Loss: 0
SL: 92000
Amount: 1.5%
Confirmation: 0
Force Open: 0
Conviction: 0.5
```