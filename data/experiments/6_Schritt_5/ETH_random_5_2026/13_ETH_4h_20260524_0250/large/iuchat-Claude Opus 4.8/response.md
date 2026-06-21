## Reasoning

Let me work through the ETH/USDT 4h data with an SMC lens.

Big picture / higher timeframe context (full chart):
The full 4h chart shows ETH in a clear downtrend since early May from ~2465 highs, grinding down through 2300s, 2200s, and recently flushing to a low of 2009.16 on 2026-05-23 04:00. Price is below SMA200 (2269), SMA50 (2132), SMA25 (2109) — all bearish stacked MAs. So the macro structure is bearish. However, the most recent action shows a sharp reversal off 2009.

Recent price action (last several candles):

• 2026-05-23 04:00 printed the low 2009.16 (the Fib 100% / swing low), with high volume (8660) — this is a liquidity sweep of the lows.

• Strong support rejection noted at 2078.02 (1.9% rejection).

• Then a strong bullish displacement candle: 2026-05-23 20:00 opened 2077.35, ran to 2149.74, closed 2117.59 on huge volume (16203) — this is a clear bullish displacement / change of character. It reclaimed the prior range.

• 2026-05-24 00:00 closed 2118.77, holding gains, doji/spinning top bullish.

SMC interpretation:

• The 2009.16 low swept the swing low liquidity (sellside liquidity raid). This is a classic stop hunt below an obvious low.

• Following the sweep, we got bullish displacement (the 23 20:00 candle covering 2077→2149) = bullish CHoCH on the lower timeframe. MACD histogram has flipped positive, RSI6 recovered to 66, MACD turned up.

• Two fresh bullish order blocks formed: 2021.28-2083.10 and 2027.01-2149.74. The demand zone sits around 2021-2083.

• Fib of the swing (2009.16 low to 2231.29 high): current price 2118 sits around the 50% (2120). So we are near equilibrium. For a long, ideally we'd want a discount entry, i.e., a retrace into the OB / 61.8% (2094) or deeper toward the order block 2021-2083.

The conflict: Macro is bearish (below all MAs, downtrend), but short-term we have a liquidity sweep + bullish displacement + CHoCH. The cleanest play given SMC is a long off the demand/sweep, targeting the imbalance/liquidity above. But we are at equilibrium (50% fib), not deep discount, so I want entries on a retrace into discount (toward the bullish OB and 61.8% fib) rather than chasing here.

Liquidity targets above:

• 2138-2153 (pivot highs cluster, prior structure / LIQ marked on chart ~2149) — first obvious buyside liquidity.

• 2178 (Fib 23.6%, also EMA confluence)

• Bearish OB 2205-2273 above — bigger target but that's into heavy supply (SMA200 region).

Entry plan (long):

• Entry 1: near current/slight pullback ~2113 (just below current price, into the recent close zone, top of the displacement).

• Entry 2 (DCA): 2094 (Fib 61.8%, discount, top of bullish OB region).

• Entry 3 (DCA): 2065 (deeper into the bullish OB 2027-2083, strong rejection zone 2078).

Stop loss: Must sit beyond invalidation = below the swept low 2009.16. Place at ~2004 (just below 2009 so it's beyond the liquidity, not at it). Actually to avoid being hunted at the obvious 2009, place slightly below at 2001.

Targets:

• TP1: 2149 (buyside liquidity / pivot high cluster, chart LIQ) — main target, take majority.

• TP2: 2178 (Fib 23.6%)

• TP3: 2205 (bottom of bearish OB / supply)

Risk-reward check: Avg entry ~ if all three fill: (2113+2094+2065)/3 ≈ 2090.7. SL 2001 → risk ~89.7. TP1 2149 → reward ~58 (0.65R), TP2 2178 → ~87 (0.97R), TP3 2205 → ~114 (1.27R). The R is modest because SL is wide (below the deep swept low). But winrate is favorable given the sweep+displacement. With entry 1 only at 2113, risk = 112, TP1 = 36 (0.32R). The R isn't great for TP1 but blended with further targets and the high-probability sweep reversal, it's acceptable. I'll weight targets to capture the move.

Conviction: macro bearish vs short-term bullish reversal creates conflict. The sweep + displacement is a solid SMC long trigger, but trading against the higher TF downtrend and entering near equilibrium reduces conviction. I'll set conviction ~0.45-0.5. Amount = 3% * 0.5 = ~1.5%.

I'll set BE trigger after TP1, moving stop loss off.

## Thought summary

ETH 4h sits in a higher-timeframe downtrend — price is below SMA25/50/200 (2109/2132/2269) and the macro structure has printed lower highs/lows since the early-May 2465 top. That is the bearish backdrop and the main reason I keep conviction moderate.

However, the short-term Smart Money picture flipped: on 2026-05-23 04:00 price drove to 2009.16, sweeping the obvious swing-low/sellside liquidity (Fib 100%) on elevated volume — a classic stop hunt rather than a clean breakdown, confirmed by the strong support rejection at 2078.02. That sweep was immediately followed by a bullish displacement candle (2077→2149.74) on the largest recent up-volume (16203), which is a bullish change of character. MACD histogram flipped positive, RSI6 recovered to ~66, and two fresh bullish order blocks formed at 2027–2083 and 2021–2149. This is textbook: liquidity raid → displacement → CHoCH.

The catch is that price (2118) now sits right at the 50% fib of the 2009–2231 swing — equilibrium, not discount. I do not want to chase here, so I scale entries down into discount: a touch below current price, then into the 61.8% fib (2094), then into the bullish order block / 2078 rejection shelf (2065). Invalidation is a re-break and close below the swept low, so the stop goes beneath 2009 at 2001 (parked below the liquidity, not on it, to avoid the hunt).

Targets are the buyside liquidity pools above: first the 2149 pivot-high/LIQ cluster (where most retail stops and the imbalance sit), then the 23.6% fib at 2178, then the lower edge of the bearish supply order block at 2205. This is a counter-trend mean-reversion long off a liquidity sweep — favorable winrate, modest R given the wide structural stop, hence ~0.45 conviction and reduced size.

## Signal

```
/place MT
Coin: #ETH/USDT
Leverage: -1
Direction: LONG
Entry: 1) 2113 2) 2094 3) 2065
Target: 1) 2149/50% 2) 2178/30% 3) 2205/20%
Trigger-BE-Target: 1
Moving-Stop-Loss: 0
SL: 2001
Amount: 1.4%
Confirmation: 0
Force Open: 0
Conviction: 0.45
```