## Reasoning

Let me work through the DOGE/USDT data using SMC framework.

Macro structure (full chart, Nov-Dec):
The wider chart shows a persistent downtrend. Price topped near 0.16 in late November and has been making lower highs and lower lows all the way down. SMA200 sits ~0.1354 and declining; price is well below it. EMA50/EMA12/EMA26 all stacked bearishly above price. This is a clearly bearish macro environment. The downtrend has been orderly with declining BB.

Recent structure (4h, Dec 23-31):

• Price fell from ~0.131 down to a low of 0.1206 on Dec 26-27.

• Then a relief bounce: a strong displacement candle on Dec 29 00:00 pushed from 0.1239 to 0.1278 (high 0.1278/0.1280). RSI spiked to ~79, MACD histogram turned positive. This was the relief rally peak.

• Since that Dec 29 high of 0.12803, price has rolled over again: lower highs 0.12803 → 0.12531 (Dec 30) → and now sitting at 0.12115 with a fresh strong bearish engulfing on Dec 31 12:00 (close 0.12115, low 0.1206, big volume 6.18M, range 0.1238→0.1206).

• The last candle is a bearish engulfing breaking down through the consolidation. RSI6 dropped to 21.9, RSI12 to 33.6. MACD histogram flipped back negative (-0.000109) after being positive — momentum rolling over bearish again.

Liquidity analysis:

• The Dec 26-27 lows cluster at 0.1206-0.1207 (multiple equal lows: 0.12060, 0.12067). This is obvious resting liquidity (equal lows / sell-side liquidity). Price is currently testing/poking it now (current 0.12115, last low 0.1206).

• Below that, the next liquidity void / target is the Dec 16 low region near 0.11997 (visible on full chart) — the swing low ~0.1199-0.1200.

• The strong support rejection at 0.12 noted on Dec 30 shows buyers defend 0.12, but price keeps grinding back into it = liquidity magnet.

Premium/Discount (using recent swing 0.12803 high → 0.1206 low):

• 50% = 0.12431, 61.8% retracement (premium for shorts) = ~0.12491.

• Current price 0.12115 is in deep discount. For a clean SMC short, ideally we want to sell into premium (a retrace up). But the structure just gave a fresh bearish displacement/break of the consolidation low.

Order blocks / FVG:

• bearish_order_block 0.12248-0.12803 (Dec 29) — this is the supply zone. The 0.1248-0.1253 area is the relevant supply (also aligns with Dec 30 pivot high 0.12531 and the bearish OB lower edge, plus Fib ~0.1247-0.1249). This is the ideal short retracement entry.

• Bullish OB 0.12292-0.12531 (Dec 30) — but price has now broken below this, likely failing/being mitigated downward.

Trade decision:
The macro and recent micro structure are both bearish. We just got a bearish engulfing + MACD histogram flip + break of the Dec consolidation. The relief rally off 0.1206 failed at the bearish OB. This favors a SHORT continuation.

Two entry approaches:

• Sell now at market on the breakdown (0.12115) — but that's right at equal-low liquidity 0.1206, risky for a stop hunt long.

• Better SMC: sell a retrace back into premium / the bearish OB and FVG zone (0.1235-0.1250). The Dec 29 displacement left a FVG and the bearish OB supply 0.12480.

Given current price is AT the equal lows, I worry about a sweep of 0.1206 then bounce. A pure market short into liquidity is poor R. The cleaner SMC short is to scale into a retracement toward the FVG/OB premium zone. I'll set a primary entry slightly above current at the imbalance fill (~0.1235), with a DCA higher into the bearish OB / 61.8% premium (~0.1249). This way I'm shorting in premium with the trend.

Actually, the freshest candle is a strong displacement down with volume; the consolidation has broken. There's reasonable conviction in continuation. But shorting right into the equal lows at 0.1206 risks the sweep-and-reverse. I'll use entries that sit above market in the retracement zone — this is the higher-probability SMC short.

