## Reasoning

Let me work through the BTC/USDT 4h data and chart.

Price action / structure:

• The chart shows a strong rally from ~90k (Jan 12) to a peak of 97,958 on Jan 14-15. After that, price topped and went into a multi-day distribution/consolidation around 95k-96k from Jan 15 to Jan 18.

• On Jan 18 20:00 there was a sharp rejection candle (open 95,380, low 93,617, close 93,674) — a big bearish engulfing/breakdown candle on rising volume (458). This broke the consolidation.

• Jan 19 00:00 continued down hard: open 93,673, low 91,926, close 92,690 with high volume (1028). This confirms breakdown.

• Since then price has bounced weakly to ~93k and now rolled back over. Latest close is 92,435.7 (current market price), printing lower highs (93,405, 93,342) and testing the 92,135 area.

Trend indicators:

• EMA5 (92,848) < EMA12 (93,494) < EMA26 (94,059) < EMA50 (93,878) — wait, EMA50 92,878? Let me re-read: ema50 = 93,878.5. So order: EMA5 92,848 < EMA12 93,494 < EMA26 94,059, EMA50 93,878. Price 92,435 is below all EMAs. Bearish stacking — short-term EMAs rolling over below medium. This is a clear bearish alignment.

• SMA25 94,516, SMA50 94,296, SMA200 90,493. Price below SMA25 and SMA50, well above SMA200. So intermediate trend turned down, but the larger trend (SMA200 at 90,493) is still up. SMA200 ~90,493 is meaningful support below.

• MACD: macd = -564, signal -274, histogram -290 and expanding negative. MACD crossed bearish around Jan 19 and histogram keeps growing negative — strong bearish momentum.

• RSI6 = 21 (near oversold), RSI12 = 30.7, RSI24 = 41.9. Short-term RSI is oversold/approaching oversold. This signals momentum is strongly down but possibly stretched short-term.

Bollinger: Price is riding the lower band after the breakdown — confirms downside expansion.

Volume / OBV:

• OBV peaked mid-Jan and has rolled over, declining since — distribution. Confirms bearish bias.

• The breakdown candle came on elevated volume.

Key levels:

• Resistance: 93,400-93,675 (broken support now resistance, the bounce highs), then 94,287 (FVG / prior low), 95,000 psych.

• Support: 92,135 (Jan 19 minor low), 91,926 (Jan 19 swing low), then SMA200 ~90,493 and round 90k.

• ATR14 ~765, so 4h candles move ~765 on average.

Strategy decision:
This is a clean trend-following bearish setup. Price broke a multi-day range, momentum (MACD) strongly bearish, EMAs stacked bearish, price below all major MAs except SMA200. The weak bounce gives an opportunity to short into resistance.

However, RSI6 at 21 (oversold) warns of a possible short-term bounce. So rather than chase the current price (92,435, near support 91,926), better to position shorts on a retracement into resistance. I'll set entries: first entry slightly above current at the bounce/EMA cluster, and DCA higher into the broken support / EMA zone.

Entry plan (short):

• Entry 1: ~92,800 (near current/minor bounce, just above EMA5)

• Entry 2 (DCA): ~93,650 (broken support turned resistance / bounce high)

• Entry 3 (DCA): ~94,300 (FVG fill / EMA26-EMA50 cluster, prior low at 94,287)

Targets (downside):

• TP1: 91,950 (retest of Jan 19 swing low — most likely to hit, give large weight)

• TP2: 90,900 (above SMA200, round number)

• TP3: 90,150 (SMA200 zone / prior consolidation low 90,128)

• TP4: 89,300 (extension below SMA200)

Stop loss: Must be above the structure. The bounce highs / broken consolidation low was around 94,900-95,000. A close back above ~95,000 invalidates the breakdown thesis (back into the range). I'll place SL at 95,250 (above the 95,150-95,019 lows of the old range and the 94,909 area, giving room above entry 3 + ATR). Actually to be safe above the cluster: 95,250.

Risk/reward check: Average entry ~ if all three fill weighted, but mainly TP1 at 91,950 from entry 92,800 is ~850 pts gain vs SL 95,250 (~2,450 risk from entry1). R is modest on entry1 alone, but DCA improves average entry to ~93,580, making TP2/TP3 strong R. The structure is clean, conviction moderate-high but RSI oversold tempers it.

Conviction: 0.6 (bearish trend confirmed, but short-term oversold RSI and proximity to support introduces bounce risk). Amount = 3% * 0.6 = 1.8%.

Trigger-BE-Target: 2 (activate breakeven after TP2 since first DCA layering).

## Thought summary

BTC/USDT 4h printed a clear bearish regime shift. After topping at 97,958 (Jan 14-15) and distributing in a 95k-96k range, price broke down hard on Jan 18 20:00 with a large bearish engulfing candle (95,380 → 93,674) and followed through on Jan 19 to a swing low of 91,926 on elevated volume. The subsequent bounce is weak, printing lower highs (93,405 → 93,342) and rolling over again into the current 92,435.

Momentum and trend confirm the downside: MACD is bearish with the histogram expanding negative (-290), EMAs are stacked bearishly (EMA5 92,848 < EMA12 93,494 < EMA26 94,059), and price sits below SMA25 (94,516) and SMA50 (94,296). OBV has been declining from its mid-Jan peak (distribution), and price is riding the lower Bollinger band — downside expansion. The only caution is RSI6 at ~21 (oversold) and RSI12 ~31, which warns of a potential short-term relief bounce — hence I prefer to short into strength rather than chase the lows.

Plan: trend-following short, layering entries into the bounce/broken-support resistance zone (92,800 / 93,650 / 94,300 = prior support, bounce high, and FVG/EMA26-50 cluster). Targets step down to the 91,950 swing-low retest, then toward the SMA200 zone (90,900 / 90,150) with an extension to 89,300. Stop sits at 95,250, above the old range lows and the EMA cluster — a 4h close back there invalidates the breakdown. Conviction moderate (0.6) given oversold short-term RSI; size 1.8%.

## Signal

```
/place MT
Coin: #BTC/USDT
Leverage: -1
Direction: SHORT
Entry: 1) 92800 2) 93650 3) 94300
Target: 1) 91950/40% 2) 90900/30% 3) 90150/20% 4) 89300/10%
Trigger-BE-Target: 2
Moving-Stop-Loss: 0
SL: 95250
Amount: 1.8%
Confirmation: 0
Force Open: 0
Conviction: 0.6
```