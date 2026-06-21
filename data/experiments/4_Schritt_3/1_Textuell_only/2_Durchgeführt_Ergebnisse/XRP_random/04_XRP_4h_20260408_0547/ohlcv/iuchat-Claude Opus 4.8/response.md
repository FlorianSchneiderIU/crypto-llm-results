## Reasoning

Let me analyze the XRP/USDT 4h data.

Current price: 1.37962

Recent price action context:

• The data spans roughly March 31 to April 8.

• Range from late March: price oscillated between ~1.28 and ~1.37.

• Key low cluster: 1.278920 (April 5), 1.280200 (April 2), 1.295000 (April 7) — strong support zone around 1.28-1.30.

• The most significant event: April 7 20:00 candle — a massive bullish breakout candle. Open 1.314080, high 1.396260, close 1.378890 on enormous volume (22.5M, by far the largest in the dataset). This is a huge volume spike breakout — very bullish. Price ran from ~1.314 to ~1.396 in one candle.

• Following candles: April 8 00:00 — open 1.378880, high 1.384130, low 1.360090, close 1.369950 (slight pullback/consolidation). April 8 04:00 — open 1.370130, high 1.387440, low 1.369080, close 1.379620 (recovery, holding gains).

So we have a strong breakout with massive volume, followed by consolidation holding above 1.36. This is a bullish continuation setup. The breakout candle high was 1.396260, which acts as immediate resistance. Above that, it's open air (round number 1.40, then prior highs from the dataset don't go above ~1.40).

Resistance levels:

• 1.396 (breakout high)

• 1.40 psychological

• Beyond that, no recent resistance in data; 1.42, 1.45 extension targets.

Support levels:

• 1.360 (April 8 low / consolidation low)

• 1.350-1.345 (prior structure, the breakout origin)

• 1.314 (breakout candle open)

Strategy choice: This is a trend-following / breakout continuation setup. After a massive volume breakout, the highest probability is continuation. Price is consolidating just below the breakout high (1.396) and holding above 1.36.

The ideal entry: Buy on a shallow pullback toward the breakout zone. Current price 1.37962. I'd place a primary entry near current/slight pullback and a DCA lower toward 1.362 (the consolidation support / retest of breakout).

Entry plan:

• Entry 1: 1.372 (slight pullback from current)

• Entry 2 (DCA): 1.358 (retest of breakout origin / consolidation low)

Stop loss: Below the consolidation structure and below the breakout. If price falls back below ~1.345 (the level it broke out from), the breakout is invalidated. I'll set SL at 1.339, below the 1.345 structure and below the April 7 16:00 area. This gives room. Actually, the breakout candle opened at 1.314 — a deep SL. But a tighter SL below the consolidation low at 1.360 / structure at 1.345 is better for R. Let me set SL just below 1.345 → 1.3415. That protects against breakout failure while keeping reasonable R.

Average entry (50/50): (1.372 + 1.358)/2 = 1.365. Risk to SL 1.3415 = 0.0235 (~1.7%).

Targets:

• TP1: 1.395 (just below breakout high resistance) — take partial

• TP2: 1.41 (above breakout high, psychological extension)

• TP3: 1.43 (measured move extension)

• TP4: 1.45

Measured move: breakout candle range ~0.082 (from 1.314 to 1.396). Added to consolidation ~1.36 gives ~1.44. So 1.43-1.45 is reasonable.

R calculation from avg entry 1.365:

• TP1 1.395: +0.030, R = 0.030/0.0235 = 1.28

• TP2 1.41: +0.045, R = 1.9

• TP3 1.43: +0.065, R = 2.77

• TP4 1.45: +0.085, R = 3.6

Decent risk/reward. Win rate for breakout continuation with volume confirmation is moderate-high.

Conviction: The massive volume breakout and holding is convincing, but price is already extended (we're buying near the breakout top, risk of a deeper retest). Conviction ~0.6.

Amount = 3% * 0.6 = 1.8%.

Trigger-BE-Target: 1 (move to breakeven after TP1).

Direction: LONG.

## Thought summary

XRP/USDT 4h shows a high-conviction bullish breakout. The April 7 20:00 candle exploded from 1.314 to a 1.396 high, closing at 1.379 on ~22.5M volume — by far the largest volume bar in the dataset (3-4x normal). This is a textbook volume-confirmed breakout out of the 1.28-1.37 range that had capped price since late March.

Subsequent 4h candles (April 8) held the gains: price consolidated between 1.360 and 1.387 without giving back the breakout, which is bullish continuation behavior rather than a failed spike. Immediate resistance is the breakout high at 1.396, then the 1.40 psychological level; above that there is little overhead supply in the data, opening room toward 1.43-1.45 (measured move ≈ breakout range of 0.082 added to the 1.36 base).

Support sits at 1.360 (consolidation low) and 1.345 (breakout origin). A return below 1.345 would invalidate the breakout, so the stop goes just under that at 1.3415.

Plan: trend-following long with a primary entry on a slight pullback to 1.372 and a DCA at 1.358 (retest of the breakout zone), average ≈ 1.365. SL 1.3415 (~1.7% from avg). Targets scale out at 1.395 (resistance), 1.41, 1.43 and 1.45, giving roughly 1.3R to 3.6R. Conviction 0.6 — the setup is strong but entry is somewhat extended after a vertical move, so size is moderate (1.8%). Breakeven activates after TP1.

## Signal

```
/place MT
Coin: #XRP/USDT
Leverage: -1
Direction: LONG
Entry: 1) 1.372 2) 1.358
Target: 1) 1.395/30% 2) 1.41/30% 3) 1.43/20% 4) 1.45/20%
Trigger-BE-Target: 1
Moving-Stop-Loss: 0
SL: 1.3415
Amount: 1.8%
Confirmation: 0
Force Open: 0
Conviction: 0.6
```