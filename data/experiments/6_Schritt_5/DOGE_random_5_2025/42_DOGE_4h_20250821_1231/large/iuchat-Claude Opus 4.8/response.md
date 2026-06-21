## Reasoning

Let me work through the DOGE/USDT data using Smart Money Concepts.

Current price: 0.21549

Market structure (4h):
Looking at the broader picture (chart_full), DOGE topped out around 0.2875 on July 21, then entered a multi-week distribution/decline. From mid-August, we see a clear bearish structure: lower highs and lower lows. The swing high of 0.25585 (Aug 14) was followed by a sharp displacement down. Notable: Aug 14 had massive volume spikes (260M, 250M, 162M) on red candles — that's distribution/aggressive selling, bearish displacement. This took price from ~0.255 down to ~0.217 area.

Then a recovery bounce to 0.242 (Aug 17), which failed and rolled over again. Lower high at 0.24256 vs prior 0.25585. Then continued down to a low of 0.20767 (Aug 20). This is the swing low used in the Fib.

Recent action:
From the 0.20767 low (Aug 20 12:00), price bounced. We had a bullish marubozu on Aug 20 16:00, and a series of bullish spinning tops/dojis, recovering up to ~0.224 (Aug 21 00:00). But then it got rejected — "Strong resistance rejection at 0.22 (2.3% rejection)" on Aug 21 12:00. Price now back at 0.21549, falling again.

So the bounce off 0.20767 was sold into. The last few candles (Aug 21 08:00 close 0.21762, Aug 21 12:00 close 0.21549) are red, rolling back over. MACD histogram has been weakening (positive but fading), MACD still negative (-0.0022). RSI12 at ~41.9, declining. EMA structure: ema5 0.218 < ema12 0.218 < ema26 0.2205 < ema50 0.2232 — bearish stack, price below all.

Liquidity analysis:

• Below: the key liquidity is the low at 0.20767 (Aug 20) and 0.20810 (Aug 20 00:00). These are equal-ish lows — a liquidity pool sitting just under 0.2077. Below that the Fib 100% = 0.20767. This is obvious sell-side liquidity (resting stops below the swing low).

• Above: pivot highs at 0.22692 (Aug 18), 0.22234 (Aug 19), and the 0.22444 area. The 0.22 zone was just rejected. Above sits 0.226-0.227.

SMC interpretation:
The dominant structure is bearish. Price made a bounce into a discount-to-equilibrium zone, tagged the 0.22-0.224 supply / order-block region (bearish OB / FVG noted around 0.22692 on the chart, plus the 0.226920 ema26 confluence), and got rejected with a 2.3% rejection. This is a classic lower-high formation after liquidity grab. Price is now displacing back down.

Fib of the last swing (0.25585 high → 0.20767 low): current price 0.21549 is near the 78.6% retracement (0.21798) — actually just below it, in deep discount. Hmm. For a short, we'd ideally want premium. Price is in discount now.

But the bigger swing matters: the overall trend is down, and the bounce failed at the 0.22 supply. The sell-side liquidity at 0.20767 hasn't been swept yet — price is likely heading to take that low. That's the magnet/target.

So two options:

• Short continuation targeting the 0.20767 sweep. But we're already at 0.21549, only ~0.008 above the low — limited room, poor R:R for a fresh short here, and entering in discount is against SMC short rules.

• Long after the sell-side sweep of 0.20767 — wait for liquidity grab below the low then reversal. This aligns with "look for liquidity sweeps before entries." There's a bullish OB at 0.20767-0.21795 (Aug 20 12:00 bullish_order_block 0.207670-0.217950). Price is currently inside this OB.

Let me think about the best risk-adjusted setup.

The cleanest SMC trade: price is in a bearish trend but sitting on a demand zone (bullish OB 0.20767-0.21795) which is the origin of the recent bounce. The sell-side liquidity rests just below 0.20767. A high-probability play is to anticipate a sweep of that low into the deeper part of the order block / Fib 100%, then long the reversal targeting the premium liquidity above (0.226-0.236 FVG).

However, the immediate momentum is down and structure is bearish — buying into a falling knife without confirmation is risky. The instruction says signal must work without further confirmation.

Given conviction concerns: The bearish continuation short here has too little room (price already near the target low). The long requires a sweep that may or may not extend.

Let me reconsider the short more carefully. Actually if we want to short the trend continuation, a better entry is on a retrace UP into the supply/premium. The current price already rejected 0.22 and is falling. We could place a DCA-style short with entries at current and into the 0.219-0.224 retrace zone, targeting the 0.20767 low sweep and below. But target room is thin (0.21549 → 0.207 is only ~3.5%), and SL above 0.227 makes R:R about 1:0.6 — poor.

The better structured trade is the LONG off the demand zone with a sweep. Let me build it:

