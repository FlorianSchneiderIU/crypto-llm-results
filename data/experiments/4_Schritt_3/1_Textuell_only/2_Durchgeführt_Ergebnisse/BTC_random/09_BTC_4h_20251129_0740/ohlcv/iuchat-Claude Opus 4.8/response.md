## Reasoning

Let me analyze the 4h BTC data.

Recent price action / structure:

• The big crash low was 2025-11-21 at 80646.7 (capitulation candle with huge volume ~4036). That's the swing low.

• From there a recovery base built between ~84000-87000 (Nov 22-26).

• Major breakout on 2025-11-26 16:00 candle: open 86974 → high 90416, close 89960 (big bullish candle, volume 1738). This broke the range.

• Continued up to high of 93105.6 on 2025-11-28 12:00. That's the local swing high (recent peak).

• Then rejection: 2025-11-28 16:00 candle opened 92368, high 92375, dropped to 90203, closed 91156 — bearish rejection candle.

• Following candles: 90895, 90688, 90563 (current). So price is pulling back from 93105 high, now at 90563.

Trend assessment:

• Higher timeframe momentum is bullish since Nov 26 breakout. Series of higher highs and higher lows from the 80646 low → 84252 → 85276 → 86310 → ... up to 93105.

• Currently in a pullback. Price retreated from 93105 to 90563, about -2.7%.

• Key support zone: the breakout area around 90100-90500 (former resistance, Nov 27 lows 90103, 90454, 90667, 90547). Price is sitting right at this support cluster now (~90200-90550). This is a logical retest of the breakout level.

• Below that, 89520 (Nov 26 low after breakout) is next support. Then the 88000-87800 range.

• Resistance: 91900-92000 (immediate), then 93105 (swing high). Above 93105 opens continuation.

Setup idea:
Price is retesting the breakout level (~90100-90500) after a strong impulse up. This is a classic trend-following pullback / buy-the-dip in an uptrend. The 4h structure remains bullish (higher lows intact, above the breakout candle base).

I want to go LONG on the retest of support. Current price 90563 is near support. I'll set:

• Entry 1: ~90400 (current zone, near support cluster)

• DCA Entry 2: ~89550 (the Nov 26 post-breakout low / deeper support)

• Optionally Entry 3: ~88800 (deeper support if pullback extends)

Targets:

• T1: 91900 (immediate resistance / prior local highs)

• T2: 93000 (swing high retest)

• T3: 94500 (extension beyond swing high)

Stop loss: Below the structure. If price breaks below ~88200 (below 88255 Nov 24 low and the 88000 zone), the bullish retest thesis is invalidated. I'll set SL around 88000. Actually the last clean higher low before this leg: Nov 26 low was 86682/86310. But that's far. A tighter invalidation: below 89520 the breakout retest fails. To give room with the DCA at 89550, I need SL below DCA. Let me set SL at 88000 — below 88255 swing low (Nov 24 20:00) and the round 88k. This invalidates the higher-low structure.

Let me compute risk/reward.

Average entry with two entries (90400, 89550). If only entry 1 fills avg=90400; with both ~89975.

• From entry1 90400 to SL 88000 = 2400 risk (2.65%).

• To T1 91900 = +1500, T2 93000 = +2600, T3 94500 = +4100.

R from entry1: T1 = 1500/2400 = 0.63R, T2 = 2600/2400=1.08R, T3=4100/2400=1.71R. Modest but acceptable with high winrate trend pullback.

This is a reasonable trend-following long. Conviction: moderate-high. The breakout is strong, but BTC just had a violent crash week (80k low) so there's overhead chop risk and the rejection at 93105 shows sellers. I'll set conviction 0.6.

Amount = 3% * 0.6 = 1.8%.

Let me verify the support levels with a quick calc on the recent lows to place entries and SL precisely.

## Thought summary

BTC/USDT on the 4h reclaimed structure aggressively: after the Nov 21 capitulation low at 80,647 (max volume flush), price based 84k–87k and then broke out hard on the Nov 26 16:00 candle (86,974 → 89,961 close) on rising volume. The advance extended to a swing high of 93,106 on Nov 28 12:00, printing a clean sequence of higher highs / higher lows — bullish on the 4h.

Currently we're in a healthy pullback: the Nov 28 16:00 candle rejected 92,375 and closed back at 91,157, and price has since drifted to 90,563, parking right on the breakout retest zone. The former resistance turned support cluster sits at 90,100–90,550 (Nov 27 lows: 90,103 / 90,454 / 90,547 / 90,667), making this a textbook trend-following buy-the-dip location. Next support below is 89,520 (post-breakout low), then the 88,000 base.

Plan: LONG the retest. Primary entry at the current support shelf (~90,400), with a DCA at the 89,550 support to improve average if the dip deepens. Targets: 91,900 (immediate resistance), 93,000 (swing-high retest), 94,500 (breakout extension). Invalidation is a break of the higher-low structure: SL at 88,000, below the 88,255 swing low and the 88k round level — at that point the bullish retest thesis is dead.

Risk from primary entry (90,400 → 88,000) is ~2.65%, yielding ~0.6R to T1, ~1.1R to T2 and ~1.7R to T3. The setup leans on a high-probability trend pullback rather than a large R multiple. Given the strong breakout but lingering overhead chop from last week's crash and the visible seller rejection at 93k, I assign moderate conviction (0.6), sizing 1.8%.

## Signal

```
/place MT
Coin: #BTC/USDT
Leverage: -1
Direction: LONG
Entry: 1) 90400 2) 89550
Target: 1) 91900/40% 2) 93000/35% 3) 94500/25%
Trigger-BE-Target: 1
Moving-Stop-Loss: 0
SL: 88000
Amount: 1.8%
Confirmation: 0
Force Open: 0
Conviction: 0.6
```