## Reasoning

Let me work through the DOGE/USDT 4h data and chart.

Current price: 0.12952. Last candle (2025-12-18 12:00) closed at 0.12952 with a strong bullish bar: open 0.12609, high 0.13072, low 0.12579, close 0.12952. Big green candle on high volume (38.2M, well above Vol SMA20). This is a strong bounce off the lows.

Trend context (macro/structure):

• SMA200 (4h) is way above at ~0.1450 and declining → long-term downtrend.

• SMA50 ~0.1352, SMA25 ~0.1308 → price below both but SMA25 is close. Price is below all major MAs → bearish structure overall.

• EMA12 0.130864, EMA26 0.134035, EMA50 0.134549. Price 0.12952 is just below EMA12 (0.1309) and well below EMA26/50. So we're in a downtrend, bouncing.

Recent price action: A clear downtrend from ~0.150 on Dec 10 down to a low of 0.12482 on Dec 17 16:00. Then a base formed:

• Dec 17 16:00 low 0.12482

• Dec 18 00:00 low 0.12516

• Dec 18 04:00 low 0.12386 (lowest recent print)

• Dec 18 08:00 low 0.12467, close 0.12612

• Dec 18 12:00 strong rally to 0.12952

So the recent swing low is 0.12386 (Dec 18 04:00). Price made a higher low pattern intra-day and is now bouncing strongly.

Momentum:

• RSI6 jumped from ~13-30 (deeply oversold) to 59.0 on last candle. RSI12 26→47. RSI24 ~42.8. Momentum turning up sharply from oversold.

• MACD histogram: -0.002448 → -0.000004 last candle, basically flattening toward zero. Histogram is contracting (less negative), momentum improving. MACD line still below signal but converging.

• Volume on the bounce candle is the largest recent (38.2M), confirming real buying interest.

• OBV chart shows OBV declining hard (bearish on distribution), still pointing down — caution flag. The bounce hasn't reversed the OBV trend.

Bollinger: price tagged lower band around 0.125-0.124 and is now bouncing back toward the mean (mid-band ~0.1308 = SMA20 area). Classic mean-reversion bounce off lower band.

Key levels:

• Resistance: EMA12 ~0.1309, then SMA25/mid-BB ~0.1308, then 0.1322 (EMA26), 0.1343 (EMA50), 0.13628 (Dec 17 12:00 high / prior structure), 0.137-0.138.

• Support: 0.12640 (Dec 17 high region became base), 0.12516, 0.12482, 0.12386 (swing low).

Strategy decision:
The macro trend is down, but we have a strong oversold bounce off the lower BB with the biggest volume candle of the period and RSI lifting from oversold. This is a mean-reversion long setup targeting the mean (BB mid / EMA26 / EMA50 cluster around 0.131-0.134).

However, fighting the dominant downtrend with OBV still falling means I want a conservative, partial setup with tight targets, taking profit into resistance rather than expecting trend reversal.

Entry approach: Price is at 0.12952 right after a big green candle. Chasing here is risky; better to set a primary entry slightly below at a small pullback, plus the current level. I'll use entry 1 at 0.12880 (small pullback toward EMA12 retest) and a DCA at 0.12640 (the base/support).

Actually current price is 0.12952 already above my first proposed entry. To be filled, I'll place entry 1 near current/small dip 0.1290 and DCA 0.1264.

Targets (mean reversion into resistance cluster):

• TP1: 0.1310 (mid-BB / SMA25 / EMA12) — main exit

• TP2: 0.1325 (EMA26 area)

• TP3: 0.1343 (EMA50)

Stop loss: below the swing low 0.12386. I'll set SL at 0.1232, just under the low to give room.

Risk/reward check (from blended entry ~0.1284 if both fill, or 0.1290 primary):
From 0.1290 entry: risk to 0.1232 = 0.0058. TP1 at 0.1310 = +0.0020 (R 0.34), TP2 0.1325 = +0.0035, TP3 0.1343 = +0.0053. R is modest on TP1 but with DCA at 0.1264 blended entry ~0.1277, risk to SL 0.0045, TP cluster gives better R. Winrate on oversold BB bounce with volume is decent. Given downtrend headwind, conviction moderate ~0.5.

Amount = 3% * 0.5 = 1.5%.

This is a reasonable mean-reversion long. I'll proceed.

## Thought summary

DOGE/USDT 4h is in a clear downtrend: price sits below SMA25/50/200 and below EMA12/26/50, with SMA200 (~0.145) sloping down — macro bias remains bearish. However, the latest 4h candle (Dec 18 12:00) printed a strong bullish reversal: a +2.7% green bar closing at 0.12952 on the largest volume of the window (~38M, well above Vol SMA20), bouncing directly off the lower Bollinger Band after tagging the swing low of 0.12386 (Dec 18 04:00).

Momentum confirms a short-term turn from oversold: RSI6 snapped from the low-teens up to ~59, RSI12 recovered to ~47, and the MACD histogram contracted from -0.0024 to roughly flat (-0.000004), signaling fading bearish momentum. The one caution flag is OBV, which is still trending down — the bounce hasn't yet reversed the broader distribution.

Given the bearish macro backdrop but a high-volume oversold bounce off the lower band, I'm taking a mean-reversion long aiming for the mean (Bollinger mid / SMA25 / EMA12 cluster near 0.131, then EMA26 ~0.1325 and EMA50 ~0.1343). This is a counter-trend scalp, so I keep targets conservative into resistance and conviction moderate.

Plan:

• Entry 1 at 0.1290 (small pullback / current zone), DCA at 0.1264 (base support / Dec 17 reaction zone).

• Targets: TP1 0.1310 (mid-BB/SMA25), TP2 0.1325 (EMA26), TP3 0.1343 (EMA50).

• Stop loss 0.1232, just below the 0.12386 swing low to invalidate the bounce.

• Breakeven activated after TP1; conviction 0.5 → amount 1.5%.

## Signal

```
/place MT
Coin: #DOGE/USDT
Leverage: -1
Direction: LONG
Entry: 1) 0.1290 2) 0.1264
Target: 1) 0.1310/50% 2) 0.1325/30% 3) 0.1343/20%
Trigger-BE-Target: 1
Moving-Stop-Loss: 0
SL: 0.1232
Amount: 1.5%
Confirmation: 0
Force Open: 0
Conviction: 0.5
```