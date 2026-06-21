## Reasoning

Let me analyze the BTC/USDT 4h data thoroughly.

Current price: 95354.7

Recent trend: The data shows a powerful impulsive rally that began around 2026-01-12. Price moved from ~90,500 (a multi-day consolidation/range low around 90,200-90,800) up to a high of 97,958 on 2026-01-14 20:00. That's roughly an 8% move in about 3 days. Strong bullish trend.

Moving averages (4h):

• ema5 = 95784, ema12 = 95632, ema26 = 94544, ema50 = 93333

• sma25 = 94250, sma50 = 92504, sma200 = 89711

• Price 95354 is below ema5/ema12 but above ema26, sma25. The stacking is clearly bullish: ema5 > ema12 > ema26 > ema50, and sma25 > sma50 > sma200. Full bullish alignment.

MACD: macd = 1088, signal = 1222, histogram = -133 (turning negative the last 3 bars). MACD still strongly positive but momentum is fading — histogram peaked around 498 on 01-14 16:00 and is now negative. This is a momentum deceleration / pullback signal after the parabolic move.

RSI: rsi6 = 43, rsi12 = 55, rsi24 = 58. RSI6 dipped from extreme overbought (89) down to 43 — that's a healthy cooldown after the overbought peak. RSI not oversold; it's neutral. The fast RSI cooling shows short-term pullback while the broader trend RSI (24) stays above 50, confirming uptrend intact.

ATR14: ~1117. So typical 4h candle range is ~1100. This sizes my stop distances.

Price action last several bars: After topping at 97,958 (01-14 20:00 high), price has retraced: 95987 → 96627 → 96595 → 96745 → 95518 → 95604 → 95354. Essentially a consolidation/pullback below the highs, drifting toward ema26 (94544). The latest close 95354 is near the lower end of the recent range.

Key levels:

• Resistance: 97,958 (recent high), 97,100-97,200 zone (multiple wicks), then ~96,750 minor.

• Support: ema26 ~94,544, sma25 ~94,250, then the 95,136-95,189 recent swing lows. Below that, the 93,000-92,500 area (ema50/sma50). The breakout pivot was around 92,000-92,500.

Strategy decision: This is a strong uptrend in a controlled pullback. The cleanest high-probability play is a trend-following long on a pullback (buy the dip). I want to enter near current price and add lower toward the ema26/sma25 confluence (94,250-94,544), which is the dynamic support of the trend. Stop below that support cluster and below the recent swing low at 95,136 — actually the recent swing low is 95,136 but a deeper dip to 94,250 is plausible in a pullback, so my stop should be below the sma25/ema26 confluence to avoid being shaken out. I'll place SL below ~94,000, giving room below the moving-average support and below the 94,250 sma25.

Let me set:

• Entry 1: 95350 (current, near range low)

• Entry 2 (DCA): 94500 (ema26 / sma25 confluence)

• This averages around the support zone.

Stop loss: below 93,900. The sma50/ema50 sit at ~92,500-93,333. A break below 94,000 would invalidate the immediate pullback structure. I'll set SL at 93,750 — below the ema26 and the round 94,000 level, giving ATR cushion (~1.1k below 94,500 DCA).

Let me check: from DCA 94500 to SL 93750 = 750 risk. From entry 95350 to SL 93750 = 1600. Average entry ~94925. Risk to SL ~1175 (about 1 ATR). Reasonable.

Targets:

• TP1: 96750 (minor resistance / prior consolidation) — take a chunk.

• TP2: 97900 (retest recent high)

• TP3: 99000 (round number extension / new high breakout)

• TP4: 100500 (psychological 100k breakout extension)

Risk/reward check from average entry ~94925, SL 93750 (risk ~1175):

• TP1 96750: reward ~1825 → R ~1.55

• TP2 97900: reward ~2975 → R ~2.5

• TP3 99000: reward ~4075 → R ~3.5

• TP4 100500: reward ~5575 → R ~4.7

Solid asymmetry. The trend is strongly bullish, pullback is shallow and supported by MA confluence, RSI cooled to neutral allowing room to run.

Conviction: Strong trend alignment, but MACD histogram turning negative and price near short-term lows = slightly elevated risk of deeper pullback before continuation. I'd rate conviction ~0.7. Amount = 3% * 0.7 = 2.1%.

Target percentages: I'll weight toward earlier targets given momentum fade: 40% / 30% / 20% / 10%.

Trigger-BE-Target: 1 (move to BE after first target hit to protect on a momentum-fade pullback).

## Thought summary

BTC/USDT on the 4h is in a clean, strong uptrend. Since 01-12 price ripped from the 90.2–90.8k consolidation to a high of 97,958, an ~8% impulse. The MA structure is fully bullish-stacked: ema5>ema12>ema26>ema50 and sma25>sma50>sma200, with price still holding above ema26 (94,544) and sma25 (94,250) — these form the dynamic support I want to buy into.

Momentum is cooling, which is why this is a pullback-buy rather than a chase: MACD is still firmly positive (1088) but the histogram has flipped negative the last three bars (peaked ~498, now -134), and rsi6 has cooled from 89 to 43 while rsi12/rsi24 hold above 50. That's a healthy reset within an uptrend, not a reversal — bullish on the higher timeframe, short-term neutral-to-soft. ATR14 ~1,117 sizes the stops.

Plan: trend-following long. Primary entry near the current 95,350 (lower end of the post-rally range), with a DCA add at the 94,500 ema26/sma25 confluence to improve average entry on a deeper dip. Stop at 93,750 — below the MA support cluster, the round 94,000, and roughly one ATR under the DCA, which invalidates the pullback structure if breached. Targets ladder back up to the prior high and beyond: 96,750 (minor resistance), 97,900 (retest of the high), 99,000, and 100,500 (psychological breakout extension). From an average fill (~94,900) this gives ~1.5R to ~4.7R across the ladder — favorable asymmetry.

BE is moved to entry after TP1 to guard against a momentum-fade reversal. Conviction 0.7 (strong trend, tempered by fading histogram), so amount = 3% × 0.7 ≈ 2.1%.

## Signal

```
/place MT
Coin: #BTC/USDT
Leverage: -1
Direction: LONG
Entry: 1) 95350 2) 94500
Target: 1) 96750/40% 2) 97900/30% 3) 99000/20% 4) 100500/10%
Trigger-BE-Target: 1
Moving-Stop-Loss: 0
SL: 93750
Amount: 2.1%
Confirmation: 0
Force Open: 0
Conviction: 0.7
```