## Reasoning

Let me work through the DOGE/USDT data.

Current price: 0.11276 (this matches the last 4h close at 0.112760, the low of the latest candle).

Let me trace the recent price action and structure:

Macro trend (4h): The series starts around 0.1255 on Jan 23 and grinds down. Key events:

• Jan 25 16:00: big bearish candle 0.1223 -> 0.11879 on huge volume (14.5M). First capitulation leg.

• Recovery to ~0.1262 by Jan 27-28 (relief bounce).

• Jan 28 onwards: rejection at 0.1277, then sharp decline.

• Jan 29 12:00: big bearish 0.1211 -> 0.11619 on 14.7M volume.

• Jan 29 16:00: 0.1162 -> 0.11556, low 0.11437, on 20.1M volume.

• Jan 30 00:00: low 0.11215 on 26.7M volume (max volume in dataset = climax/capitulation).

• Then a bounce: 0.11215 low -> recovery to 0.11871 high (Jan 30 16:00), then fade back to 0.11276 close at Jan 31 04:00.

Trend assessment: This is a clear downtrend on 4h. Lower highs (0.1277 -> 0.11871) and lower lows (0.11879 -> 0.11437 -> 0.11215). Price is below where it was a week ago. The structure is bearish.

Where are we now? Price bounced from 0.11215 (Jan 30 low) to 0.11871, then rolled back over to 0.11276. The latest candle (Jan 31 04:00) is bearish: 0.11517 open -> 0.11276 close, low 0.11211. So price is retesting the recent low zone around 0.1121-0.1124.

Key levels:

• Support: 0.11215 (Jan 30 swing low), 0.11437 (Jan 29 low). The 0.1121 area has been tested twice (Jan 30 00:00 low 0.11215, Jan 31 04:00 low 0.11211) — double-bottom-ish, but in a downtrend these often break.

• Resistance: 0.11871 (recent bounce high), 0.1207-0.1218 (prior breakdown zone), 0.1262 (relief high).

Volume: The down moves came on massive volume (climax at 26.7M). The bounce afterward was decent but is now fading. The reapproach to the lows on lighter volume could go either way.

Decision logic — what maximizes Winrate * R?

Two scenarios:

• Double-bottom long at 0.1121 support, targeting the bounce back to 0.117-0.118. Risk: in a strong downtrend, longing into support is counter-trend and the climax volume suggests sellers in control. SL would go below 0.1121, giving small room.

• Trend-following short on the failed bounce. We just had a lower high at 0.11871 and price is rolling back to retest lows. A break of 0.1121 opens the path lower (next meaningful support is psychological 0.110, then 0.105). This aligns with the dominant downtrend.

Double-bottom long at 0.1121 support, targeting the bounce back to 0.117-0.118. Risk: in a strong downtrend, longing into support is counter-trend and the climax volume suggests sellers in control. SL would go below 0.1121, giving small room.

Trend-following short on the failed bounce. We just had a lower high at 0.11871 and price is rolling back to retest lows. A break of 0.1121 opens the path lower (next meaningful support is psychological 0.110, then 0.105). This aligns with the dominant downtrend.

The cleaner, higher-probability setup is trend-following short, but price is currently sitting right at the double-bottom support (0.11276, just above 0.1121). Shorting right at support is poor R:R because if 0.1121 holds, we bounce against us immediately.

Better approach for a short: wait for a bounce into resistance to short the lower high, OR short the breakdown of 0.1121. Given the format, I'll use a DCA short structure with entries at current price and into the resistance/bounce zone, with SL above the recent lower high.

Actually, let me reconsider. Price at 0.11276 is in no-man's-land — just above the double bottom. A short here risks the immediate bounce. A long here risks the breakdown.

Best plan: Short with scaled entries layered into the bounce zone (current 0.11276 and higher at 0.1148 and 0.11871), so I sell into strength near the lower high, targeting a breakdown to new lows. SL above the bounce high structure, say above 0.1207 (clears the 0.11871 high with buffer). Targets: 0.1108, 0.1090, 0.1060.

Let me reconsider SL placement. The clear invalidation of the bearish thesis is a reclaim above the 0.11871 lower high and ideally above 0.1207 breakdown zone. If I place SL at 0.1207, that invalidates the lower-high structure. But that's far from a 0.11276 entry. With DCA averaging entries higher (avg around 0.1154 if filled at 0.11276/0.1148/0.11871), the SL at 0.1207 is reasonable.

Targets below: 0.1108 (just above the 0.1121 double bottom for partial — actually want targets below entries for a short). Entry avg ~0.1154. Targets: 0.1121 (double bottom retest), 0.1090, 0.1060, 0.1030.

Hmm, but first target 0.1121 is above current 0.11276? No, 0.1121 < 0.11276, good — it's below, valid for short.

Let me set:

• Entries: 1) 0.11276 2) 0.11500 3) 0.11850

• Targets: 1) 0.11150/40% 2) 0.10900/30% 3) 0.10600/30%

• SL: 0.12080

R:R check from first entry 0.11276: risk to SL = 0.00804. Reward to TP1 = 0.00126 (small), to TP3 = 0.00676. From averaged entry it improves. The first TP at 0.1115 is only just below the double bottom — quick partial to de-risk makes sense.

Conviction: downtrend is clear and on high volume (bearish), but we're shorting right at a double-bottom support which is risky (could bounce). Medium conviction ~0.55.

Amount = 3% * 0.55 ≈ 1.65%.

This is a trend-following short into a fading bounce, betting the double bottom breaks given climactic selling volume and lower highs.

## Thought summary

DOGE/USDT is in a clear 4h downtrend. We have a sequence of lower highs (0.1277 → 0.11871) and lower lows (0.11879 → 0.11437 → 0.11215). The two big down legs printed on climactic volume — Jan 29 16:00 (~20M) and Jan 30 00:00 (~26.7M, the largest bar in the set) — which signals aggressive distribution and sellers in control. The subsequent bounce from 0.11215 to 0.11871 is corrective and is now fading: the latest candle is bearish (0.11517 → 0.11276) and price is rolling back to retest the 0.1121 double-bottom support.

Bias: bearish on 4h. The setup is a trend-following short into the failing relief bounce. Because price is sitting just above the 0.1121 double bottom, shorting at spot alone is poor R:R (immediate bounce risk), so I scale entries higher into the bounce/lower-high zone (0.11276 / 0.1150 / 0.1185) to sell into strength near the lower high at 0.11871.

Invalidation: a reclaim of the 0.11871 lower high and the 0.1207 breakdown shelf would break the bearish structure — SL placed at 0.1208.

Targets: first partial at 0.1115 (just below the double bottom, quick de-risk on a breakdown), then 0.1090 and 0.1060 as the trend extends to new lows. BE activated after TP1 to protect the position once the double bottom cracks.

Conviction is moderate (~0.55): the trend and volume are firmly bearish, but we are shorting near a tested support, so the double bottom could hold and squeeze. Amount sized at ~1.65% (3% × 0.55).

## Signal

```
/place MT
Coin: #DOGE/USDT
Leverage: -1
Direction: SHORT
Entry: 1) 0.11276 2) 0.11500 3) 0.11850
Target: 1) 0.11150/40% 2) 0.10900/30% 3) 0.10600/30%
Trigger-BE-Target: 1
Moving-Stop-Loss: 0
SL: 0.12080
Amount: 1.65%
Confirmation: 0
Force Open: 0
Conviction: 0.55
```