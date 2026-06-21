## Reasoning

Let me work through the 4h BTC/USDT data.

Current price: 93252.1 (latest close on the 2026-01-06 04:00 candle).

Trend context:

• Strong uptrend in place. SMA25 (91354) > SMA50 (89776) > SMA200 (89275). Price well above all MAs. EMA stack bullish (ema5 93499 > ema12 92820 > ema26 91598 > ema50 90434).

• MACD strongly positive (1222) but histogram is compressing hard: was 286 at the top (01-05 16:00), now down to 122. Momentum is decelerating sharply even though MACD still above signal.

• RSI6 dropped from 87 to 57, RSI12 from 81 to 65, RSI24 from 72 to 64. Clear momentum cooling off the highs.

• Price made a swing high at 94798 (01-05 20:00) and has since pulled back to 93252. Last two candles are red (94313→93880→93768→93252... actually last 3 candles closing lower). The 01-06 00:00 candle is a spinning_top bearish, and 01-05 20:00 had bearish engulfing/harami signals. So short-term we have a corrective pullback within an uptrend.

Fibonacci (swing 94798 high / 86800 low):

• 23.6% = 92910

• 38.2% = 91742

• 50% = 90799

• 61.8% = 89855

Current price 93252 is just above the 23.6% retracement (92910).

Pivots / structure:

• Recent pivot low 90866 (01-04 16:00), pivot high 93384, then continued to 94798.

• Order blocks: bullish OB at 92329-94509 (the 01-05 candle), and below at 89922-91591.

The pullback is shallow so far. The big bullish OB / demand zone is 92329-94509 (current price is inside it). The cleaner demand is the 23.6%-38.2% Fib zone: 92910 down to 91742, which also overlaps the 91807 pivot high (now support) and the 91540/91332 area.

Strategy decision:
Given a strong, intact uptrend with a healthy pullback, a trend-following LONG on a dip into the Fib retracement / order block zone is the highest-probability play. Momentum is cooling (so don't chase at market 93252); better to bid into the 92910 (23.6%) and 91742 (38.2%) zone. These align with the bullish order block 92329-94509 lower edge and the prior pivot/structure around 91540-91807.

Entries:

• Entry 1: 92900 (just at/above 23.6% Fib, top of order block demand)

• Entry 2: 91800 (38.2% Fib + 01-04 pivot high 91807 now support)

• Optional deeper: 50% Fib = 90799 — that's getting close to SMA25 (91354) and the deeper OB; I'll add it as a third DCA for safety since momentum is cooling.

• Entry 3: 90850 (50% Fib / SMA25 region)

Stop loss: Below the 50% retracement and below pivot low 90866 / SMA25. The 61.8% Fib is 89855. A break below ~89800 would invalidate the bullish swing structure (it's below the 01-03 pivot low 89327 too actually—89855 is above 89327). I'll set SL below the 61.8% fib and the deeper order block, around 89300 (below 01-03 pivot low 89327). That gives a clean invalidation: if price breaks below the last significant pivot low 89327, the swing is broken. SL = 89200.

Targets:

• TP1: 94300 (just below swing high 94798 / prior pivot high 94313)

• TP2: 94798 (swing high)

• TP3: 95700 (Fib extension / new highs continuation)

• TP4: 96800 (extended target)

Let me size targets distribution. Trend continuation, take most off near the swing high retest then let runners.

Risk/reward check from average entry. If all three entries fill, avg ≈ (92900+91800+90850)/3 = 91850. SL 89200 → risk ~2650. TP1 94300 → reward ~2450 (~0.9R), TP2 94798 ~2950 (1.1R), TP3 95700 ~3850 (1.45R), TP4 96800 ~4950 (1.87R). Reasonable for trend continuation with high base rate.

If only entry 1 fills (92900): risk to 89200 = 3700, TP1 94300 = 1400 (0.38R). That's poor on entry1 alone, but DCA improves the blended R. Acceptable for a trend pullback.

Conviction: Trend is strongly bullish but momentum is clearly decelerating with bearish candle signals at the top, so this is a pullback-buy that needs the dip to come in. Moderate-high conviction: 0.6.

Amount = 3% * 0.6 = 1.8%.

Trigger-BE after TP1 (reaching first target) → 1. Set Moving-Stop-Loss 0.

Direction: LONG, trend following with DCA into Fib/OB demand.

## Thought summary

BTC/USDT 4h is in a clean, mature uptrend: full bullish MA stack (SMA25 91.35k > SMA50 89.78k > SMA200 89.28k) and bullish EMA fan, with price having printed a fresh swing high at 94,798 on 01-05. However, momentum is decelerating: MACD histogram has rolled over from ~287 to ~122, RSI6 collapsed from 87 to 57, and the top of the move printed bearish signals (bearish engulfing/harami on 01-05 20:00, bearish spinning top on 01-06 00:00). Price is now pulling back and sits at 93,252, right around the 23.6% Fib (92,910).

This favors a trend-following LONG on the dip rather than chasing at market. I want to bid into the demand cluster below: the 23.6% Fib (92,910) sits at the lower edge of the 01-05 bullish order block (92,329–94,509); the 38.2% Fib (91,742) aligns with the 01-04 pivot high 91,807 now acting as support; and the 50% Fib (90,799) overlaps SMA25 (91,354) and the deeper order block. I stagger three entries across this zone.

Invalidation: a break of the last significant pivot low (89,327, 01-03) and the 61.8% Fib (89,855) breaks the bullish swing structure, so SL goes just under that at 89,200.

Targets: first the prior pivot high / swing-high retest (94,300 then 94,798), then continuation extensions at 95,700 and 96,800. BE activates after TP1.

Conviction is moderate-high (0.6): trend strongly supports longs, but cooling momentum means I require the pullback to fill rather than entering at market. Amount = 3% × 0.6 = 1.8%.

## Signal

```
/place MT
Coin: #BTC/USDT
Leverage: -1
Direction: LONG
Entry: 1) 92900 2) 91800 3) 90850
Target: 1) 94300/40% 2) 94798/25% 3) 95700/20% 4) 96800/15%
Trigger-BE-Target: 1
Moving-Stop-Loss: 0
SL: 89200
Amount: 1.8%
Confirmation: 0
Force Open: 0
Conviction: 0.6
```