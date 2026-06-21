## Reasoning

Let me work through the XRP/USDT data. Current price 1.3502.

Trend context (4h):

• SMA200 = 1.3869, SMA50 = 1.3263, SMA25 = 1.3179. Price (1.3502) is above SMA25 and SMA50 but below SMA200. So short-term/medium-term turning up, but still in a larger downtrend below the 200.

• EMA stack on last bar: EMA5=1.3400, EMA12=1.3280, EMA26=1.3242, EMA50=1.3315. EMA5 > EMA12 > EMA26 — bullish short-term alignment. Price above all of EMA5/12/26/50. This is a fresh bullish cross.

Momentum:

• MACD just crossed above signal line: macd=0.003728, signal=-0.002180, histogram=+0.005908 and rising strongly over the last several bars (0.000857 → 0.002806 → 0.004303 → 0.005419 → 0.005908). Strong bullish momentum acceleration.

• RSI6=83.3, RSI12=69.1, RSI24=56.4. RSI6 is very overbought (83), RSI12 overbought (69). This signals strong momentum but also near-term exhaustion risk — a pullback is likely before continuation.

Price action:

• Clear bottoming on 2026-04-05: low wick to 1.2789, then a strong reversal. Series of strong green candles: 1.32606 → 1.33822 → 1.34397 → 1.34956 → 1.35020. Five consecutive strong up bars with expanding volume. This is an impulsive leg up off the 1.28–1.30 base.

• Recent range/consolidation zone before the breakout was around 1.296–1.320. The breakout level ~1.326-1.330 (prior resistance / EMA cluster) is now support.

• Resistance overhead: 1.367 (4/1 high), then 1.385-1.40 zone (SMA200/SMA50 region). The 4/1 swing high was 1.36818.

ATR: ~0.0163 (4h). Decent volatility.

Strategy decision:
The market just printed a strong impulsive bullish move with MACD bullish cross and full EMA alignment. This is a trend-following long setup. However, RSI6 at 83 is very stretched — buying the current price 1.3502 at the top of a 5-candle run risks an immediate pullback. The best risk/reward is to use a pullback entry (mean-reversion-into-trend / buy the dip).

Plan: place a primary entry slightly below current price near the breakout/EMA5 support, and a DCA entry deeper near the broken resistance (1.326-1.330) which is now support and aligns with EMA12/EMA26 cluster (1.328-1.324).

• Entry 1: ~1.342 (shallow pullback, near recent intrabar support / EMA5 region)

• Entry 2 (DCA): ~1.330 (breakout retest, EMA12/26 cluster, strong support)

Targets:

• TP1: 1.367 (4/1 swing high resistance) — take majority here given overbought RSI.

• TP2: 1.380 (into SMA50/SMA200 zone)

• TP3: 1.395 (SMA200 region, full target)

Stop loss: Below the structure. The breakout originated from ~1.326; deeper invalidation is the 4/5 reaction low cluster ~1.297 and the consolidation base. If price falls back below ~1.310 the bullish structure (higher lows) weakens. I'll set SL below the 4/4-4/5 support shelf around 1.2935 — beneath the swing low of 1.2959 (4/5 16:00) and giving room below 1.30 round number. Actually the more recent higher-low structure low is 1.29574 (4/5 04:00) / 1.2966. Placing SL at 1.2935 protects against a whipsaw through the round number.

Let me compute R:R using a blended entry. Avg entry if both fill ~ (1.342+1.330)/2 = 1.336.

• Risk to SL 1.2935 = 1.336 - 1.2935 = 0.0425.

• Reward to TP1 1.367 = 0.031 (R≈0.73), TP2 1.380 = 0.044 (R≈1.03), TP3 1.395 = 0.059 (R≈1.39).
If only entry 1 fills (1.342): risk = 0.0485, TP1 reward 0.025. Weaker.

The R:R is modest on TP1 but the setup has good momentum probability. To improve R, weight more to TP2/TP3. Given overbought near-term, I'll keep a meaningful TP1 portion to lock gains. Conviction: momentum strong and aligned, but still below SMA200 and RSI very overbought = moderate conviction ~0.6.

Amount = 3% * 0.6 = 1.8%.

Trigger-BE-Target: 1 (move to breakeven after TP1).

This is a favorable trend-continuation long on a pullback.

## Thought summary

XRP printed a clean impulsive reversal off the 1.279–1.296 base on 04-05/04-06. The 4h shows a fresh bullish regime shift: EMA5 (1.340) > EMA12 (1.328) > EMA26 (1.324), price trading above all of them, and a MACD bullish cross (MACD +0.0037 vs signal -0.0022) with the histogram expanding for five straight bars — strong, accelerating upside momentum. Price has reclaimed SMA25 and SMA50 (1.318/1.326), which now act as support; the broken consolidation top around 1.326–1.330 is the key retest zone.

The caveat is that RSI6 is stretched to 83 and RSI12 to 69 after five consecutive green candles into 1.350, and price is still below the SMA200 (1.387). That argues against chasing here and favors buying a pullback rather than the current print.

Strategy: trend-continuation long via limit entries into the pullback. Primary entry at 1.342 (shallow dip / EMA5 region), DCA at 1.330 (breakout retest + EMA12/26 cluster). Targets: 1.367 (04-01 swing high), 1.380 (into the SMA50/SMA200 supply), 1.395 (SMA200 region). Stop at 1.2935, below the higher-low structure (1.2957 swing low) and the 1.30 round number — invalidating the bullish structure if hit. Blended R:R reaches ~1.4R at the final target; momentum probability is good but with SMA200 overhead and overbought RSI, conviction is moderate (0.6), sizing 1.8%. BE activated after TP1.

## Signal

```
/place MT
Coin: #XRP/USDT
Leverage: -1
Direction: LONG
Entry: 1) 1.342 2) 1.330
Target: 1) 1.367/40% 2) 1.380/30% 3) 1.395/30%
Trigger-BE-Target: 1
Moving-Stop-Loss: 0
SL: 1.2935
Amount: 1.8%
Confirmation: 0
Force Open: 0
Conviction: 0.6
```