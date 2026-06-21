## Reasoning

Let me work through the XRP/USDT 4h data.

Current price: 2.09598

Recent price action overview:

• The series starts around 2.28 (Jan 7) and declines steadily to a low near 2.023 (Jan 12 08:00). That's the local bottom of the swing.

• From Jan 12 low (~2.0234) the price reversed and rallied strongly: Jan 13 12:00 onward we see big green candles with rising volume — 2.098 → 2.139 → 2.165 → 2.183 (peak 2.19226 on Jan 14 00:00) with very high volume (6.2M, 8.2M, 4.5M). This is a clear impulsive bounce off support.

• After topping at ~2.192 (Jan 14 00:00), price rolled over: 2.148 → 2.115, bounced to 2.155/2.176, then faded again. Jan 15 00:00 had a sharp drop to 2.0814 (volume 4.3M), then a weak bounce to 2.112, and currently at 2.096.

So the structure: strong rally from 2.023 to 2.192 (range ~0.169), then a pullback. Current price 2.096 sits roughly mid-range of that impulse. The 2.192 high is now resistance; the 2.023-2.04 area is the major swing low support.

Key levels:

• Resistance: 2.176 (recent lower high), 2.192 (swing high).

• Support: 2.081-2.088 (recent lows Jan 15), then 2.045-2.053, then 2.023-2.037 (swing low).

• Current price 2.096 is just above the 2.081-2.088 support shelf.

Trend assessment:

• Higher timeframe (whole dataset) is still in a downtrend from 2.28, but the most recent leg shows a higher low (2.023 on Jan 12 vs continued lows) and a strong impulsive rally — that's a potential trend reversal / range formation.

• Short-term (last ~24h): price made a lower high (2.176 < 2.192) and is pulling back. We had a sharp sell candle to 2.081 then recovery. Momentum is choppy/neutral-to-slightly bearish in the immediate term but holding above support.

Volume: The up-move on Jan 13-14 came with the highest volumes in the set (strong demand). The pullback volumes are lower except the Jan 15 00:00 flush. This favors buyers — the impulse was conviction-driven, the pullback is corrective.

Setup decision:
The cleanest, highest-probability setup is a LONG on a pullback into the support shelf. Price is at 2.096, just above the 2.081-2.088 support. I'd want entries staggered into the demand zone:

• Entry 1 near current/slightly below: ~2.090 (top of support shelf)

• DCA entry into the 2.060-2.053 zone (deeper retest, prior consolidation/breakout area)

Stop loss: below the swing low structure. The 2.023 low is the key invalidation. Place SL slightly below at ~2.018. If price breaks 2.023 with conviction, the bullish thesis (higher low) is dead.

Targets:

• TP1: 2.140 (the breakout/retest area and prior pivot) — high probability, take most off here.

• TP2: 2.176 (recent lower high resistance).

• TP3: 2.192 (swing high).

Let me compute R:

• Average entry: if both fill, (2.090 + 2.057)/2 ≈ 2.0735. If only first fills, entry 2.090.

• Using entry 1 = 2.090, SL = 2.018 → risk = 0.072.

• TP1 2.140 → reward 0.050 → R ≈ 0.69. That's below 1R, not great for TP1.

Hmm, TP1 too close relative to stop. Let me reconsider. The risk is wide (0.072) because stop is at swing low. To improve R, I should rely on the DCA to lower average entry, and weight targets further out.

With both entries filled, avg ≈ 2.0735, SL 2.018 → risk 0.0555.

• TP1 2.140 → reward 0.0665 → R ≈ 1.20

• TP2 2.176 → reward 0.1025 → R ≈ 1.85

• TP3 2.192 → reward 0.1185 → R ≈ 2.13

That's much better. But entry 1 at 2.090 is below current 2.096 — good, it's a limit buy on small dip. The DCA at 2.057 catches the deeper retest into the consolidation/breakout zone.

Conviction: The reversal structure (higher low + strong volume impulse) is constructive, but the short-term lower high and choppy pullback introduce uncertainty, and the broader downtrend isn't fully invalidated. Moderate conviction ~0.55.

Amount = 3% * 0.55 ≈ 1.65%.

Direction: LONG, mean-reversion/pullback-into-demand within a developing reversal.

Target weighting: TP1 50%, TP2 30%, TP3 20%. Take the bulk at TP1 given proximity to resistance.

Trigger-BE-Target: after TP1 (target 1) move to breakeven to protect the position.

## Thought summary

XRP/USDT, 4h. The dataset shows a controlled downtrend from 2.28 (Jan 7) into a swing low of 2.023 on Jan 12, followed by a sharp, high-volume impulsive rally to 2.192 (Jan 14 00:00) — the strongest volume candles in the set (6-8M), signaling genuine demand and a likely higher low. Since the 2.192 peak, price has printed a lower high at 2.176 and is correcting, with a sharp flush to 2.081 on Jan 15 that was bought back. Price now sits at 2.096, resting just above the 2.081-2.088 support shelf.

Read: bullish reversal structure on the recent leg (higher low + volume-backed impulse) but short-term corrective/choppy with a lower high in place, and the macro leg from 2.28 is still technically a downtrend. Net bias: constructive long on a pullback into demand, with moderate conviction.

Plan: stagger long entries into the demand zone — first at 2.090 (top of support shelf, just below spot), DCA at 2.057 (deeper retest into the Jan 12-13 breakout/consolidation zone). Stop below the 2.023 swing low at 2.018; a break there invalidates the higher-low thesis. With both entries filled (avg ~2.074), the structure gives ~1.2R to TP1 (2.140, prior pivot/retest), ~1.85R to TP2 (2.176, lower-high resistance), and ~2.13R to TP3 (2.192, swing high). I weight the bulk at TP1 given proximity to overhead resistance, and move to breakeven after TP1 fills.

Conviction 0.55 → amount 1.65%.

## Signal

```
/place MT
Coin: #XRP/USDT
Leverage: -1
Direction: LONG
Entry: 1) 2.090 2) 2.057
Target: 1) 2.140/50% 2) 2.176/30% 3) 2.192/20%
Trigger-BE-Target: 1
Moving-Stop-Loss: 0
SL: 2.018
Amount: 1.65%
Confirmation: 0
Force Open: 0
Conviction: 0.55
```