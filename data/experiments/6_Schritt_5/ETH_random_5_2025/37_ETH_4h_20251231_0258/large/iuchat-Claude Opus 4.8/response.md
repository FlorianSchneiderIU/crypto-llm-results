## Reasoning

Let me work through the ETH/USDT data with an SMC lens.

Current price: 2970.49. This sits right around the Fib 50% (2972.8) of the recent swing (High 3057.19, Low 2888.41).

Market structure (4h):

• The broader chart (full) shows ETH rolled over from highs ~3447 down to ~2650, then ranged. More recently it's been consolidating in the 2890-3057 zone. The SMA200 is at ~3022, sitting above price, so the higher-timeframe bias is still bearish/neutral. EMA50 ~2960 and price is hovering around it.

• Recent action: On Dec 29 00:00 there was a strong displacement candle up to 3057.19 (high) on big volume (32877, then 18523). That was a clear liquidity raid above the prior pivot high of 2960.93 and the range. RSI hit overbought (~76) and printed a bearish divergence marker. Immediately after, price rejected hard back down to ~2910 (Dec 29 12:00), filling much of the move. This looks like a liquidity sweep of buy-side liquidity / stop hunt above the range high, followed by rejection.

• That Dec 29 candle created a bearish order block: 2910.29-3057.19. Price is now trading back up into the lower portion of that range, currently 2970.

• After the Dec 29 dump to 2910, price recovered: Dec 30 saw a push back up to ~3009 (Dec 30 12:00 high) and now sits at 2970. So we have a smaller range forming: low ~2910-2919 (pivot lows Dec 29 12:00 = 2910.29, Dec 30 00:00 = 2919.61), high ~3009/3057.

Liquidity map:

• Buy-side liquidity above: 3009.5 (Dec 30 high), then 3057.19 (swept already), and the bigger 3076.87 / 3122 OBs above.

• Sell-side liquidity below: equal-ish lows at 2910.29 / 2919.61, then 2894.79 / 2888.41 (range low / swing low). Below that, 2790-2822 is the deeper demand.

Premium/discount: Range 2888.41-3057.19, equilibrium = 2972.8. Price at 2970.49 is essentially at equilibrium. Not a clean discount for longs, not clean premium for shorts.

Indicators:

• MACD on 4h turned positive (macd 6.09 > signal 4.38, histogram positive but shrinking 1.71). Mild bullish momentum but fading.

• RSI12 ~52.9, neutral. RSI6 ~53. Nothing extreme.

• EMA5 (2971) ~ EMA12 (2966) ~ price; EMAs flattening. EMA50 2960 below price → slight short-term bullish tilt but EMA200/SMA200 at 3022 caps upside.

• Latest candle Dec 31 00:00 shows mixed candlestick patterns (doji + bearish engulfing + spinning top) → indecision at equilibrium.

SMC interpretation:
The Dec 29 spike was a textbook buy-side liquidity grab above the range high (3057) with a sharp rejection — bearish signal for the higher timeframe. Price filled back into the range and is now at equilibrium. However, the Dec 30 recovery and MACD positive cross show buyers defending the 2910-2919 lows (strong support rejection noted at 2944.34 on Dec 30 08:00). So short term we have a small bullish structure inside a larger bearish/range context.

The cleanest SMC setups:

• Short from premium of the small range / into the bearish OB. Price would need to push up toward 3009-3017 (Fib 23.6% = 3017.35, top of small range, lower bearish OB) to offer a premium short targeting the 2910-2888 sell-side liquidity. But we're at 2970, not yet in premium, so this would be a sell-limit setup.

• Long from discount. A pullback into 2924 (Fib 78.6%) / the 2910-2919 swept-low zone would be a discount long with buyers having defended that area, targeting equilibrium back up to 3009 / 3017.

