## Reasoning

Let me work through the BTC/USDT 4h data and chart.

Price context: BTC topped around 95,600 on Jan 17, then entered a sustained downtrend. From the high it dropped to a swing low of 87,900 (Jan 20 20:00) / 87,267 wick (Jan 21). Then a consolidation/bounce range developed between ~88,500 and ~90,300 from Jan 21 to Jan 24. The latest candle (Jan 25 16:00) is a massive bearish breakdown candle: open 88,453, low 86,196, close 86,493.7 on huge volume (1866) — the largest volume in the recent consolidation. This breaks below the prior swing low of 87,900/87,267, confirming a downtrend continuation / range breakdown.

Trend indicators:

• EMA stack is fully bearish: EMA5 (87,993) < EMA12 (88,696) < EMA26 (89,459) < EMA50 (90,466). Price (86,493) below all of them.

• SMA25 (89,351), SMA50 (90,965), SMA200 (90,757). Price well below all major MAs. SMA50 just crossed below SMA200 region — death cross territory.

• MACD: deeply negative (-762), and the histogram just flipped back negative (-127) after having been recovering toward zero during the consolidation. The recovery in MACD (the green histogram bars Jan 22-24) was a bear-flag relief; now it's rolling back over with a fresh bearish cross momentum. MACD < signal again.

• RSI6 = 6.9 (extremely oversold), RSI12 = 20.2, RSI24 = 30.5. Very oversold on short timeframes.

The breakdown candle is decisive: it broke the bottom of the multi-day range (~88,500) and the prior swing low (87,900) with the highest volume bar of the consolidation. This is a clear bearish continuation. The structure is lower highs (95,600 → 90,590 → 90,332 → 90,082 → 89,490) and now lower lows below 87,267.

Strategy choice: The dominant signal is bearish trend continuation. However, RSI6 at 6.9 is extreme oversold, which often produces a short-term dead-cat bounce. Two viable approaches:

• Short the breakdown / retest of broken support (87,900-88,500 zone now resistance).

• Mean reversion long off the extreme oversold — but this fights the trend and the fresh breakdown on high volume, low winrate.

I'll go with trend-following SHORT, but to maximize Winrate*R, I want to avoid chasing a candle that's already 2,000+ points extended below the MAs with RSI6 at 6.9. The smart entry is on a retest/pullback into the broken support zone which becomes resistance. The broken range low ~87,900-88,500 is the natural retest zone. I'll set entries scaling up into that resistance.

Entries (short, scaling into a relief bounce retest):

• Entry 1: 87,800 (just below the broken 87,900 swing low / first retest)

• Entry 2: 88,500 (back-test of the range low, classic resistance flip)

• Entry 3: 89,400 (deeper bounce toward EMA26/prior consolidation mid)

This gives a good average entry if a bounce occurs, and still catches continuation if price just keeps dropping after a small bounce to 87,800.

Stop loss: Above the consolidation structure / EMA50. The recent consolidation high was ~90,332 and EMA50 is 90,466. A close back above ~90,500 would invalidate the breakdown thesis. I'll set SL at 90,700 (above EMA50 and the consolidation highs, beyond the FVG/resistance band ~91,226).

Targets (downside): ATR is ~850. Measured move from the range breakdown: range height ~88,500 to 90,300 = ~1,800, projected down from 88,500 gives ~86,700 (already near). Beyond, look at next psychological/structure levels: 85,000, then 83,500, then 82,000.

• TP1: 85,000 (round number, first target)

• TP2: 83,500

• TP3: 82,000

• TP4: 80,500 (extended)

Risk/reward check from avg entry ~88,500: stop 90,700 = ~2,200 risk. TP1 85,000 = 3,500 reward (1.6R), TP2 6.6R region... good R multiples. Average entry achieved depends on bounce.

Conviction: The trend, EMA stack, MACD re-cross, and high-volume breakdown are all strongly bearish — high conviction on direction. Risk is the extreme RSI6 oversold causing a sharp bounce that may not retrace deep enough to fill upper entries (entry might only partially fill at 87,800). Overall I rate conviction ~0.7.

Amount: 3% * 0.7 = 2.1%.

Trigger-BE-Target: 1 (move to breakeven after TP1).

## Thought summary

BTC printed a decisive bearish breakdown on the latest 4h candle (Jan 25 16:00): it sliced through the multi-day consolidation floor (~88,500) and the prior swing low (87,900/87,267) on the highest volume of the entire range (1,866), closing at 86,493. This is textbook range-breakdown continuation.

Trend is unambiguously bearish: full EMA stack inversion (EMA5 87.9k < EMA12 88.7k < EMA26 89.5k < EMA50 90.5k), price below SMA25/50/200, and MACD deeply negative with the histogram flipping back red (-127) after a failed relief recovery during the Jan 22–24 consolidation — that consolidation was a bear flag, now resolving lower. Structure shows consistent lower highs (95.6k → 90.3k → 89.5k).

The only caution is RSI6 at 6.9 (extreme oversold), which raises odds of a short-term dead-cat bounce. Rather than chase the extended candle, I'm scaling shorts into a relief retest of the broken support zone (now resistance) at ~87,800 / 88,500 / 89,400. Stop sits above the consolidation highs and EMA50 at 90,700 (a reclaim there invalidates the breakdown).

Targets ride the continuation toward 85,000, 83,500, 82,000 and an extended 80,500. From the average entry this offers a strong R profile (TP1 ~1.6R, deeper TPs multi-R). Move to breakeven after TP1.

Conviction 0.7 (direction strong; oversold-bounce fill risk on upper entries). Amount = 3% × 0.7 ≈ 2.1%.

## Signal

```
/place MT
Coin: #BTC/USDT
Leverage: -1
Direction: SHORT
Entry: 1) 87800 2) 88500 3) 89400
Target: 1) 85000/35% 2) 83500/30% 3) 82000/20% 4) 80500/15%
Trigger-BE-Target: 1
Moving-Stop-Loss: 0
SL: 90700
Amount: 2.1%
Confirmation: 0
Force Open: 0
Conviction: 0.7
```