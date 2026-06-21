## Reasoning

Let me work through the DOGE/USDT data carefully using SMC logic.

Current price: 0.24927. This is right at the EMA50 (0.2526 area) and below the recent swing high of 0.27041.

Recent price action (last few candles):

• 2025-10-06 16:00: high 0.27041 (the swing high, also matches pivot_high 0.270410)

• Then it rolled over: 0.26605, 0.26669, 0.26033, 0.26170, then a sharp drop 0.25156, 0.24927.

• The 2025-10-07 12:00 candle: open 0.26169, high 0.26547, low 0.25029, close 0.25156. This is a big bearish displacement candle (range ~0.0152, well above ATR ~0.0065). Volume 31.8M (spike). This is strong bearish displacement.

• Next candle 2025-10-07 16:00: open 0.2515, high 0.2538, low 0.2480, close 0.24927. Continued lower. Volume 20.4M.

So we have a clear bearish displacement off the 0.27041 swing high. Support/Resistance event confirms: "Strong resistance rejection at 0.27 (5.1% rejection)". The swing high at 0.27041 took out the prior swing high of 0.270410 from 10-06 — actually the high was 0.27041 on 10-06 16:00 and 0.26513 earlier. So 0.27041 is the relevant high where liquidity was raided (buy-side liquidity above prior highs of ~0.265). After raiding above, price rejected hard — classic liquidity sweep + bearish CHoCH.

Market structure: On the higher timeframe (full chart), DOGE rallied from 0.226 low (Sep 25-30 region) up to 0.27041. The structure on the way up made higher highs and higher lows (bullish). But now we have a strong bearish displacement breaking the short-term structure. The 10-07 12:00 candle broke below the recent pivot lows (0.250320, 0.250600 from Oct 5-6). That is a bearish break of structure on the 4h.

MACD: just crossed below signal (histogram negative -0.0014, growing more negative). Bearish momentum.
RSI6: 27.7 (oversold-ish on fast), RSI12: 40.1, RSI24: 47.4. Momentum is bearish, RSI6 quite low suggesting possible short-term bounce but trend turning down.
EMA structure: price (0.24927) now below EMA5 (0.2557), EMA12 (0.2580), EMA26 (0.2564), and right around EMA50 (0.2526) — actually below it now. Bearish alignment forming.

Fibonacci of the swing 0.27041 (high) to 0.22636 (low):

• 23.6%: 0.26001

• 38.2%: 0.25358

• 50%: 0.24839

• 61.8%: 0.24319

• 78.6%: 0.23579

Wait — this fib is from the bigger swing low 0.22636 to high 0.27041. Current price 0.24927 is just above the 50% (0.24839).

Now thinking about the trade. We have bearish displacement after a liquidity sweep of 0.27041. This is a textbook SMC short setup: sweep of buy-side liquidity → bearish CHoCH/BOS → look to short the retracement into a premium zone / bearish order block / FVG.

Where would price retrace to for a short entry? The bearish displacement candle (10-07 12:00) left an imbalance/FVG. The bearish order block would be the last up candle before the drop — around 0.2602-0.2617 region (the 10-07 08:00 candle 0.2603-0.2622, or the 10-06/10-07 consolidation around 0.260-0.268).

Premium/discount: range 0.22636 to 0.27041, equilibrium at 0.24839. For shorts we want entries in premium (above 0.24839). Current price 0.24927 is barely in premium. A retracement up to:

• 0.25358 (38.2% fib) — within the FVG / near EMA50

• 0.26001 (23.6% fib) — near the bearish OB / EMA12/EMA26 zone

These are good premium short entries.

The bearish order block: 0.249290-0.264170 listed as "bullish_order_block" actually — interesting, that's labeled bullish OB (the demand from Oct 5 04:00 that started the last leg up). Hmm. That zone 0.24929-0.26417 is a bullish OB. Price is now at the very bottom of it (0.24927). So price is testing the bottom of that bullish OB.

This complicates the short thesis a bit. If 0.24929 bullish OB holds, price could bounce. But the strong bearish displacement candle that closed at 0.25156 and continued to 0.24927 suggests the OB is being violated. A clean break and close below 0.24929 would invalidate the bullish OB and confirm bearish continuation toward the next liquidity.

