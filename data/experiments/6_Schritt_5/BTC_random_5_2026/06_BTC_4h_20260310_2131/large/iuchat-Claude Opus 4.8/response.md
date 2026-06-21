## Reasoning

Let me work through the BTC/USDT 4h data with an SMC lens.

Current price: 69958.4 (last close 69958.4 on 2026-03-10 20:00).

Macro / wider context (chart_full): Big picture shows BTC dropped from ~85k-90k in early Feb down to ~60k low (Feb 5 wick to 60000), then consolidated/ranged roughly 64k-74k through Feb-Mar. We are in a large range. Currently price sits mid-range around 70k. The 200 SMA on the 4h is ~67992, price above it. SMA50 ~69220, SMA25 ~68290. Price above all of these = short-term bullish bias structurally.

Recent swing structure (last ~10 days):

• Strong rally Mar 4: from ~67400 to 74053.9 (swing high Mar 4 16:00). That's the local high / major liquidity high.

• Then sold off Mar 5-8 down to 65625.3 (Mar 8 20:00 pivot low) — this is the swing low, a liquidity sweep low.

• From 65625.3, strong recovery Mar 9-10 back up to 70576.5 (Mar 10 00:00 pivot high).

• Then rejected at ~70973 resistance (Strong resistance rejection at 70973.60 on Mar 10 16:00, 1.3% rejection), pulled back to 69958.

Fibonacci (swing 74053.9 high → 65625.3 low):

• 50% = 69839.6

• 61.8% = 68845

• 38.2% = 70834

• 23.6% = 72064
Current price 69958 is right around the 50% retrace — equilibrium. So we're at equilibrium of the down-leg, slightly into premium of the recent up-leg.

Recent up-leg (65625.3 → 70576.5): range = 4951.

• 50% = 68100

• 61.8% discount = 67516

• 38.2% = 68685
Current 69958 is in premium (above 68100 mid) of the up-leg. So for a long, ideally I'd want a discount pullback toward 68100-68700.

Market structure read:

• Bullish CHoCH after sweep of 65625.3 (which itself swept below earlier pivot low 66535.7). Price made higher high 70576.5 vs prior lower high region, broke structure up Mar 9-10. This is a bullish BOS/CHoCH.

• Now retracing. Rejection at 70973 = resistance / liquidity above. The 70576.5 pivot high and 70973 zone is near-term supply.

Order blocks / FVG:

• bullish_order_block 69202.7-71765.9 (Mar 10 12:00) — this is the current candle's range, not useful as demand below.

• bullish_order_block 67467.7-73467.3 (Mar 4 12:00) — huge displacement candle OB, demand zone lower.

• There's a FVG noted on chart around 68500-70150 region (the down-move imbalance) and lower FVG ~68997 area.

• On the up-move Mar 9-10 there should be an FVG. Looking at candles: Mar 10 00:00 (low 68394, high 70576) then Mar 10 04:00 (low 69424). FVG between Mar 9 20:00 high (69141.7) and Mar 10 04:00 low (69424.4) — small imbalance ~69141-69424. Also Mar 10 08:00 low 70372 vs Mar 10 00:00 high 70576 — gap-ish.

Momentum/indicators:

• MACD: histogram positive again (333.7), MACD line 466 above signal 132 — bullish crossover happened Mar 10. Bullish.

• RSI12 = 57, RSI6 = 56.7, RSI24 = 54.4 — neutral-bullish, room to run. Not overbought.

• EMA5 70107 > EMA12 69463 > EMA26 68997 > EMA50 68717 — bullish EMA stack. Price 69958 just below EMA5, sitting on the cluster.

• Volume: recent up-move had volume spikes (Mar 10 had a 1765 vol green candle). OBV rising back toward -30k, recovering. Bullish OBV.

Liquidity map:

• Upside liquidity: 70576.5 (pivot high), 70973 (rejection), then 72064 (fib 23.6), then 73467/74053 (major swing high — buy-side liquidity / range high).

• Downside liquidity: 69141 (minor), 68685 (fib 38.2 of up-leg), 68191 (pivot high old), 67449/67749 (FVG support, minor pivots), 66535.7 (pivot low), 65625.3 (major swing low — sell-side liquidity / range low).

Strategy decision:
Bias is bullish: bullish CHoCH/BOS after sweeping 65625, bullish EMA stack, MACD bullish cross, OBV recovering, price above 200/50/25 SMA. But price just got rejected at 70973 and is at equilibrium/premium of recent leg. Chasing a long here at 69958 (premium) right under resistance is poor SMC. Better to wait for a discount pullback into the demand/FVG zone before going long.

I'll build a LONG with entries in discount:

• Entry 1: ~69200 (top of the Mar 10 12:00 bullish OB / minor FVG zone, equilibrium-ish)

• Entry 2 (DCA): ~68700 (fib 38.2 of up-leg / EMA cluster, deeper discount, near bullish OB top region)

• Entry 3 (DCA): ~68100-68200 (50% of up-leg, prior pivot high 68191 = flipped support, mid of large OB 67467-73467)