• Entry zone: deep discount / OB. Place primary entry near 0.2090 (inside OB, just above the swing low cluster) and a DCA at 0.2065 (just below the 0.20767 swing low, capturing the sweep of sell-side liquidity — the stop-hunt scenario).

• Actually wait — placing entries below current price for a long means we're buying the dip into the demand/sweep. Current price 0.21549 is falling toward 0.20767. Entries at 0.2095 and 0.2068 catch the move into liquidity.

• SL: beyond the invalidation — below the OB low and the sweep. If price closes below ~0.204, the demand is broken and bearish continuation is confirmed. Place SL at 0.2030 (below 0.20767 swing low and the round 0.205, beyond where stops would be hunted).

• Targets: equilibrium/premium liquidity. TP1 at 0.2178 (78.6% fib / back into OB top, quick reaction), TP2 0.2235 (the rejected 0.22 pivot zone), TP3 0.2268 (the bearish OB / pivot high liquidity 0.22692), TP4 0.2350 (the FVG / 0.235340 bullish OB base — deeper premium target).

R:R check for long: entry avg ~0.2082, SL 0.2030 → risk ~0.0052. TP2 0.2235 → reward ~0.0153 ≈ 2.9R. TP1 0.2178 ≈ 1.85R. Good R:R. This aligns with SMC: buy in discount after sell-side sweep of swing low, target premium liquidity.

Conviction: The trend is bearish which is a headwind for a long, but the setup is a counter-trend reversion off a strong demand zone after a liquidity sweep, with good R:R. Momentum is still down so this is somewhat anticipatory. I'll rate moderate conviction ~0.5. Amount = 3% * 0.5 = 1.5%.

This is a mean-reversion / liquidity-sweep long. Entries below market (limit orders catching the dip into demand and the sweep). I'll set Trigger-BE-Target = 1, Moving-Stop-Loss 0.

Let me finalize levels:

• Entry 1: 0.2098 (top of remaining OB / current dip)

• Entry 2: 0.2068 (sweep of 0.20767 swing-low liquidity)

• SL: 0.2029

• TP1: 0.2178 / 40%

• TP2: 0.2235 / 30%

• TP3: 0.2268 / 20%

• TP4: 0.2350 / 10%

## Thought summary

Bias and structure: On the 4h, DOGE is in a clear bearish regime since the 0.2875 top (July 21), printing lower highs and lower lows. The Aug 14 breakdown came on huge red volume spikes (260M/250M) — institutional distribution and bearish displacement from the 0.25585 swing high. The subsequent relief rally to 0.24256 was a lower high, and the latest bounce off 0.20767 was rejected hard at the 0.22 supply (noted 2.3% rejection on Aug 21 12:00). EMAs are stacked bearishly (price < ema5 < ema12 < ema26 < ema50), MACD still negative, RSI12 ~42 and rolling over. Short-term: bearish.

Why I'm not shorting here: the obvious sell-side liquidity (the swing-low cluster 0.20767 / 0.20810) sits only ~3-4% below current price, so a fresh short into discount offers poor R:R and would be shorting low in discount — against SMC rules.

The setup I want: price is sitting inside the bullish order block 0.20767-0.21795 (origin of the recent bounce), in deep discount (near the 78.6% fib 0.21798 of the 0.25585→0.20767 swing). The resting sell-side liquidity just under 0.20767 is a magnet. I anticipate a sweep/stop-hunt of that swing low into the demand zone, then a reversion up toward the premium liquidity that price left behind. This is a liquidity-sweep mean-reversion long.

Execution: I place limit longs into the dip — one in the OB at 0.2098 and a DCA at 0.2068 to capture the sweep below the 0.20767 swing low. Invalidation sits below the OB and the swept low; a clean break/close under ~0.204 confirms bearish continuation, so SL goes at 0.2029 (beyond obvious liquidity, not parked right at it). Targets ladder into opposing liquidity: 0.2178 (78.6% fib / OB top, first reaction), 0.2235 (the rejected 0.22 pivot zone), 0.2268 (bearish OB / pivot-high liquidity at 0.22692), and a runner to 0.2350 (FVG / bullish OB base). Average entry ~0.208 vs SL 0.2029 gives ~3R into TP2 — a favorable counter-trend reversion.

Conviction is moderate (0.5): the trade is counter to the prevailing 4h downtrend and is anticipatory (momentum still down), but it is anchored to a strong demand zone, a liquidity sweep, deep discount pricing, and clean premium targets with good R:R. Amount sized at 3% × 0.5 = 1.5%.

## Signal

/place MT
Coin: #DOGE/USDT
Leverage: -1
Direction: LONG
Entry: 1) 0.2098 2) 0.2068
Target: 1) 0.2178/40% 2) 0.2235/30% 3) 0.2268/20% 4) 0.2350/10%
Trigger-BE-Target: 1
Moving-Stop-Loss: 0
SL: 0.2029
Amount: 1.5%
Confirmation: 0
Force Open: 0
Conviction: 0.5