## Reasoning

Let me work through the data systematically.

Current price: 88163.0 — this is the close of the last 4h candle (2025-12-14 20:00), which is also a strong red candle (open 88644.3, high 88813.7, low 87539.4, close 88163.0). Price is at the lows of the recent range.

Big picture (full chart): BTC topped near 107.5k around Nov 11, then sold off hard down to ~80.6k around Nov 21-23. Since then it has been chopping in a wide range roughly 85k-95k. So macro structure is bearish/recovery-range. The 200 SMA is ~91,298 and price is well below it. EMA50 (90,518), EMA26 (90,226), EMA12 (89,613) all above price — bearish stacking on the 4h.

Recent structure (last few days): From Dec 9-10 there was a rally to swing high 94,586.1 (Dec 9 16:00). Since then price has been making lower highs: 94,586 → 93,558 → 92,747 → 92,654 → 90,665 → and now breaking down. This is a clear sequence of lower highs = bearish market structure on 4h.

Most recent action: Price has been grinding down from ~92,650 (Dec 12) through a series of small-bodied candles (dojis/spinning tops Dec 13) and then accelerated down Dec 14 with three strong red candles (89,363 → 89,023 → 88,644 → 88,163). The final candle swept the swing low at 87,539.4 (the Fib 100% low) intrabar (low 87,539.4) and closed at 88,163. So we have a fresh liquidity sweep of the prior swing low.

Liquidity map:

• Below: the 87,539 low was just swept. Next liquidity below is the Nov 30 area lows ~85,615 / 85,276 and deeper the 83,827 / 80,646 region.

• Above: equal-ish highs / resistance at 89,485-89,749 (recent pivot lows now resistance), then 90,463-90,641 (pivot highs), then 91,935 (strong resistance rejection Dec 12), then the bigger 92,654 / 94,586.

Momentum: MACD deeply negative and expanding (-613 macd, -381 signal, histogram -232 and growing more negative). RSI6 = 10.9 (extremely oversold), RSI12 = 28.1, RSI24 = 39.7. ATR14 ~977. So momentum is strongly bearish but very stretched short-term (RSI6 at 10.9 is extreme).

Order blocks / FVG:

• bearish_order_block 88,672.4-90,328.7 (to Dec 14 12:00) — this is the supply zone directly overhead, the origin of the latest leg down.

• bullish_order_block 89,749.8-90,463.8 — also overhead, broken.

• bearish_order_block 88,088.9-92,258.1 (older).

The decision — long vs short:

The dominant 4h structure is clearly bearish: lower highs, price below all EMAs/SMAs, MACD expanding down, strong displacement to the downside. SMC logic says price moves liquidity-to-liquidity; the swing low at 87,539 was just swept but the close is barely below it (88,163), and momentum continuation argues for a move toward the next downside liquidity at ~85,600-85,200.

However, two considerations against an immediate short-at-market:

• RSI6 at 10.9 is extremely oversold; entering a market short right at the low of a strong red candle is poor R:R (chasing).

• SMC prefers shorting in premium. Current price (88,163) is in deep discount of the recent 94,586/87,539 range (well below 50% = 91,062). Shorting deep in discount is exactly what the framework warns against unless clear breakdown continuation.

So the higher-probability SMC approach: wait for a retracement back up into the imbalance / bearish order block (premium of the micro-range) to short. The bearish OB at 88,672-90,328 and the broken structure at 89,485-89,749 offer ideal short entries in premium, with stop above the OB/structure, targeting the downside liquidity below the swept low.

This gives a much cleaner R:R: short on a pullback into 88,700-89,750 supply, stop above ~90,700 (above the bearish OB high and recent pivot highs / EMA cluster), targets at 87,539 (retest of swept low), then 85,600 and 85,250 (next liquidity pool from Nov 30 lows).

Let me set entries:

• Entry 1: 88,650 (bottom of bearish OB, near where price might bounce first — close to current price, conservative first touch)

• Entry 2: 89,500 (into the broken pivot-low structure / mid OB)

