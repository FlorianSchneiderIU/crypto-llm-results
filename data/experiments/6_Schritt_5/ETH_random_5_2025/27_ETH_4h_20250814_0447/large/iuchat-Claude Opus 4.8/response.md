## Reasoning

Let me work through the ETH/USDT 4h data using SMC framework.

Current price: 4748.23, just below the all-time swing high of 4789.91 (made 2025-08-14 04:00 / wick high). The latest candle is 4774.97 open / 4789.91 high / 4717.41 low / 4748.23 close — a candle that wicked up to a new high then closed lower. RSI6 dropped from 83.8 to 75.0, RSI12 from 78.6 to 74.9. MACD histogram is declining (20.4 → 15.1) though MACD still rising. This is early sign of momentum exhaustion at the highs, but not yet a structure break.

Macro structure (full chart): Strong, persistent uptrend from ~2474 (early July) to 4789. Series of higher highs and higher lows. Bullish market structure intact on HTF. The recent leg from the 4166 pivot low (Aug 11) accelerated sharply: 4166 → 4789 with the Aug 12 resistance break at 4332 (3.2% close break on big volume). This is genuine displacement, a real breakout, not a liquidity grab.

Where is liquidity?

• Buy-side liquidity: above 4789.91 (the swing high / ATH area). Price just tapped it. Equal-ish highs around 4783-4789 (Aug 13-14). This is the obvious draw on liquidity above.

• Sell-side liquidity: below recent swing lows. Nearest pivot lows: 4258.17 (Aug 12), 4188.33 (Aug 11), 4166.48 (Aug 11). Below the consolidation 4166-4366 there's a pool.

Premium/Discount: Fib of swing 3564.2 → 4789.91. Current 4748 is in deep premium (above 23.6% retr = 4500). Longing here in premium against an untested high is risky unless clear breakout continuation. The market just touched the high and is hesitating. Shorting an established strong uptrend is also dangerous.

Order blocks / FVG (demand below):

• Bullish OB 4186.28-4342.33 (Aug 11) — this is the launch base of the latest impulse.

• The chart shows an FVG/imbalance zone around 4350-4500 (green box on chart near 4332-4500) and another near 4040-4190.

• The 23.6% fib (4500.64) aligns with the FVG and the supply/demand flip zone.

Trade logic: The cleanest SMC play is a pullback long (buy the dip in a strong uptrend) rather than chasing into premium at the high or fading the trend. After tapping buy-side liquidity at 4789, I expect a retracement into the imbalance/discount of the recent leg before continuation toward and beyond the high.

Good entry zones on retracement:

• 4500 area: 23.6% fib + FVG top + prior consolidation resistance now support (the 4366/4500 zone). This is a logical mitigation point.

• 4342-4366 area: old resistance break level (4332 break), top of bullish OB, deeper discount of the current leg. Strong demand.

So a DCA long: entry 1 around 4505 (FVG / 23.6 fib retest), entry 2 around 4360 (OB top / breakout retest). This keeps entries in discount relative to the recent impulse while structure remains bullish.

Stop loss: Below the bullish OB and the Aug 11/12 swing lows (4258, 4188, 4166). Invalidation if price closes back into and below the OB. Place SL below 4166 pivot low — say 4120, beyond the OB low (4186.28) and the swing low cluster, not right at obvious liquidity. ATR14 ~93. 4120 sits below the structure.

Targets:

• TP1: 4700 (back toward the highs / pre-high liquidity)

• TP2: 4789 (the swing high / buy-side liquidity)

• TP3: 4900 (extension above ATH into fresh liquidity, measured continuation)

R:R: Entry avg ~4432. SL 4120 = ~312 risk. TP1 4700 = +268 (~0.86R), TP2 4789 = +357 (~1.14R), TP3 4900 = +468 (~1.5R). Modest R because we're buying high in an extended trend. But winrate is favorable given strong trend + buying discount.

Conviction: Trend is strongly bullish (good for long), but price is extended in premium and showing first momentum stall at the high; the long depends on getting a pullback fill that may not come if it breaks out directly. Medium conviction ~0.55. Amount = 3% * 0.55 ≈ 1.65%.

Direction: LONG via pullback. This avoids chasing and avoids fighting the trend. I'll set Trigger-BE-Target at 1 to protect after first target.

## Thought summary

ETH/USDT 4h is in a clean, mature bullish trend: higher highs and higher lows from ~2474 to the 4789.91 swing high, with the Aug 12 resistance break at 4332 (3.2% close break on a 2.5x volume spike) confirming real displacement rather than a liquidity grab. OBV is making new highs alongside price — institutional flow is supportive of continuation.

However, the most recent 4h candle just swept buy-side liquidity at 4789.91 (new ATH) and closed back lower at 4748, with RSI6 rolling over from 83.8 to 75.0 and the MACD histogram contracting (20.4 → 15.1). That is a first sign of short-term exhaustion at the high. Combined with the fact that price sits in deep premium (well above the 23.6% fib at 4500.64 of the 3564→4789 leg), chasing long up here or shorting an intact uptrend are both poor-quality entries.

The high-probability SMC play is therefore a pullback long (buy discount of the latest impulse, sell into the buy-side liquidity above). I want price to retrace into imbalance/demand before continuation:

• Entry 1 at ~4505: confluence of the 23.6% fib (4500.64), the lower-timeframe FVG, and the old 4366/4500 resistance-turned-support shelf.

• Entry 2 at ~4360: the Aug 12 breakout level (4332) retest and the top of the bullish order block (4186-4342), a deeper discount fill.

Invalidation sits below the bullish order block and the Aug 11/12 swing-low cluster (4258 / 4188 / 4166). I place the stop at 4120 — beyond the OB low and the swept-low liquidity, so it isn't parked directly on obvious stops (ATR14 ≈ 93 gives room).

Targets are stacked at opposing/continuation liquidity: TP1 4700 (return to the highs), TP2 4789 (the swing-high buy-side liquidity), TP3 4900 (extension into fresh liquidity above the ATH). This is bullish on the HTF, neutral-to-cautious on the immediate timeframe given the stall at the high, hence medium conviction and a reduced size. Breakeven activates after TP1.

## Signal

```
/place MT
Coin: #ETH/USDT
Leverage: -1
Direction: LONG
Entry: 1) 4505 2) 4360
Target: 1) 4700/40% 2) 4789/35% 3) 4900/25%
Trigger-BE-Target: 1
Moving-Stop-Loss: 0
SL: 4120
Amount: 1.65%
Confirmation: 0
Force Open: 0
Conviction: 0.55
```