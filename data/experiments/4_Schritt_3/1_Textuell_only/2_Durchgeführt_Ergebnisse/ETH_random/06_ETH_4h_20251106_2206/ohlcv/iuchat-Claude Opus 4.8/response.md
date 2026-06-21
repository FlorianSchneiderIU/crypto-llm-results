## Reasoning

Let me analyze the ETH/USDT 4h data carefully.

Price action overview:

• The data starts around 2025-10-29 with ETH near 3900-4000.

• Over the period there is a clear downtrend: 3900 → 3800 → 3700 → and then a sharp capitulation on 2025-11-04.

• The big move: 2025-11-04 16:00 candle opened 3507, dropped to 3226 (low), closed 3231. Then 20:00 candle dropped further to 3056.74 low (the capitulation wick) but closed back up at 3286.81. That's a massive lower wick — a clear flush/liquidation low at 3056.74.

• After that low, price recovered: 3334, 3331, 3322, then rallied to 3399, 3479 high (2025-11-05 16:00), close 3455. That's a strong bounce.

• Then it faded again: 3424, 3432, 3380, 3399, then dropped to 3278 low (2025-11-06 12:00), bounced to 3352, and the last candle closed at 3315.08 (current price).

Key levels:

• Capitulation low: 3056.74 (major support, liquidation wick).

• Local swing low after bounce: 3245.81 (2025-11-06 16:00 low) and 3278.33 (12:00 low). Cluster around 3245-3278.

• Recent rally high: 3480.90 (2025-11-05 20:00) / 3479.38. Strong resistance around 3455-3480.

• Above that: 3589 (2025-11-03 close), then 3631, then 3700+.

• Current price 3315 sits in the middle of the 3245-3480 range.

Trend assessment:

• 4h macro trend is clearly bearish (lower highs, lower lows from 3900 down to 3056).

• However, since the 3056 capitulation, we have a higher low structure forming: low 3056 → bounce → pullback low 3245 (higher than 3056). This is a potential short-term bottoming / range.

• The market is now consolidating between ~3245 support and ~3480 resistance.

Volume:

• Huge volume on the capitulation candles (97k, 94k, 76k) — classic selling climax. The 3056 wick with high volume and a recovery close suggests a local capitulation bottom.

• Subsequent bounce volume was decent. The pullback to 3278/3245 came on moderate volume (62k, 65k).

Setup decision:
We're at 3315, mid-range. Two options:

• Long from support retest near 3245-3280 targeting range high 3455-3480.

• Short from resistance.

Given the capitulation low and higher-low structure, I lean to a mean-reversion / range long. The macro is bearish, so I won't be over-aggressive. The cleanest long setup is buying the dip toward the 3245-3280 support cluster with stop below the 3056 capitulation low area (or below a swing structure). But stop below 3056 would be a huge range and bad R.

Better: Tighten. The most recent swing low is 3245.81. If I place entries near current/slightly below (3300, 3250) and stop below 3245 swing (say 3210), targeting range high. Let me think about R.

Actually current price 3315 is just above the 3278/3245 support. A long entry:

• Entry 1: 3300 (just below current, near support retest)

• Entry 2 (DCA): 3250 (at swing low support)

• SL: 3205 (below 3245 swing low with buffer)

• Targets: 3400 (T1, prior resistance/round), 3455 (T2, rally high), 3480 (T3, range top)

Let me compute R from avg entry ~3275, SL 3205 = risk 70 points. T1 3400 = +125 (1.8R), T2 3455 = +180 (2.6R), T3 3480 = +205 (2.9R). Good R.

But there's risk price keeps falling (macro bearish). The higher-low structure and capitulation give a reasonable edge. Conviction moderate: ~0.5. With macro bearish backdrop, I'll keep conviction at 0.5, amount = 3% * 0.5 = 1.5%.

Let me reconsider entries given price is 3315 now. If I want a retest, 3300 and 3250 are good. Entry 1 at 3300 is fine (limit just below market). SL at 3205 gives buffer below the 3245.81 swing low.

Let me verify the swing low: 2025-11-06 16:00 low = 3245.81. Yes. SL 3205 is ~40 points below, reasonable buffer.

Targets weighting: T1 3400 take 50%, T2 3455 30%, T3 3480 20%. Trigger BE after T1.

This is a range/mean-reversion long with defined risk. R is favorable, winrate moderate because we're buying into support after a capitulation with higher-low structure. I'll go with it.

## Thought summary

On the 4h, ETH has been in a clear macro downtrend from ~3950 down to a capitulation low at 3056.74 (2025-11-04 20:00), printed on the highest volume of the dataset (94–97k) with a large lower wick and a recovery close — a textbook selling climax / liquidation flush. Since then, structure has shifted to a higher low: price bounced to 3480.90 (2025-11-05 rally high), then pulled back to 3245.81 (2025-11-06) — a higher low versus 3056. We are now consolidating in a 3245–3480 range, with current price at 3315 sitting mid-range.

Read: macro bias is still bearish, but short-term the capitulation + higher-low structure favors a mean-reversion range long off the 3245–3300 support cluster toward the range top. I want to buy the support retest, not chase. Volume on the pullback (62–65k) is lighter than the capitulation, supporting a bounce thesis.

Plan: Range long. Entry 1 at 3300 (just below market, support retest), DCA at 3250 (at the 3245 swing-low support). Stop at 3205, below the 3245.81 swing low with buffer — invalidates the higher-low structure if broken. Targets: 3400 (prior intraday resistance / round level), 3455 (rally close zone), 3480 (range top / 3479-3480 high). From average entry ~3275, this gives roughly 1.8R to 2.9R — favorable. Breakeven activated after T1.

Because macro remains bearish and this is a counter-trend range play, conviction is moderate at 0.5, so amount = 3% * 0.5 = 1.5%.

## Signal

```
/place MT
Coin: #ETH/USDT
Leverage: -1
Direction: LONG
Entry: 1) 3300 2) 3250
Target: 1) 3400/50% 2) 3455/30% 3) 3480/20%
Trigger-BE-Target: 1
Moving-Stop-Loss: 0
SL: 3205
Amount: 1.5%
Confirmation: 0
Force Open: 0
Conviction: 0.5
```