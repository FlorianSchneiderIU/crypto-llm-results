## Reasoning

Let me work through the XRP/USDT 4h data and chart.

Current price: 2.01371. Recent action: a sharp dump on 2026-01-18 20:00 and 2026-01-19 00:00. The candle 2026-01-19 00:00 plunged from 1.99 open to 1.84628 low (huge spike low) then closed 1.96748 on massive volume of 11M (vs SMA ~3M). That is a clear capitulation/liquidation wick — the 1.8463 low is a stop-run. Subsequent candles recovered: 1.963, 1.97272, 1.98172, then a strong green candle 2026-01-19 16:00 closing 2.01371 (high 2.02969) on 2.79M volume. So price is bouncing off the capitulation low.

Key observations:

Trend (200 SMA): sma200 ~1.995, price 2.0137 just above it. The longer-term trend (50/200) is flat to slightly bearish; sma50 ~2.071 is above price, sma25 ~2.042 above price. Price is below short and mid MAs — bearish medium-term structure. But it just reclaimed the sma200.

MACD (4h): still negative (-0.0265) but histogram improving from -0.0094 to -0.0047 — momentum turning up after the wash-out. MACD line below signal but histogram contracting = early bullish divergence in momentum.

RSI: rsi6 spiked from 12 (deeply oversold during dump) back to 52.3; rsi12 from ~25 to 44; rsi24 from 36 to 44. Sharp recovery off oversold = relief bounce in progress, not yet overbought.

Volume: capitulation spike of 11M on the down candle then recovery candle on 2.79M (above the ~3M SMA, decent). OBV dropped sharply with the dump and is below its SMA — distribution. So the broader pressure remains down, this is a bounce.

Bollinger: price stabbed well below the lower band on the dump (mean reversion setup), and is now snapping back toward the band. Classic mean-reversion long after a band piercing.

FVG: chart shows an FVG zone around 2.00–2.05 above (the gap left by the dump from ~2.05 down). Price is filling into that gap. Resistance overhead at the 2.043 area (the broken support, now resistance), then 2.066, then 2.08.

Structure summary:

• Capitulation low 1.8463 (wick), real body low ~1.952–1.963.

• Strong recovery candle, reclaim of sma200 (~1.995) and the 2.00 round number.

• Momentum (MACD histo, RSI) turning up from extreme oversold.

• Overhead: medium-term MAs (2.04–2.07) and bearish OBV cap the upside.

Strategy decision:
This is a mean-reversion / relief-bounce long after capitulation. The setup is: price oversold, reclaimed 2.00 and sma200, momentum turning. I want to long pullbacks toward the 2.00 reclaim level and the recovery base ~1.98, with stop below the wick / recent body low. Targets are the FVG fill and the broken MAs: ~2.043, ~2.066, ~2.085.

Entries:

• Entry 1: 2.005 (just below current price, pullback into the 2.00 reclaim)

• DCA 2: 1.985 (the recovery base / sma200 retest)

• DCA 3: 1.965 (the recovery candle low / deeper retest, still above wick)

Targets:

• TP1: 2.043 (broken support / first MA cluster, FVG fill) — take the bulk here

• TP2: 2.066 (sma25 region / next resistance)

• TP3: 2.085 (sma50 region)

Stop loss: Below the capitulation structure. The body lows are ~1.952; the wick to 1.8463 is a one-off liquidation spike. Putting SL below the recovery base but above the wick risks getting wicked. I'll place SL at 1.939 — below the post-dump body lows (1.952) with buffer, but accept the wick to 1.846 as a non-repeatable spike. ATR is ~0.035, so 1.939 gives ~0.07–0.10 distance from entries, reasonable.

Risk/reward from blended entry ~1.99 to TP1 2.043 = +0.053; risk to SL 1.939 = -0.051. R≈1 to TP1, but TP2/TP3 extend to ~2x–3x. Winrate on oversold bounce reclaim is decent.

Conviction: Medium. The bounce is real but OBV/medium-term trend bearish, so this is countertrend. Conviction ~0.5. Amount = 3% * 0.5 = 1.5%.

Trigger-BE after TP1 (target 1) given countertrend nature — protect quickly.

## Thought summary

XRP 4h printed a capitulation event on Jan 18–19: a high-volume (11M vs ~3M avg) flush wicking to 1.8463 with RSI6 collapsing to ~12 — a classic liquidation stop-run. Price has since recovered constructively, closing the latest 4h candle at 2.0137 with a strong green bar reclaiming both the 2.00 round number and the sma200 (~1.995). Momentum is turning: MACD histogram is contracting toward zero (-0.0047 from -0.0094) and RSI6/12 have snapped back from deeply oversold to ~52/44. On the chart, price pierced well below the lower Bollinger band and is mean-reverting back into the band, filling the FVG left between ~2.00 and ~2.05.

This is a countertrend relief-bounce setup: OBV remains below its signal (net distribution) and the medium-term MAs (sma25 ~2.04, sma50 ~2.07) sit overhead and slope down, so I treat this as a tactical mean-reversion long, not a trend reversal. Bullish read: oversold reclaim of 2.00/sma200 with improving momentum. Bearish cap: overhead MA cluster and weak OBV limit how far the bounce runs.

Plan: long the pullback into the 2.00 reclaim zone with two DCAs into the recovery base (1.985 sma200 retest, 1.965 recovery-candle low), staying above the post-flush body lows. Targets are the FVG fill / broken support at 2.043 (primary), then the sma25 zone 2.066, then sma50 ~2.085. Stop at 1.939 — beneath the recovery body lows (~1.952) but deliberately below the one-off liquidation wick to 1.846, which I treat as non-repeatable. Conviction is moderate (countertrend), so amount sized to 1.5% and breakeven activated after TP1.

## Signal

```
/place MT
Coin: #XRP/USDT
Leverage: -1
Direction: LONG
Entry: 1) 2.005 2) 1.985 3) 1.965
Target: 1) 2.043/60% 2) 2.066/25% 3) 2.085/15%
Trigger-BE-Target: 1
Moving-Stop-Loss: 0
SL: 1.939
Amount: 1.5%
Confirmation: 0
Force Open: 0
Conviction: 0.5
```