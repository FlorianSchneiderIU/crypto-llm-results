## Reasoning

Let me analyze the DOGE/USDT 4h data.

Current price: 0.14028

Price action overview:

• The dataset starts on 2025-11-13 at ~0.1727 high, then immediately dropped to 0.16 range.

• DOGE consolidated in the 0.157-0.165 range from Nov 13 to Nov 18.

• Then a clear breakdown began: from 0.162 on Nov 18-19, price fell sharply.

• Nov 19 16:00 candle: big red, 0.1543 → 0.1488, low 0.14716, high volume (27.4M).

• Recovery attempt to 0.158 area on Nov 20 (00:00-12:00).

• Nov 20 16:00: huge breakdown candle, 0.15735 → 0.14962, low 0.14626, massive volume (59.2M). This is a strong bearish impulse.

• Nov 21 04:00: another big red candle, 0.14694 → 0.14037, low 0.13438, very high volume (49.8M). This is the capitulation low so far: 0.13438.

• Nov 21 08:00: 0.14037 → 0.13677, low 0.13647.

• Nov 21 12:00: 0.13681 → 0.13796, low 0.13328 (NEW LOW 0.13328), then recovered.

• Nov 21 16:00: 0.13801 → 0.13996, high 0.14347.

• Nov 21 20:00: 0.13994 → 0.14028, high 0.14164.

So recent swing low = 0.13328 (Nov 21 12:00). Price has bounced off that low and is now stabilizing around 0.140.

Trend assessment:

• 4h trend is clearly bearish/downtrend. Lower highs and lower lows throughout. From 0.172 down to 0.133.

• The most recent two candles show a small bounce/stabilization with a wick rejection of the lows (0.13328, 0.13438 double-bottom-ish).

• Volume on the down moves is high (capitulation-style). The last two candles are green but with modest volume, suggesting a relief bounce within a downtrend.

Key levels:

• Resistance: 0.1435 (Nov 21 16:00 high), 0.1462-0.1496 (the breakdown zone from Nov 20), 0.150-0.152.

• Support: 0.1344-0.1333 (recent double low), then psychological 0.130.

Strategy options:

• Trend following short: sell into resistance on a bounce. Downtrend intact. Could short around 0.143-0.146 targeting 0.135, 0.130. This aligns with the dominant trend.

• Mean reversion long: buy the capitulation bounce off 0.133 double bottom, target the breakdown zone 0.146-0.150. Risk: catching a falling knife.

Let me think about which has better Winrate * R.

The dominant 4h trend is strongly bearish. The bounce is weak (low volume green candles). The cleanest setup is a short into the resistance/breakdown retest zone. The breakdown happened at 0.157 → strong supply overhead. A relief rally toward 0.143-0.148 is a high-probability shorting zone given the trend.

However, price is currently 0.14028, just bouncing off a double bottom at 0.133. Shorting right at 0.140 risks a continued bounce to the 0.146-0.150 supply. Better to place DCA short entries higher, into the supply zone.

Short plan:

• Entry 1: 0.1430 (near recent swing high 0.14347 / current relief rally)

• Entry 2: 0.1465 (into the Nov 20 breakdown zone)

• Entry 3: 0.1495 (deeper into supply, the 0.149-0.150 zone)

Average entry roughly 0.146.

Targets (downside continuation):

• TP1: 0.1355 (just above recent low 0.13328) — capture move back to lows

• TP2: 0.1300 (psychological, next leg)

• TP3: 0.1250 (extended target on trend continuation)

Stop loss: Above the supply zone / above the 0.152 level where the breakdown originated. The Nov 20 12:00 area was ~0.1598, and the breakdown candle started ~0.1573. A close back above 0.152-0.153 would invalidate the bearish continuation. I'll set SL at 0.1545 (above the 0.152 minor structure and the Nov 17 low retest area). This gives room above entry 3 (0.1495).

Risk/reward check (from avg entry ~0.146):

• To TP1 0.1355: ~0.0105 reward

• To TP2 0.130: ~0.016

• SL 0.1545 from avg 0.146: ~0.0085 risk

• R is favorable, roughly 1.2R to TP1, 1.9R to TP2, plus TP3.

Conviction: The trend is clearly bearish which supports the short. But we are shorting into a bounce and there's risk of a deeper relief rally before continuation. Also the double-bottom at 0.133 could hold and produce a bigger bounce. Medium conviction. I'll set conviction 0.6.

Amount: 3% * 0.6 = 1.8%.

This is a trend-following short with DCA entries scaling into the supply zone. Good Winrate * R setup aligned with the dominant downtrend.

## Thought summary

DOGE/USDT 4h is in a clean, well-defined downtrend: a series of lower highs and lower lows took price from the 0.172 region (Nov 13) down to a capitulation low of 0.13328 (Nov 21 12:00). The most aggressive selling came on Nov 20 16:00 (0.15735→0.14962 on 59M volume) and Nov 21 04:00 (0.14694→0.14037 on 50M volume) — high-volume impulse candles that confirm strong supply and bearish control.

Currently price sits at 0.14028, printing two modest green candles off the 0.1333/0.1344 double low. The bounce is on declining volume, which reads as a relief rally within a downtrend rather than a genuine reversal. Overhead there is heavy supply: the broken 0.146-0.150 breakdown zone (origin of the Nov 20 dump) and the 0.152-0.153 structure.

This favors a trend-following short, selling the bounce into the supply zone rather than chasing the current low. I scale in with three entries across 0.143 → 0.1495 (avg ~0.146), targeting a move back toward the recent low and continuation lower: TP1 0.1355 (above the double bottom), TP2 0.130 (psychological), TP3 0.125 (trend extension). Invalidation is a reclaim of the breakdown zone, so SL sits at 0.1545, above the 0.152-0.153 minor structure.

Bearish on 4h trend (lower highs/lows, high-volume breakdown candles); the weak, low-volume bounce supports fading into supply. Conviction is moderate (0.6) because we're shorting into a relief rally off a double bottom that could extend before rolling over, hence DCA entries and a 1.8% size. Risk/reward from the average entry is roughly 1.2R to TP1 and ~1.9R to TP2.

## Signal

```
/place MT
Coin: #DOGE/USDT
Leverage: -1
Direction: SHORT
Entry: 1) 0.1430 2) 0.1465 3) 0.1495
Target: 1) 0.1355/40% 2) 0.1300/35% 3) 0.1250/25%
Trigger-BE-Target: 1
Moving-Stop-Loss: 0
SL: 0.1545
Amount: 1.8%
Confirmation: 0
Force Open: 0
Conviction: 0.6
```