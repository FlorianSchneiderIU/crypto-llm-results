## Reasoning

Let me analyze the 4h data for XRP/USDT. Current price is 1.92943.

Trend context: The data spans Nov 14 to Nov 22. Price started around 2.31 and has been in a clear, persistent downtrend. Sequence of lower highs and lower lows:

• 2.34 (Nov 14) → 2.30 → 2.28 → 2.24 → ... → 2.14 capitulation → bounce to 2.24 → roll over → 2.13 → 2.08 → 2.03 low → small bounce → 2.14 → then a sharp dump to 1.844 (Nov 21 04:00 low), then 1.820 (Nov 21 12:00 low).

• The 1.8447 / 1.8207 area marks the recent capitulation low.

Recent action (last ~24h): After the 1.8207 low on Nov 21 12:00, price bounced strongly: 1.911 close, then 1.948, 1.950, 1.948, 1.952, 1.917, 1.929. So we've had a recovery/stabilization between ~1.89 and ~1.96. Price is consolidating around 1.92-1.95.

Key levels:

• Resistance: 1.965 (Nov 21 high cluster ~1.965), then 1.998 (Nov 21 16:00 high), then 2.03-2.05.

• Support: 1.889-1.894 (recent intraday lows in the consolidation), then 1.844 (swing low), then 1.820 (capitulation low).

The macro trend is clearly bearish (down ~17% over the period). However, the most recent 6 candles show a stabilization/base-building above the 1.844 low with reduced volatility. We're sitting at 1.929, mid-range of the 1.89-1.96 consolidation.

Strategy consideration:
Given the dominant downtrend, trend-following would favor shorts. But price just put in a sharp capitulation and is now consolidating, so shorting into the bottom of a multi-day decline at mid-range is poor R:R.

Option A: Mean reversion long off the 1.89 support / 1.844 swing low. The consolidation is holding. A bounce play toward 1.965 / 1.998 resistance. But the trend is down, so longs are counter-trend — risky.

Option B: Short on a retest of resistance (1.965-1.998), targeting a continuation down to 1.844 and below. This aligns with the dominant trend. The consolidation looks like a bearish flag/distribution after the dump. A rejection at 1.965-2.00 offers a clean short with stop above 2.03.

I prefer the trend-following short, but I want better entry. Current price 1.929 is mid-range. Entering short here with DCA up into 1.965 and 1.998 gives a good average. Stop above 2.035 (above the 2.026-2.05 area and the 1.998 high). Targets: 1.875, 1.844, 1.82, and stretch to 1.78.

Let me check R:R. Average entry if filled: say weight entries 1.945 (near current/first), 1.965, 1.998 → avg ~1.969. Stop 2.036 → risk ~0.067. First target 1.875 → reward 0.094. Down to 1.82 → 0.149. Good R multiples.

But conviction: this is a consolidation that could break either way. The trend strongly favors down. I'll go moderate conviction. The consolidation has held 1.89 several times though — risk of a squeeze higher. Given the persistent lower-high structure and weak bounces (each bounce sold into), I lean bearish.

Conviction: ~0.5. Amount = 3% * 0.5 = 1.5%.

Entries: 1) 1.945 2) 1.968 3) 1.998 (scale into rallies/resistance).
SL: 2.037 (above the 1.998 high and round 2.00, beyond the 2.026 wick).
Targets: 1) 1.876 2) 1.845 3) 1.821 4) 1.782.

Let me set first entry slightly above current to catch a small bounce, since current is 1.929. Actually placing first entry at 1.945 means waiting for a bounce — reasonable. If price drops first, the trade just doesn't fill the upper entries. Acceptable.

I'll allocate target percentages favoring the first targets since trend continuation may stall near prior lows: 40% / 25% / 20% / 15%.

Trigger-BE-Target: 2 (activate breakeven after second target hit).

## Thought summary

XRP/USDT on the 4h is in a clear, mature downtrend: from ~2.34 on Nov 14 down to a capitulation low of 1.8207 on Nov 21, a string of lower highs and lower lows, with every bounce being sold into. That structure is firmly bearish across the multi-day timeframe.

Since the 1.844/1.820 capitulation low, price has stabilized into a tight consolidation between ~1.89 support and ~1.965 resistance, currently sitting mid-range at 1.929. This looks like a bearish flag / distribution rather than a reversal — bounces are weak and volume on up-candles is lower than on the dump candles. Overhead resistance sits at 1.965, then 1.998 (Nov 21 high), and the 2.026–2.05 zone.

My plan is a trend-following short, scaling into strength toward resistance to get a better average. First entry near 1.945 (small bounce from current), DCA at 1.968 (consolidation high) and 1.998 (key resistance / prior swing high). Stop is placed at 2.037, above the 1.998 high, round 2.00 and the 2.026 wick, so the structure must genuinely break to invalidate.

Targets step down through the prior lows: 1.876 (first support / recent lows), 1.845 (swing low), 1.821 (capitulation low), and a stretch to 1.782 on continuation. This offers a favorable reward-to-risk (roughly 1.4R to first target and well over 3R to the lower targets on a filled average).

Conviction is moderate (0.5): the dominant trend strongly favors downside, but price is consolidating and a squeeze back toward resistance is possible — which is exactly why I scale entries into strength. Position sizing is therefore 1.5% of equity.

## Signal

```
/place MT
Coin: #XRP/USDT
Leverage: -1
Direction: SHORT
Entry: 1) 1.945 2) 1.968 3) 1.998
Target: 1) 1.876/40% 2) 1.845/25% 3) 1.821/20% 4) 1.782/15%
Trigger-BE-Target: 2
Moving-Stop-Loss: 0
SL: 2.037
Amount: 1.5%
Confirmation: 0
Force Open: 0
Conviction: 0.5
```