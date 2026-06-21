## Reasoning

Let me analyze the DOGE/USDT 4h data and chart.

Price action overview:

• The series starts at ~0.1027 (Mar 4) and sells off steadily to a low of 0.08668 on Mar 8 20:00. That's the swing low.

• From 0.08668, price bottomed and reversed upward. We see a recovery: Mar 9 candles climbed from ~0.089 to ~0.091, then Mar 10 saw a strong spike to 0.0997/0.10041 high (the 0.10041 high on Mar 10 16:00), with big volume (43M+ on the green candle Mar 10 12:00). That was a blow-off / rejection — the candle wicked up to 0.10041 then closed back at 0.09477, forming a bearish rejection wick.

• After that rejection, price pulled back to ~0.0915-0.092 area (Mar 11), found support, and then is grinding back up. Latest candles (Mar 12) are constructive: 0.0928 → 0.09468 → 0.0941 → 0.09444 → 0.09472. Current price 0.09472.

Key levels:

• Swing low: 0.08668 (Mar 8)

• Recent consolidation support: ~0.0914-0.0918 (Mar 11 lows 0.09124, 0.09147)

• Local support / mid: ~0.0921-0.0924

• Resistance 1: ~0.0958-0.0997 (the Mar 10 spike zone)

• Major resistance: 0.10041 / 0.1043

Trend structure:

• Higher lows since 0.08668: 0.08668 → 0.0892 → 0.0914/0.0918 → current basing around 0.0944. This is a sequence of higher lows, indicating a developing uptrend / recovery.

• The Mar 10 spike to 0.100 was rejected, but the subsequent pullback held above the prior consolidation and made higher lows. Price has recovered most of the pullback and sits at 0.09472, near the upper part of the recent range.

• Volume: declining on the pullback (Mar 11) and the recent up moves are on moderate volume. The big down-day volume has dried up. This is mildly bullish.

Trade idea:
Given higher lows and recovery momentum, a trend-following/continuation LONG is favored. Current price 0.09472. I'd want entries near current price with a DCA lower into the support zone (~0.0935 and ~0.0922) to improve average and account for a pullback.

Structure:

• Entry 1: 0.0945 (near current price)

• Entry 2 (DCA): 0.0935 (minor support, prior breakout area)

• Entry 3 (DCA): 0.0922 (consolidation support / higher low zone)

Stop loss: Must sit below the higher-low structure. The Mar 11 lows are ~0.09124-0.09147. A break below ~0.0912 invalidates the higher-low uptrend. I'll place SL at 0.0905, comfortably below the 0.0914 support and the round 0.091 level, but above the deeper 0.0892 low. Actually 0.0905 gives room. Let me set SL = 0.0902 to clear the 0.0904-0.0912 cluster.

Targets:

• Resistance zone starts ~0.0958 (recent swing), then 0.0975, then the 0.0997/0.10041 spike high, then 0.1027.

• TP1: 0.0958 (first resistance, take a good chunk)

• TP2: 0.0975

• TP3: 0.0997 (spike high)

• TP4: 0.1025 (full retrace of the down move)

Risk/Reward check (from blended entry ~0.0939 if all fill, or entry 1 0.0945):

• From 0.0945 to SL 0.0902 = 0.0043 risk.

• To TP1 0.0958 = 0.0013 (small), TP2 0.0975 = 0.0030, TP3 0.0997 = 0.0052, TP4 0.1025 = 0.0080.
The first target is close, but weight toward later targets. R is decent on the higher TPs.

Conviction: The structure is constructive (higher lows, volume drying on pullback, recovery), but DOGE was rejected hard at 0.100 and we're in mid-range, not a clean breakout. Moderate conviction ~0.55.

Amount: 3% * 0.55 = 1.65%.

Trigger-BE-Target: set to 2 so breakeven activates after TP2, since TP1 is close.

## Thought summary

DOGE/USDT printed a swing low at 0.08668 on Mar 8 and has since carved a clean sequence of higher lows (0.08668 → ~0.0892 → 0.0914/0.0918), signaling a recovery/uptrend on the 4h. Mar 10 produced a momentum spike to 0.10041 on the highest volume in the window (~43M), but it was rejected and closed back at 0.0948 — a bearish upper wick that capped the move. The subsequent pullback (Mar 11) held above the prior consolidation and made another higher low around 0.0914, with volume drying up — bullish, indicating sellers are exhausted. Mar 12 candles are constructive, grinding back to 0.09472 (current), near the top of the recent base.

Net read: 4h structure is mildly bullish (higher lows + declining pullback volume), favoring a continuation LONG, but we sit mid-range under the 0.0997-0.10041 rejection zone, so this is a measured swing rather than a high-conviction breakout.

Plan: Trend-following LONG with staggered entries — first near current price (0.0945), DCA at 0.0935 (minor support/breakout retest) and 0.0922 (higher-low consolidation support). Stop below the 0.0914 higher-low cluster and the round 0.091 level, at 0.0902, which invalidates the uptrend structure. Targets ladder up through resistance: 0.0958 (first resistance, partial), 0.0975, 0.0997 (spike high), 0.1025 (full retrace). Breakeven activates after TP2 since TP1 is tight. Conviction moderate (0.55) → amount 1.65%.

## Signal

```
/place MT
Coin: #DOGE/USDT
Leverage: -1
Direction: LONG
Entry: 1) 0.0945 2) 0.0935 3) 0.0922
Target: 1) 0.0958/25% 2) 0.0975/30% 3) 0.0997/25% 4) 0.1025/20%
Trigger-BE-Target: 2
Moving-Stop-Loss: 0
SL: 0.0902
Amount: 1.65%
Confirmation: 0
Force Open: 0
Conviction: 0.55
```