• Entry 3: 90,300 (top of bearish OB, premium, best short location)

This DCA ladder scales into premium. Average around ~89,480.

Stop loss: above the bearish OB high 90,328.7 and above EMA50 (90,518) and recent pivot high 90,641. Place SL at 90,950 — beyond the OB and the 90,641 pivot high, giving room past obvious liquidity. This invalidates the bearish OB and the lower-high structure.

Targets:

• TP1: 87,600 (just above the swept low 87,539 — first liquidity target / retest)

• TP2: 86,350 (into older bullish OB top / round area between sweeps)

• TP3: 85,300 (Nov 30 lows liquidity pool ~85,276/85,615)

• TP4: 84,000 (extension toward 83,827 deeper liquidity)

R:R check from average entry ~89,480, SL 90,950 → risk ~1,470. TP1 87,600 = 1,880 reward (1.3R), TP3 85,300 = 4,180 (2.8R), TP4 84,000 = 5,480 (3.7R). Solid.

Conviction: Structure is clearly bearish (LH sequence, below all MAs, MACD expanding, fresh low sweep with continuation close). The main risk is the extreme short-term oversold RSI6 (10.9) which could produce a sharp relief bounce — but that's exactly why we use a pullback DCA ladder rather than market entry, and the relief bounce gives us the entries. Overall conviction ~0.65. The framework wants premium shorts and structure alignment, which we have, but shorting into discounted continuation carries some bounce risk. Conviction 0.65.

Amount = 3% * 0.65 = 1.95% ≈ 1.95%.

Targets percentages: weight toward TP1/TP2 since first touch most likely given oversold conditions. TP1 30%, TP2 30%, TP3 25%, TP4 15%.

Trigger-BE-Target: 1 (after TP1 move to BE, since bounce risk is real).

## Thought summary

BTC/USDT 4h is in a clean bearish structure. Off the Dec 9 swing high at 94,586 price has printed a sequence of lower highs (93,558 → 92,654 → 90,665) and now trades below all key MAs (EMA12 89,613 / EMA26 90,226 / EMA50 90,518 / SMA200 91,298) — full bearish stacking. MACD is deeply negative and expanding (hist -232 and widening), confirming downside momentum.

The last three 4h candles (Dec 14) are strong red displacement closes, and the final candle swept the prior swing low / Fib 100% at 87,539 intrabar before closing at 88,163. That is a fresh raid of obvious sell-side liquidity with a bearish continuation close — bearish for the 4h timeframe and pointing toward the next liquidity pool below (Nov 30 lows around 85,600/85,250).

The one caveat: RSI6 = 10.9 is extremely oversold and price is now in deep discount of the recent range, so chasing a market short at the lows is poor R:R and risks a relief bounce. SMC logic prefers shorting in premium into supply. Therefore I want to fade a pullback into the overhead bearish order block (88,672-90,328) and the broken pivot-low structure (89,485-89,749), which sit in premium of the micro-range.

Plan: short DCA ladder at 88,650 / 89,500 / 90,300 (scaling into the bearish OB). Invalidation is a reclaim above the OB high and EMA50/pivot high cluster, so SL goes at 90,950 (beyond 90,641 pivot high and OB top, away from the obvious liquidity). Targets are liquidity-based: 87,600 (retest of the swept low), 86,350 (older bullish OB), 85,300 (Nov 30 sell-side liquidity), and 84,000 (deeper extension toward 83,827). BE activated after TP1 given bounce risk. Conviction 0.65 → amount ~1.95%.

## Signal

```
/place MT
Coin: #BTC/USDT
Leverage: -1
Direction: SHORT
Entry: 1) 88650 2) 89500 3) 90300
Target: 1) 87600/30% 2) 86350/30% 3) 85300/25% 4) 84000/15%
Trigger-BE-Target: 1
Moving-Stop-Loss: 0
SL: 90950
Amount: 1.95%
Confirmation: 0
Force Open: 0
Conviction: 0.65
```