Given that the dominant, freshest SMC event is the buy-side sweep + rejection at 3057, and price is being capped under SMA200 (3022), I lean toward a short bias on rallies into premium. But entering at current equilibrium price is not ideal. The better, higher-RR plan is to sell into premium near 3009-3017 (top of intraday range / Fib 23.6% / inside the Dec 29 bearish OB), with stop above the swept high 3057.19 (beyond invalidation, not at obvious liquidity), targeting the sell-side liquidity at 2919/2910 and then 2890/2888 (range low).

Let me verify the RR for the short:

• Entry 1: 3008 (top of intraday range), Entry 2 (DCA): 3030 (deeper into bearish OB, above range, still below swept high). Avg ~3019.

• SL: 3062 (just above swept high 3057.19).

• TP1: 2945 (equilibrium-ish / mid), TP2: 2920 (sell-side liquidity, pivot lows), TP3: 2891 (range low, just above swing low 2888.41 to avoid the obvious stop).

• From avg entry 3019: risk to SL = 43. Reward to TP2 (2920) = 99 → ~2.3R. To TP3 (2891) = 128 → ~3R. Good RR.

This aligns with SMC: short in premium (above equilibrium), after a buy-side liquidity sweep and bearish rejection, targeting sell-side liquidity below, SL beyond the swept high.

Conviction: Moderate. The HTF is bearish-leaning (under SMA200, swept highs rejected), but short-term momentum (MACD positive, defended lows) is fighting it and price is currently at equilibrium rather than premium. This is a limit setup that requires a rally to fill. I'd put conviction ~0.5. Amount = 3% * 0.5 = 1.5%.

I'll use sell limits above current price (premium), which is the SMC-correct approach. Force Open 0, Confirmation 0. Trigger BE after TP1.

## Thought summary

ETH is trading at 2970, essentially at the equilibrium (Fib 50% = 2972.8) of the recent 4h range 2888.41–3057.19. The dominant, freshest Smart Money event is the Dec 29 displacement spike to 3057.19 on heavy volume: this raided buy-side liquidity above the prior range high / pivot (2960.93), tagged RSI overbought (~76) with a bearish divergence print, and then rejected hard back to ~2910 within hours. I read that as a stop hunt / buy-side liquidity grab rather than a genuine breakout — bearish for the 4h. That candle also left a bearish order block at 2910–3057, and price is now trading back up into the lower half of it. Confluence to the downside: price remains capped under SMA200 (~3022) and the HTF chart shows a clear rollover from 3447.

Counterpoints (why conviction is only moderate): short-term structure is mildly bullish — MACD has crossed positive (hist +1.7 but fading), buyers defended the 2910–2919 pivot lows with a strong support rejection at 2944 on Dec 30, and price recovered to ~3009. So we have a small bullish leg inside a larger bearish/range context, and we are sitting at equilibrium, not in premium.

Strategy: I will not chase a short at equilibrium. The SMC-correct play is to sell into premium on a rally toward the top of the intraday range / Fib 23.6% (3008–3017) and deeper into the Dec 29 bearish OB (~3030), where price is in premium and offers good RR. Invalidation sits beyond the swept high — SL at 3062 (above 3057.19, beyond obvious liquidity). Targets are the sell-side liquidity below: TP1 back to mid/equilibrium (2945), TP2 at the pivot/equal lows (2920), TP3 just above the range low/swing low (2891, placed ahead of the obvious 2888.41 stops). Average entry ~3019 gives ~2.3R to TP2 and ~3R to TP3.

This is a premium short after a buy-side liquidity sweep and bearish rejection, targeting sell-side liquidity, with the stop beyond the structural invalidation. Conviction ~0.5, so amount = 1.5%.

## Signal

/place MT
Coin: #ETH/USDT
Leverage: -1
Direction: SHORT
Entry: 1) 3008 2) 3030
Target: 1) 2945/30% 2) 2920/35% 3) 2891/35%
Trigger-BE-Target: 1
Moving-Stop-Loss: 0
SL: 3062
Amount: 1.5%
Confirmation: 0
Force Open: 0
Conviction: 0.5