Entries (SHORT):

• Entry 1: 0.12350 (FVG fill / first retrace into imbalance from Dec 29 displacement, below the OB)

• Entry 2: 0.12490 (bearish OB 0.12248-0.12803 lower-mid, ~61.8% Fib premium, Dec 30 pivot supply 0.12531 nearby)

Stop loss: Invalidation is above the bearish OB / the Dec 29 swing high 0.12803. Place SL above that swing high so it's beyond the obvious liquidity. SL = 0.12880 (above the 0.12803 swing high and the OB top). This is beyond structural invalidation.

Targets (sell-side liquidity below):

• TP1: 0.12070 — just above the equal lows liquidity pool (take partial before the obvious cluster).

• TP2: 0.11990 — sweep of the Dec 16 swing low / 100% extension liquidity.

• TP3: 0.11800 — extension into the lower liquidity void, measured continuation of the downtrend.

R:R check: Avg entry ~0.1242. SL 0.1288 → risk ~0.0046. TP1 0.1207 → reward 0.0035 (~0.76R), TP2 0.1199 → 0.0043 (~0.93R), TP3 0.1180 → 0.0062 (~1.35R). Weighted with bias toward later targets gives decent expectancy given trend alignment. Reasonable but not stellar R because we're shorting into a market that's already extended down. The retracement entries improve average price.

Conviction: Trend is clearly bearish (good), but price is already near the liquidity target and entries rely on a retrace that may not fully materialize. Bearish engulfing + MACD flip support continuation. Moderate conviction ~0.55. Amount = 3% * 0.55 ≈ 1.65%.

I'll weight TP allocations: TP1 40%, TP2 30%, TP3 30%. Trigger BE after TP1. Set Moving-Stop-Loss 0.

## Thought summary

Both timeframes are bearish for DOGE. The full chart shows a clean macro downtrend off the late-November 0.16 top with stacked declining EMAs and price far below a falling SMA200 (~0.1354) — structurally bearish with consistent lower highs/lower lows.

On the 4h, price bottomed at the equal lows 0.1206–0.1207 (Dec 26-27), then produced a relief rally that peaked Dec 29 at 0.12803 (RSI ~79, exhaustion). That bounce failed inside the bearish order block 0.12248–0.12803 and rolled over, printing lower highs (0.12803 → 0.12531). The latest 4h candle is a strong bearish engulfing closing at 0.12115 on elevated volume, breaking the consolidation, with the MACD histogram flipping back negative and RSI6 collapsing to ~22 — bearish continuation signal.

SMC read: clear sell-side liquidity rests at the equal lows 0.1206 and the Dec-16 swing low ~0.1199. Price is currently in deep discount, so I do not want to chase a market short straight into that liquidity (sweep-and-reverse risk). Instead I fade the retracement: short into the imbalance/FVG fill and the bearish OB premium zone (0.1235 and 0.1249, the latter aligning with the ~61.8% Fib at 0.1247 and Dec-30 supply 0.12531). Invalidation is a reclaim above the Dec-29 swing high 0.12803, so the stop sits at 0.12880, beyond that liquidity. Targets are the resting sell-side pools: 0.12070 (above the equal-low cluster), 0.11990 (Dec-16 swing low sweep), and 0.11800 (downtrend extension/liquidity void).

Conviction is moderate (~0.55): trend and momentum are firmly bearish and the OB short is clean, but price is already extended into discount near the first target, capping R. Amount sized to ~1.65%.

## Signal

```
/place MT
Coin: #DOGE/USDT
Leverage: -1
Direction: SHORT
Entry: 1) 0.12350 2) 0.12490
Target: 1) 0.12070/40% 2) 0.11990/30% 3) 0.11800/30%
Trigger-BE-Target: 1
Moving-Stop-Loss: 0
SL: 0.12880
Amount: 1.65%
Confirmation: 0
Force Open: 0
Conviction: 0.55
```