This gives good discount averaging within the bullish OB and aligned with structure.

Stop loss: Invalidation = below the swing low / structure. The Mar 8 swept low is 65625.3. A clean bullish structure stays intact above the 66535.7 pivot. But to avoid hunt and give room beyond the OB, I'll place SL below 66535 but above 65625? Actually proper invalidation of the up-leg is a break back below 65625.3 (the origin swing low). Placing SL just below that, e.g. 65400, would be a wide stop. Given entries average ~68650, a SL at 65400 = ~3250 risk = ~4.7%. Targets at 72064 / 73467 from avg 68650 = +3400/+4800, R ~1.05 to 1.5. Acceptable.

Alternatively a tighter SL below 67449 (the FVG/minor pivot) would invalidate the immediate demand but risk a hunt. I prefer the structurally correct SL below the swing low. I'll use 66200 — below the 66535 pivot low (the last higher-low protective level before the 65625 origin) but above the absolute 65625 to keep risk reasonable. Hmm, but 66535 is a pivot low; placing just below it at ~66200 means a break of 66535 invalidates. That keeps risk tighter. Avg entry ~68650, SL 66200 → risk 2450 = 3.6%. Better R.

Let me settle: SL = 66180 (below 66535 pivot-low protective swing, beyond obvious liquidity at 66535 round-ish). Reasonable.

Targets:

• TP1: 70576 (recent pivot high / first liquidity) — take partial.

• TP2: 71765 (top of recent OB / above rejection)

• TP3: 72064 (fib 23.6) → I'll combine; use 72050.

• TP4: 73467 (major range/swing high liquidity).

Let me set TP1 70550, TP2 71750, TP3 73400. Three targets clean.

Conviction: Bullish confluence is decent (structure, EMAs, MACD, OBV) but we're mid-range, just rejected at resistance, and longing requires patience for the discount fills — entries may not all fill. Moderate conviction ~0.55. Amount = 3% * 0.55 ≈ 1.65%.

R-check from avg of three entries (69200+68700+68150)/3 = 68683. Risk to 66180 = 2503. TP3 73400 reward = 4717 → ~1.9R on runner; TP1 70550 = +1867 (~0.75R). Weighted decent. Acceptable, winrate favored by buying discount in bullish structure.

I'll weight TPs to bank early: TP1 50%, TP2 30%, TP3 20%. Trigger BE after TP1.

## Thought summary

Bias is bullish but we are mid-range and just rejected at resistance, so this is a buy-the-discount plan, not a chase.

Macro (full chart): BTC swept down to 60k in early Feb, then built a broad 64k–74k range. Price now sits mid-range. On the 4h it trades above SMA200 (~67992), SMA50 (~69220) and SMA25 (~68290), and the EMAs are stacked bullishly (EMA5 70107 > EMA12 69463 > EMA26 68997 > EMA50 68717) — short-term structural uptrend.

Recent structure (last 10 days): Rally peaked at 74053.9 (Mar 4, buy-side liquidity / range high), sold off and swept the sell-side at 65625.3 (Mar 8), which also took out the earlier 66535.7 pivot low. From that sweep price printed a bullish change of character / break of structure, rallying to 70576.5 (Mar 10) before a strong rejection at 70973 (the noted 1.3% S/R rejection). It has pulled back to 69958.

SMC read: The 65625 sweep + bullish CHoCH + MACD bullish cross (line 466 over signal 132, histogram +334) + recovering OBV all support longs. However, against the down-leg (74054→65625) price is exactly at the 50% equilibrium (69840), and against the recovery leg (65625→70576) it is in premium (above 68100). Longing here at 69958, in premium and directly under fresh supply, is low-quality. The clean play is to let price retrace into discount and the Mar 4 bullish order block (67468–73467) / Mar 10 OB top (69203), filling into the up-leg FVG and the flipped 68191 pivot.

Plan: scale long across 69200 (OB top / minor FVG, equilibrium), 68700 (38.2% of up-leg + EMA cluster), and 68150 (50% of up-leg + flipped 68191 support, mid of the large bullish OB). Invalidation sits below the 66535 protective pivot low (a break there breaks the higher-low structure ahead of the 65625 origin), so SL = 66180, placed beyond that liquidity rather than at it. Targets are stacked liquidity: 70550 (recent pivot high), 71750 (top of recent OB, above the rejection), and 73400 (range-high / major buy-side liquidity at 73467–74054). Bullish for the intraday/swing timeframe; banking early at TP1 and moving to breakeven.

Conviction moderate (0.55) because the setup needs the discount fills and we are mid-range under resistance. Amount ≈ 1.65%.

## Signal

```
/place MT
Coin: #BTC/USDT
Leverage: -1
Direction: LONG
Entry: 1) 69200 2) 68700 3) 68150
Target: 1) 70550/50% 2) 71750/30% 3) 73400/20%
Trigger-BE-Target: 1
Moving-Stop-Loss: 0
SL: 66180
Amount: 1.65%
Confirmation: 0
Force Open: 0
Conviction: 0.55
```