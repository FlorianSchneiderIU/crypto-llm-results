## Reasoning

Let me work through the DOGE/USDT 4h data and chart.

Current price: 0.12624. Recent close (last candle) 0.12624, after a sharp drop from the 0.1344 swing high on Dec 22.

Trend structure:

• The bigger picture (SMA200 at ~0.1399, SMA50 ~0.1295, SMA25 ~0.1301) shows price is below all major MAs. SMA200 sloping down strongly = macro downtrend.

• Price recovered from the Dec 18 capitulation low at 0.11997 up to 0.1344 (Dec 22), then rolled over and is now declining back.

• Last several candles: 0.13441 → 0.13193 → ... → 0.12810 → 0.12817 → 0.12624. Consistent lower highs and lower lows on 4h. Clear short-term downtrend resuming.

Momentum:

• MACD: histogram turned negative around Dec 23 and is expanding negative (-0.000290 last). MACD line (-0.000930) below signal (-0.000640) and both rolling down. Bearish.

• RSI6 at 23.8 (approaching oversold), RSI12 at 34.1, RSI24 at 41.0. RSI is falling, not yet deeply oversold on the longer RSI. Momentum bearish but RSI6 nearing oversold means a bounce risk near-term.

• EMAs: ema5 0.12765 > price, ema12 0.12849, ema26 0.12942, ema50 0.13056. Price below all short EMAs, EMAs stacked bearishly (5<12<26<50). Strong bearish alignment.

Volume/OBV:

• The drop is on relatively modest volume (last candles 1.7M-4.9M), the big volume was on the up-move and the Dec 18 flush. OBV is flattish around -100M, not making strong new lows. This suggests the current decline is more of a drift/grind lower than aggressive distribution.

Bollinger: price riding the lower band, BB mid ~0.1316. Price hugging lower band = bearish but stretched.

ATR14 ~0.00213 (4h). This is the volatility measure for SL placement.

Key levels:

• Resistance: 0.1295 (SMA50/ema26 confluence), 0.1305 (ema50), 0.1316 (BB mid/SMA25), 0.1344 swing high.

• Support: 0.1257 (recent micro low Dec 24), 0.1256 (chart label 0.126520), then 0.1200 (Dec 18 low), 0.11997 capitulation.

• Immediate: price at 0.12624, just broke below the 0.1257-0.1267 consolidation.

Strategy decision:
Two options — fade the drop expecting a bounce off oversold RSI6 (mean reversion long), or follow the trend (short).

The structure strongly favors the short side: bearish EMA stacking, MACD expanding negative, price below all MAs, macro downtrend, lower highs/lower lows on 4h. A clean continuation short on a pullback into the broken support/EMA zone offers the best Winrate*R.

However, price is already extended to the downside short-term (riding lower BB, RSI6 23.8), so chasing here at market is poor. Better: place sell-stop/limit entries on a pullback toward the 0.1276-0.1295 zone (ema5/ema12/ema26 resistance) where I get a favorable R.

Plan a short with entries:

• Entry 1: 0.1283 (ema12 area / first resistance retest)

• Entry 2 (DCA): 0.1294 (ema26 / SMA50 confluence — strong resistance)

Stop loss: above the 0.1305 ema50 and ideally above structure. Use 0.1318 (above BB mid / SMA25 and the local structure). That's ~1.5 ATR above DCA. Place SL at 0.1318.

Targets (downside):

• TP1: 0.1257 (recent low / minor support) — quick scalp portion

• TP2: 0.1230 (round/measured)

• TP3: 0.1205 (just above Dec 18 low 0.11997)

Risk/reward from avg entry ~0.1288: to SL 0.1318 = ~0.0030 risk. To TP1 0.1257 = 0.0031 (1R), TP2 0.1230 = 0.0058 (~1.9R), TP3 0.1205 = 0.0083 (~2.7R). Good.

Conviction: Trend is clearly bearish (alignment + MACD), but macro context is choppy and a bounce risk exists from near-oversold RSI6, plus we rely on a pullback fill. I'd say moderate-high conviction ~0.6.

Amount = 3% * 0.6 = 1.8%.

Trigger-BE-Target: 1 (move to BE after TP1).

## Thought summary

DOGE/USDT 4h is in a clear short-term downtrend that is resuming the macro decline. Price (0.12624) sits below every key moving average with bearishly stacked EMAs (ema5 0.1276 < ema12 0.1285 < ema26 0.1294 < ema50 0.1306) and a downward-sloping SMA200 (0.1399). After the bounce from the Dec 18 capitulation low (0.11997) up to the 0.1344 swing high on Dec 22, the candles have printed consistent lower highs / lower lows and rolled back over — bearish on the 4h.

Momentum confirms: MACD histogram flipped negative around Dec 23 and is expanding (-0.00029), with the MACD line below signal and both turning down. Price is riding the lower Bollinger band. The one caution is that RSI6 is at 23.8 (near oversold) while RSI12/24 are at 34/41, so the move is short-term stretched and a relief bounce is likely before continuation — which is why I do not chase at market.

Volume/OBV: the decline is happening on light volume and OBV is flat near -100M (no fresh lows), so this is a grind lower rather than panic distribution. That supports waiting for a pullback into resistance to short.

Setup (trend-following short on a pullback): I want shorts into the broken support / EMA resistance zone. Entry 1 at 0.1283 (ema12 retest), DCA at 0.1294 (ema26 / SMA50 confluence, the key resistance). Stop above structure / BB-mid / ema50 at 0.1318 (~1.5 ATR above DCA; ATR14 ≈ 0.0021). Targets stair-step down: 0.1257 (recent low), 0.1230, and 0.1205 (just above the Dec 18 low). From the blended entry (~0.1288) this gives roughly 1R / 1.9R / 2.7R. Breakeven after TP1.

Conviction is moderate-high (0.6): trend, structure and momentum are firmly bearish, but the near-oversold RSI6 and reliance on a pullback fill keep me from sizing maximally. Amount = 3% × 0.6 = 1.8%.

## Signal

```
/place MT
Coin: #DOGE/USDT
Leverage: -1
Direction: SHORT
Entry: 1) 0.1283 2) 0.1294
Target: 1) 0.1257/40% 2) 0.1230/35% 3) 0.1205/25%
Trigger-BE-Target: 1
Moving-Stop-Loss: 0
SL: 0.1318
Amount: 1.8%
Confirmation: 0
Force Open: 0
Conviction: 0.6
```