## Reasoning

Let me work through the DOGE/USDT 4h data.

Current price: 0.14518

Trend context:

• SMA200 (4h) is around 0.1543 and declining steadily — long-term downtrend still intact. Price is below SMA200, so the macro picture on 4h is bearish/recovering.

• SMA50 ~0.14428, SMA25 ~0.14258. Price (0.14518) is above both SMA25 and SMA50 — short-term momentum turned up.

• EMA ordering: ema5 0.14603 > ema12 0.14514 > ema26 0.14405 > ema50 0.14421. The fast EMAs are above slow — bullish short-term stacking, though price has pulled back slightly under ema5.

Recent price action:

• Big bottoming around 0.1348-0.1383 (Dec 5-9).

• Strong impulsive rally Dec 9: from ~0.1408 to high 0.15316 (Dec 9 16:00 candle, huge volume 30.5M). That's a clear bullish breakout.

• Since the 0.15316 high, price retraced: 0.14797 → 0.14741 → 0.14668 → 0.14590 → 0.14518. This is a controlled pullback of the impulse leg.

Fibonacci of the impulse leg (0.1348 swing low to 0.15316 swing high):

• Range = 0.01836

• 0.382 retr = 0.15316 - 0.00701 = 0.14615

• 0.5 retr = 0.14398

• 0.618 retr = 0.14181
Current price 0.14518 is between 0.382 and 0.5 — a healthy pullback zone for trend continuation.

Momentum:

• MACD on 4h: histogram peaked at +0.00105 (Dec 9 20:00) and is now declining (0.000988 → 0.000851 → 0.000668 → 0.000467). MACD line still positive (0.001096) and above signal. So momentum is bullish but cooling — consistent with a pullback, not a reversal yet.

• RSI6 dropped from 84.9 to 49.3 — RSI reset from overbought to neutral, healthy for continuation. RSI12 53.3, RSI24 51.6 — neutral-bullish.

ATR14 ~0.00303. This is my volatility unit for stops.

Structure / S-R:

• Support: 0.1450 area (current), then 0.1440 (SMA50/ema26 cluster ~0.1440), then 0.1418 (0.618 fib), then 0.1408 breakout base.

• Resistance: 0.1500 round number, then 0.15316 swing high, then SMA200 0.1543.

Strategy decision:
The setup is a pullback in an emerging short-term uptrend after a strong high-volume breakout. I favor a LONG (trend-following pullback / mean-reversion to demand). The key question is whether the macro downtrend (price below declining SMA200) caps upside. Yes — SMA200 at 0.1543 is a strong resistance, so my targets should be conservative and front-loaded below/around that zone.

Entry plan:

• Entry 1 near current 0.1450 (0.382-0.5 fib zone, riding ema12/SMA support).

• DCA entry deeper at ~0.1440 (ema26/SMA50 cluster) and ~0.1421 (near 0.618 fib + structure).

Stop loss:

• Invalidation is below the 0.618 fib (0.1418) and the breakout base. Below ~0.1408 the bullish thesis breaks. I'll set SL around 0.1400, just under the 0.1408 base and giving ATR buffer from the deepest DCA. 0.1421 deepest entry - SL 0.1400 = 0.0021, but from blended/first entry there's room. Let me set SL = 0.1399.

Targets:

• TP1: 0.1500 (round number / prior consolidation) — take majority here given macro resistance overhead.

• TP2: 0.1531 (swing high).

• TP3: 0.1543 (SMA200) — final stretch target, smaller size.

Risk/reward from entry1 0.1450, SL 0.1399 (risk 0.0051):

• TP1 0.1500 = +0.0050 (~1R)

• TP2 0.1531 = +0.0081 (~1.6R)

• TP3 0.1543 = +0.0093 (~1.8R)
With DCA improving avg entry, R improves. Winrate on pullback-continuation in a fresh impulse with RSI reset is decent. This is a reasonable Winrate*R setup.

Conviction: moderate — bullish short-term but capped by macro SMA200 downtrend and cooling MACD histogram. I'll set conviction 0.55. Amount = 3% * 0.55 = 1.65%.

BE trigger after TP1 (target 1) since macro resistance makes locking gains prudent.

## Thought summary

DOGE/USDT 4h shows an emerging short-term uptrend inside a still-intact macro downtrend. The Dec 9 candle produced a strong high-volume impulse (0.1408 → 0.15316, ~30M volume), breaking above SMA25/SMA50 and flipping the EMA stack bullish (ema5>ema12>ema26). Price is now in a controlled pullback to the 0.382–0.5 fib zone (0.14615 / 0.14398) of that impulse, currently 0.14518, sitting on ema12 with SMA50/ema26 support just below at ~0.1440.

Momentum is bullish but cooling: MACD line still positive and above signal, but the histogram is shrinking from its peak — typical of a pullback rather than a reversal. RSI6 reset from 84.9 overbought to neutral 49, giving room for continuation. This favors a trend-following long off the demand zone.

The main headwind is the macro: price remains below a declining SMA200 (~0.1543), which is a hard resistance, so I keep targets conservative and front-loaded. Entries are scaled into the fib pullback (0.1450 / 0.1440 / 0.1421). Invalidation is a loss of the 0.618 fib (0.1418) and the breakout base (0.1408), so SL sits at 0.1399.

Targets: TP1 0.1500 (round number, prior consolidation) takes the bulk; TP2 0.1531 (swing high); TP3 0.1543 (SMA200) for a runner. Breakeven activates after TP1 given the overhead resistance. Conviction is moderate (0.55) — bullish micro structure but capped by the macro downtrend and fading histogram — so amount is 1.65%.

## Signal

```
/place MT
Coin: #DOGE/USDT
Leverage: -1
Direction: LONG
Entry: 1) 0.14518 2) 0.14400 3) 0.14210
Target: 1) 0.15000/60% 2) 0.15310/25% 3) 0.15430/15%
Trigger-BE-Target: 1
Moving-Stop-Loss: 0
SL: 0.13990
Amount: 1.65%
Confirmation: 0
Force Open: 0
Conviction: 0.55
```