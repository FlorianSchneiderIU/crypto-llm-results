## Reasoning

Let me work through the XRP/USDT data carefully.

Current price: 1.34798

Trend structure (4h):

• SMA200 = 1.3807 (price is below the 200 SMA → still in a longer-term downtrend/below major resistance)

• SMA50 = 1.3285, SMA25 = 1.3411 → price (1.348) is above both SMA25 and SMA50. Short/medium-term trend has turned up.

• EMA50 = 1.3381, EMA26 = 1.3401, EMA12 = 1.3434, EMA5 = 1.3437 → EMAs are stacked bullishly in the short term (5>12>26>50), price above all of them. Bullish short-term structure.

Recent price action:

• There was a big bullish spike on 2026-04-07 20:00 (low 1.3136 → high 1.3963, close 1.3789) on huge volume (22.5M). That's a strong impulse move.

• Then a pullback / consolidation. Price made a high around 1.3897 (04-08 04:00) and has been ranging/pulling back since, dipping to ~1.322 (04-09 12:00 low) and recovering.

• Last few candles: 1.3410, 1.3365, 1.3416, 1.3480 — recovering from the 1.336 area, now pressing up.

• Recent swing high cluster: 1.3897 / 1.396 (major), and intermediate ~1.3697 (04-09 20:00 high), ~1.3608 (04-09 16:00 high).

• Recent swing lows: 1.322 (04-09 12:00), 1.326 (04-09 00:00), ~1.335 (04-10 04:00).

Momentum:

• MACD = 0.00335, signal = 0.00448, histogram = -0.00114 (negative but flattening/contracting after the pullback). MACD still positive overall.

• RSI6 = 55.9, RSI12 = 53.7, RSI24 = 52.5 → neutral-to-slightly-bullish, recovering off lows. Not overbought, room to run.

• ATR14 ≈ 0.0198 (~1.5% of price). Decent volatility.

Support/resistance levels:

• Immediate support: 1.3360 (recent low cluster), then 1.322 (swing low), then 1.3136/1.30 region.

• Resistance: 1.3608, then 1.3697, then the big 1.389/1.396 high.

• Current price 1.348 sitting mid-range between 1.336 support and 1.360 resistance.

Strategy choice:
The short-term structure is bullish: EMAs stacked up, price above SMA25/50, RSI recovering, MACD still positive. The pullback from 1.396 to 1.322 found support and price is recovering. This looks like a bull-flag / continuation setup within the impulse from the 04-07 spike. However price is below SMA200 (1.3807), which is the key overhead resistance — so upside likely capped near 1.38-1.39.

A trend-following long makes sense: buy a shallow pullback toward EMA12/26 (~1.340-1.343) with a DCA lower near the 1.336 support / structure. Targets at 1.360, 1.369, and the 1.389 region (just under SMA200). Stop below the 1.322 swing low.

Entry plan:

• Entry 1: 1.3430 (near EMA12/EMA26 / shallow pullback)

• Entry 2 (DCA): 1.3365 (recent low cluster support)

Targets:

• TP1: 1.3605 (resistance) — take a good chunk

• TP2: 1.3695 (next swing high)

• TP3: 1.3880 (just below SMA200 / major high)

Stop loss: below 1.322 swing low. Use ~1.3175 (below the 1.322 low and below the 1.3136 impulse low base, with ATR buffer).

Let me check the R:R. Average entry roughly (1.343+1.3365)/2 = 1.33975. SL 1.3175 → risk ≈ 0.0223.

• TP1 1.3605 → reward ≈ 0.0208 (~0.93R)

• TP2 1.3695 → ~0.0298 (~1.34R)

• TP3 1.3880 → ~0.0483 (~2.16R)

Weighted: if 50% at TP1, 30% at TP2, 20% at TP3: 0.50.93 + 0.31.34 + 0.2*2.16 = 0.465+0.402+0.432 = 1.30R blended. With BE moving after TP1, that's a solid setup. Winrate decent given bullish short-term structure.

Conviction: Moderate. Bullish short-term but capped by SMA200 overhead and MACD histogram slightly negative. I'd put conviction at ~0.55. Amount = 3% * 0.55 ≈ 1.65%.

Trigger-BE-Target: 1 (move to BE after TP1, since TP1 is below 1R and reduces risk on the harder push to SMA200).

Direction: LONG.

## Thought summary

XRP/USDT, 4h. Short-term structure is constructive: EMAs are stacked bullishly (EMA5 1.3437 > EMA12 1.3434 > EMA26 1.3401 > EMA50 1.3381) and price (1.348) trades above SMA25 (1.3411) and SMA50 (1.3285). The strong impulse candle on 04-07 20:00 (low 1.3136 → close 1.3789 on 22.5M volume) kicked off a leg up to 1.396; since then price has pulled back into a flag and is recovering off the 1.336/1.322 support zone. RSI6/12/24 (56/54/52) are neutral and turning up with room to run — not overbought. This is a bullish continuation read for the lower timeframe.

The main caveat is the SMA200 at 1.3807 sitting overhead — price is still below this major resistance, so I treat the 1.38–1.39 area as the upside cap. MACD is still positive but the histogram is mildly negative (-0.0011), so momentum is consolidating rather than accelerating, which keeps conviction moderate.

Plan: trend-following long buying a shallow pullback into the EMA12/26 cluster (1.3430) with a DCA at the 1.3365 support cluster. Targets are the 1.3605 resistance, the 1.3695 swing high, and 1.3880 just under the SMA200. Stop sits at 1.3175, below both the 1.322 swing low and the 1.3136 impulse base, giving a blended R of roughly 1.3 with BE activated after TP1. Conviction ~0.55, sizing 1.65%.

## Signal

```
/place MT
Coin: #XRP/USDT
Leverage: -1
Direction: LONG
Entry: 1) 1.3430 2) 1.3365
Target: 1) 1.3605/50% 2) 1.3695/30% 3) 1.3880/20%
Trigger-BE-Target: 1
Moving-Stop-Loss: 0
SL: 1.3175
Amount: 1.65%
Confirmation: 0
Force Open: 0
Conviction: 0.55
```