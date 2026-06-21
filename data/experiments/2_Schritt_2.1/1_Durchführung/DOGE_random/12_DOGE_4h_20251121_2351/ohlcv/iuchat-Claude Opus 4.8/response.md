## Reasoning

Let me analyze the DOGE/USDT 4h data carefully.

Price action overview:

• The data starts around 0.161-0.165 (mid Nov 13-16), trading in a sideways consolidation between roughly 0.154 and 0.166.

• Around Nov 17, price broke down hard: 0.165 -> 0.152 -> 0.149 (a sharp drop on rising volume).

• Then a recovery bounce back up to ~0.162 by Nov 18-19.

• From Nov 19 onward, a fresh leg down: 0.162 -> 0.148 -> 0.157 bounce -> then a major capitulation.

• Nov 20 16:00 huge red candle (59M volume) 0.157 -> 0.149.

• Nov 21 04:00 massive red candle 0.146 -> 0.134 low, close 0.140 (49M volume). This is the capitulation low at 0.13328 (Nov 21 12:00 low) / 0.13438 (Nov 21 04:00 low).

• After that, price stabilized: 0.136, 0.137, 0.139, 0.140 closes. Last close 0.14028, current price 0.14028.

So the structure is a clear downtrend. The recent low is ~0.1333-0.1344. After the capitulation, the last 4 candles (Nov 21 08:00 onward) show: 0.13677, 0.13796, 0.13996, 0.14028 - higher closes, suggesting a short-term stabilization/bounce attempt off the low. Volume on the last bounce candles is declining relative to the capitulation, which is typical of a relief bounce rather than a strong reversal.

Trend context: Strongly bearish on the 4h. Lower highs, lower lows. The overall move from 0.172 down to 0.133 is a ~22% decline. Currently price at 0.14028.

Key levels:

• Resistance: 0.1437 (Nov 21 16:00 high), 0.146-0.147 (broken support now resistance), 0.149-0.150 (prior consolidation/breakdown zone).

• Support: 0.1333-0.1344 (capitulation low), 0.1357 (recent low).

Trade decision considerations:
Two options:

• Trend-following short on a bounce into resistance. The dominant trend is down. A bounce into 0.143-0.147 would offer a high-quality short with the trend. Targets back toward the lows 0.135, 0.133, and extension lower.

• Mean-reversion long off the capitulation low for a bounce. Risky against the trend.

Given the instruction to maximize Winrate * R and trade with the dominant trend, a short on a bounce is favorable. Current price 0.14028 is just above the low; entering short here risks being too close to support (0.1333). Better to wait for a bounce into resistance.

Let me set up a short with entries scaled into the resistance zone:

• Entry 1: 0.1425 (near the 0.1437 high / round level area)

• Entry 2: 0.1468 (broken support, deeper into resistance ~0.146-0.147)

Average entry around 0.1446.

Stop loss: above the 0.149-0.150 reclaim zone. If price reclaims 0.150 the breakdown is invalidated. Set SL at 0.1505.

Targets (downside):

• TP1: 0.1357 (recent minor low / partial)

• TP2: 0.1345 (just above capitulation low)

• TP3: 0.1335 (capitulation low)

• TP4: 0.1290 (extension if breakdown continues)

Let me check R:R. Average entry ~0.1446, SL 0.1505 => risk ~0.0059. 
TP1 0.1357 => reward 0.0089 (~1.5R). TP3 0.1335 => 0.0111 (~1.9R). TP4 0.129 => 0.0156 (~2.6R). Reasonable.

Actually let me reconsider entries. Current price 0.14028. For a short on a bounce, the first reasonable resistance is the recent swing high 0.1437. Entering 0.1425 makes sense as a limit. Second entry 0.1465 in the broken-support zone.

Conviction: The trend is clearly down which supports the short, but we're near a capitulation low where bounces can be violent, and we're betting on a bounce filling our entries. Moderate conviction ~0.6.

Amount = 3% * 0.6 = 1.8%.

Let me finalize percentages on targets: TP1 30%, TP2 25%, TP3 25%, TP4 20%.

Trigger-BE-Target: 1 (move to BE after first target hit, prudent near volatile lows).

This is a trend-following short setup. Direction SHORT.

## Thought summary

DOGE/USDT on the 4h is in a clear, well-established downtrend. After consolidating between 0.154-0.166 through Nov 13-16, price broke down in two impulsive legs: the first into 0.149 on Nov 17-18, and a second, much heavier capitulation on Nov 20-21. The Nov 20 16:00 candle (59M volume) and the Nov 21 04:00 candle (49M volume, 0.146 -> 0.134) mark a high-volume flush that printed the swing low at 0.1333-0.1344. This is decisively bearish for the 4h timeframe: persistent lower highs and lower lows, with the strongest volume appearing on down candles.

The last four candles (0.13677, 0.13796, 0.13996, 0.14028) show a tepid, declining-volume relief bounce off the capitulation low — characteristic of a counter-trend bounce rather than a genuine reversal. I therefore want to fade strength and short into resistance with the dominant trend.

Resistance sits at 0.1437 (Nov 21 swing high) and the broken-support zone 0.146-0.147; the 0.149-0.150 area is the invalidation level where the breakdown structure would be reclaimed. Supports below are 0.1357, then the 0.1333-0.1344 capitulation low.

Plan: a trend-following short scaled into the 0.1425 / 0.1468 resistance band (avg ~0.1446), stop above the reclaim zone at 0.1505 (~0.6R risk). Targets step down toward the lows: 0.1357 (partial), 0.1345 and 0.1335 (capitulation low), with a 0.1290 extension if the breakdown resumes. This offers roughly 1.5R to 2.6R across the ladder. Conviction is moderate (0.6) — the trend is firmly down, but we are near a fresh capitulation low where bounces can be sharp and entry fills depend on a retrace into resistance. Position sized at 1.8%.

## Signal

```
/place MT
Coin: #DOGE/USDT
Leverage: -1
Direction: SHORT
Entry: 1) 0.1425 2) 0.1468
Target: 1) 0.1357/30% 2) 0.1345/25% 3) 0.1335/25% 4) 0.1290/20%
Trigger-BE-Target: 1
Moving-Stop-Loss: 0
SL: 0.1505
Amount: 1.8%
Confirmation: 0
Force Open: 0
Conviction: 0.6
```