Let me consider both scenarios:

Scenario A (Short on retrace into premium): Sweep of 0.27041, bearish displacement, short the pullback into 0.2535-0.2600 FVG/OB zone. Target the downside liquidity at prior lows: 0.246920 (pivot low), then 0.24839 equilibrium broken, then 0.23579 (78.6% fib) and the 0.22636 low. SL above the swing high 0.27041, or above the FVG / bearish OB ~0.2640.

Scenario B (Long bounce off bullish OB 0.24929): Price at the bottom of the bullish OB plus discount-ish, RSI6 oversold (27.7), hammer/bullish patterns earlier. But the most recent action is strong bearish displacement with volume — going long against fresh bearish displacement contradicts SMC (don't catch falling knife into displacement). Conviction would be low.

The cleaner SMC setup is the short. We have: liquidity sweep above 0.27041 (buy-side liquidity raid of prior equal-ish highs ~0.265-0.270), strong bearish displacement candle with volume spike, bearish BOS below 0.2506 pivots, MACD bearish cross, price rejected from premium/resistance. This aligns multiple SMC factors.

However, current price 0.24927 is already at the bottom of the immediate move, sitting on the bullish OB. Shorting right here at market is poor R:R because we'd be selling into potential support and into the lower part of the range. Better to wait for a retracement up into premium to short. So entries should be set higher: into the FVG/OB zone.

Let me design the short:

• Entry 1: 0.2535 (38.2% fib, lower edge of FVG, near EMA50/EMA12 retest)

• Entry 2 (DCA): 0.2600 (23.6% fib, into the bearish OB region / EMA26, deeper premium)

Stop loss: above the swing high 0.27041. To avoid being hunted at the obvious high, place SL slightly above: ~0.2725. That sits beyond the swept high (invalidation of the bearish thesis = price reclaims premium and takes the high again).

Targets (downside liquidity pools):

• TP1: 0.24692 (pivot low 10-04, immediate sell-side liquidity) — actually that's close to current price; a quick target.

• TP2: 0.23579 (78.6% fib, prior consolidation)

• TP3: 0.22636 (range low, major sell-side liquidity)

Wait, let me reconsider TP1. Current price is 0.24927. Pivot low 0.24692 is just below. If we enter shorts at 0.2535 and 0.2600, a TP at 0.24692 gives modest gain on entry 1 but is a high-probability first target (it's the nearest resting liquidity below). That's fine for locking in.

Actually let me set targets more meaningfully:

• TP1: 0.24400 — below pivot low 0.24692, clears the immediate sell-side liquidity, near 61.8% fib (0.24319). Round-ish but let's use 0.24319 (61.8% fib).

• TP2: 0.23579 (78.6% fib)

• TP3: 0.22700 (just above range low 0.22636 to be safe with liquidity)

Let me compute R:R using average entry. With DCA: if both fill, avg entry ≈ (0.2535+0.2600)/2 = 0.25675. SL 0.2725 → risk ≈ 0.01575.
TP1 0.24319 → reward 0.01356 (0.86R). TP2 0.23579 → 0.02096 (1.33R). TP3 0.22700 → 0.02975 (1.89R).
If only entry 1 fills (0.2535): risk to 0.2725 = 0.019. TP1 0.24319 reward 0.01031 (0.54R). Hmm R is modest on first TP.

The R:R isn't amazing because SL above 0.27041 is far. But the bearish OB / structure invalidation could be tighter. The bearish displacement candle 10-07 12:00 high was 0.26547. If we use SL above the bearish OB / above 0.2655 → ~0.2660. But the true swing high invalidation is 0.27041. A retracement to 0.2600 entry with SL at 0.2660 is only 0.006 risk but vulnerable to being swept since 0.27041 is the real high. Given price already swept 0.27041 and rejected, a deeper SL is safer but reduces R.

Compromise: Use SL at 0.2662 (above the bearish OB top / above 10-07 12:00 high 0.26547 and the down-move origin). This keeps invalidation at the structure that created the displacement. If price reclaims 0.2655 and the FVG, the bearish thesis weakens. This is a tighter, more SMC-logical invalidation (beyond the order block / displacement origin) rather than the far swing high.

With entries 0.2535 & 0.2600, avg 0.25675, SL 0.2662 → risk 0.00945.
TP1 0.24319 reward 0.01356 (1.43R), TP2 0.23579 (2.22R), TP3 0.22700 (3.15R). Much better.
If only entry1 (0.2535) fills: risk to 0.2662 = 0.0127. TP1 0.24319 = 0.81R. Acceptable; deeper TPs strong.

This is a reasonable balance. The SL at 0.2662 is above the bearish OB origin and the displacement high, beyond obvious liquidity so it won't be hunted by minor wicks.

Conviction: We have a solid SMC short confluence (sweep of 0.27041, strong displacement, BOS, MACD bearish, premium rejection). But there's a counter-factor: bullish OB at 0.24929 right below and RSI6 oversold suggesting possible bounce first — which actually supports our plan of selling the bounce. HTF trend was bullish though, so this is a counter-trend / reversal short, which lowers conviction somewhat. I'll set conviction ~0.55-0.6.

Amount = 3% * conviction ≈ 3% * 0.58 ≈ 1.7%. I'll use ~1.7%.

Trigger-BE-Target: 1 (move to BE after TP1).

Let me finalize percentages across 3 targets: TP1 40%, TP2 35%, TP3 25%.

Direction SHORT. Entries are above current price (selling the retracement), which is correct for a limit short into premium.

## Thought summary

DOGE printed a clean buy-side liquidity raid into 0.27041 (matches the pivot high and the "strong resistance rejection at 0.27, 5.1% rejection" event), then rejected hard. The 2025-10-07 12:00 4h candle is a textbook bearish displacement: a ~0.015 range (≈2.3x ATR) closing at 0.25156 on a 31.8M volume spike, slicing through the 0.2503–0.2506 pivot lows. That is a bearish break of structure on the 4h after the sweep — a bearish change of character against the prior uptrend. Momentum confirms: MACD has crossed below signal with an expanding negative histogram, and price has dropped below EMA5/12/26 and is now losing the EMA50.

This is a reversal short setup: raid of premium liquidity → displacement down → BOS. The plan is to sell the retracement back into premium rather than chase at market (current 0.24927 sits on the 0.24929 bullish order block and equilibrium at 0.24839, a poor place to short). I'm placing limits into the imbalance left by the displacement candle: 0.2535 (38.2% fib / FVG lower edge, EMA12/EMA50 retest) and a deeper DCA at 0.2600 (23.6% fib, into the displacement origin / bearish OB and EMA26). Both are firmly in premium relative to the 0.27041–0.22636 range, which is where SMC wants shorts.

Invalidation sits above the displacement origin / bearish order block at 0.2662 — beyond the candle that created the move and above the minor liquidity, so it won't be picked off by a small wick. A full reclaim of that zone would mean buyers have absorbed the displacement and the short thesis is dead.

Targets are downside liquidity pools: first the resting sell-side liquidity below the 0.24692 pivot low, taken at 0.24319 (61.8% fib); then 0.23579 (78.6% fib / prior consolidation shelf); then 0.22700 just above the range low at 0.22636 (major sell-side liquidity). With the DCA fill (avg ≈ 0.25675) this gives roughly 1.4R / 2.2R / 3.2R.

Conviction is moderate (~0.58): the SMC confluence for the short is strong (sweep + displacement + BOS + bearish MACD + premium rejection), but it is counter to the broader uptrend off 0.226 and RSI6 is already low (27.7), so a bounce into our entries is both expected and required for the setup. Risk sized accordingly (~1.7%). Move to breakeven after TP1.

## Signal

```
/place MT
Coin: #DOGE/USDT
Leverage: -1
Direction: SHORT
Entry: 1) 0.2535 2) 0.2600
Target: 1) 0.24319/40% 2) 0.23579/35% 3) 0.22700/25%
Trigger-BE-Target: 1
Moving-Stop-Loss: 0
SL: 0.2662
Amount: 1.7%
Confirmation: 0
Force Open: 0
Conviction: 0.58
```