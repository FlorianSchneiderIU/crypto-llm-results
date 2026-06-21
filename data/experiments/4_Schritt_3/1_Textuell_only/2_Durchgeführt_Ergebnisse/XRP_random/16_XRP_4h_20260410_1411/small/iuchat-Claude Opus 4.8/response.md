## Reasoning

Let me work through the XRP/USDT data on the 4h timeframe.

Current price: 1.34798

Trend structure (4h):

• SMA200 = 1.38071, price is below it → longer-term still slightly bearish/neutral.

• SMA50 = 1.32850, SMA25 = 1.34109. Price is above SMA25 and SMA50. So short/medium term trend has turned up.

• EMA stack: ema5 = 1.34370, ema12 = 1.34344, ema26 = 1.34009, ema50 = 1.33809. EMAs are stacked bullishly (ema5 > ema12 > ema26 > ema50). This confirms a short-term uptrend.

Recent price action:

• There was a sharp move up on 2026-04-07 20:00 candle (open 1.314, high 1.39626, close 1.37889) — huge volume spike (22.5M). This was a breakout impulse.

• Price topped around 1.38744 (high on 04-08 04:00), then pulled back to ~1.32674 low (04-09 00:00).

• Since then it has recovered to ~1.348-1.355 range. Recent highs: 1.36076 (04-09 16:00), 1.36077. Recent low pivot: 1.32603 (04-09 00:00), 1.33561 (04-10 04:00).

• Last candle 04-10 12:00: high 1.36077, close 1.34798. Price holding above the rising EMAs.

Momentum:

• MACD = 0.003346, signal = 0.004481, histogram = -0.001135. MACD is positive but histogram negative — momentum cooling after the pullback, but still above zero line. The histogram has been negative for several candles (slight bearish near-term) but MACD line remains above zero.

• RSI6 = 55.92, RSI12 = 53.72, RSI24 = 52.47. Neutral-to-slightly bullish, recovering from the dip. Not overbought.

• ATR14 = 0.0198 (~1.5% of price). Decent volatility.

Key levels:

• Resistance: 1.36077 (recent swing high), then 1.38744 (the impulse high), then SMA200 ~1.3807.

• Support: ~1.3356-1.3360 (recent pullback lows / where ema50 sits 1.3381), then 1.32603 (the 04-09 swing low), then SMA50 1.3285.

Setup assessment:
The structure is a bullish consolidation/flag after the strong 04-07 breakout. Price is making higher lows (1.32603 → 1.33561) and holding above the rising EMA cluster (1.338-1.344). This is a textbook trend-following long setup: buy the dip into the EMA support zone, target the recent highs and the impulse high.

Entry plan: Current price 1.34798 is right at ema5/ema12. A good entry is slightly below current price near the EMA cluster / where buyers stepped in. I'll set first entry near current price (1.3460) and a DCA lower into the support zone around 1.3360 (ema50 / recent higher-low area).

Stop loss: Below the structural higher low and SMA50. The 04-09 swing low was 1.32603. SMA50 is 1.3285. I'll place SL below at ~1.3245, which is below the swing low giving room beyond noise (about 1 ATR below the 1.3356 support). This invalidates the higher-low structure.

Targets:

• TP1: 1.3605 (recent swing high resistance) — take majority here as it's the nearest hurdle.

• TP2: 1.3740 (just below the impulse high 1.3874, conservative, also near SMA200 1.3807 zone start).

• TP3: 1.3870 (impulse high retest).

Let me check R:R from blended entry.
Average entry ≈ (1.3460 + 1.3360)/2 = 1.3410.
Risk to SL 1.3245 = 0.0165.
TP1 1.3605 reward = 0.0195 → ~1.18R
TP2 1.3740 reward = 0.0330 → ~2.0R
TP3 1.3870 reward = 0.0460 → ~2.8R

Reasonable. With weighting most on TP1/TP2 the expected R is solid. Winrate for a dip-buy in established short-term uptrend with no overbought condition is decent (~55-60%). Winrate*R favorable.

Conviction: Moderate. Bullish EMA stack and higher lows support the long, but MACD histogram negative and price still under SMA200 add caution. I'll set conviction 0.55.

Amount = 3% * 0.55 = 1.65%.

Leverage = -1 (per instructions).
Trigger-BE-Target: 1 (activate breakeven after TP1).

## Thought summary

XRP/USDT on the 4h is in a bullish short-term structure following the strong high-volume breakout impulse on 04-07 (the 22.5M-volume candle that ran from ~1.314 to ~1.396). After topping at 1.3874, price pulled back and is now building higher lows (1.3260 → 1.3356) while holding above a bullishly stacked EMA cluster (ema5 1.3437 > ema12 1.3434 > ema26 1.3401 > ema50 1.3381). Price trades above SMA25 (1.3411) and SMA50 (1.3285) but remains just under SMA200 (1.3807), so this is a continuation-of-rebound play within a larger neutral zone.

Momentum: RSI6/12/24 are in the neutral 52-56 zone — recovering, not overbought, leaving room to run. MACD is positive (0.0033) but histogram is mildly negative (-0.0011), i.e. near-term momentum is cooling during this flag — exactly the kind of dip you want to buy in a trend-following setup. ATR14 ≈ 0.0198 (~1.5%).

Strategy: trend-following dip buy. First entry near current price at the EMA cluster (1.3460), DCA lower into the higher-low/ema50 support around 1.3360. Stop below the 04-09 swing low (1.3260) and SMA50, at 1.3245, which invalidates the higher-low structure. Targets: recent swing high 1.3605 (TP1, nearest resistance — largest size), 1.3740 (TP2, approaching SMA200), and the impulse high retest 1.3870 (TP3). Blended R:R runs from ~1.2R at TP1 to ~2.8R at TP3.

Conviction is moderate (0.55): bullish EMA stack + higher lows favor longs, but the negative MACD histogram and price still beneath SMA200 warrant caution. Breakeven activates after TP1. Amount = 3% × 0.55 ≈ 1.65%.

## Signal

```
/place MT
Coin: #XRP/USDT
Leverage: -1
Direction: LONG
Entry: 1) 1.3460 2) 1.3360
Target: 1) 1.3605/50% 2) 1.3740/30% 3) 1.3870/20%
Trigger-BE-Target: 1
Moving-Stop-Loss: 0
SL: 1.3245
Amount: 1.65%
Confirmation: 0
Force Open: 0
Conviction: 0.55
```