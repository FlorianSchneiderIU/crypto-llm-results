## Reasoning

Let me work through the DOGE/USDT data carefully.

Current price: 0.12952

Trend context (4h):
The series starts around 0.1459 (Dec 10) and steadily declines to a low of ~0.12482 (Dec 17 16:00). This is a clear downtrend over the past week. Lower highs and lower lows dominate:

• Dec 10: high 0.1503

• Dec 11-13: bounce/consolidation 0.137-0.142

• Dec 14-15: breakdown to 0.1266

• Dec 16: relief bounce to ~0.1330

• Dec 17: rejection at 0.1363 then dump to 0.12482

• Dec 18: stabilizing 0.1238-0.1307, currently 0.12952

So macro 4h structure is bearish. However, the most recent candle (Dec 18 12:00) is a strong bullish candle: open 0.12609, high 0.13072, low 0.12579, close 0.12952, with high volume (38M). This follows a low of 0.12386 on Dec 18 04:00.

Key levels:

• Support: 0.12482 (Dec 17 low), 0.12386 (Dec 18 low), 0.12516 zone. Strong demand cluster ~0.1238-0.1248.

• Resistance: 0.1307 (current candle high), 0.1320-0.1330 (Dec 16 highs / Dec 17 reaction), 0.1363 (Dec 17 spike high).

What's happening now:
Price made a double-bottom-ish structure at 0.1248/0.1239 and is now rebounding strongly with volume. The last candle reclaimed above 0.1290. This is a potential mean-reversion bounce within a downtrend.

Strategy decision:
The dominant trend is bearish, but we have a fresh, high-volume bullish reversal candle off a solid support cluster (double bottom ~0.1239-0.1248). Two options:

• Long the bounce (mean reversion) targeting the 0.1320-0.1363 resistance.

• Short the rallies into resistance continuing the downtrend.

The cleanest setup with favorable R: A long off the support retest. Price is at 0.12952, just under resistance 0.1307. I'd prefer entries on a small pullback toward 0.1280-0.1265 to get better R, with a DCA closer to the support. SL below the 0.1239 swing low (e.g., 0.1228).

Risk for long: entry ~0.1285 avg, SL 0.1228 = ~0.0057 risk. Targets: 0.1307 (immediate resistance), 0.1330, 0.1360. From 0.1285 to 0.1330 = 0.0045; to 0.1360 = 0.0075. R is roughly 1:1 to 1.3:1. Decent but not spectacular because we're fighting the trend.

Alternatively shorting: the trend favors continuation, but price just bounced hard and is mid-range — shorting now risks getting squeezed into 0.1320-0.1330. Better to short into resistance. But entries at 0.132-0.136 are far from current price and may not fill on a weak bounce.

Given the strong bullish reversal candle on high volume off a clear double bottom, the higher-probability near-term setup is a tactical long bounce. I'll structure entries near current/slight pullback, with conservative targets at resistance levels, scaling out before the heavier 0.1360 supply. Conviction moderate (~0.55) since it's counter-trend mean reversion.

Entries: 0.1290 (current), 0.1270 (DCA), 0.1252 (DCA near support). Avg if all fill ~0.1271.
SL: below 0.1239 → 0.1227.
Targets: 0.1307 / 0.1322 / 0.1345 / 0.1362.

Risk from avg 0.1271 to SL 0.1227 = 0.0044. Reward to 0.1322 = 0.0051, to 0.1362 = 0.0091. Good R on later targets. Take most off early given counter-trend nature.

Amount: 3% * 0.55 ≈ 1.65%.

## Thought summary

DOGE has been in a clear 4h downtrend all week, printing lower highs and lower lows from 0.1503 down to a low of 0.12386 (Dec 18 04:00). However, the structure now shows a potential double bottom at 0.12482 (Dec 17) and 0.12386 (Dec 18), and the most recent 4h candle is a strong, high-volume bullish reversal (open 0.12609 → close 0.12952 on 38M volume) that reclaimed the 0.1290 area. That is a short-term bullish signal off well-defined support.

This is a counter-trend mean-reversion long bounce, not a trend trade — so I keep targets modest and scale out into the overhead resistance band (0.1307 immediate, 0.1320-0.1330 Dec 16/17 reaction zone, and 0.1360 Dec 17 spike high, which is heavy supply). I stagger entries from current price down toward the support cluster to improve average fill, and place the stop just below the 0.12386 double-bottom low at 0.1227 to invalidate the setup if support fails.

Plan: Long, entries 0.1290 / 0.1270 / 0.1252 (avg ~0.1271). Targets 0.1307, 0.1322, 0.1345, 0.1362 — taking the bulk off early since we're fighting the dominant downtrend. SL 0.1227. Breakeven activated after TP1. Conviction moderate (0.55) given counter-trend nature; amount sized to ~1.65%.

## Signal

```
/place MT
Coin: #DOGE/USDT
Leverage: -1
Direction: LONG
Entry: 1) 0.1290 2) 0.1270 3) 0.1252
Target: 1) 0.1307/35% 2) 0.1322/30% 3) 0.1345/20% 4) 0.1362/15%
Trigger-BE-Target: 1
Moving-Stop-Loss: 0
SL: 0.1227
Amount: 1.65%
Confirmation: 0
Force Open: 0
Conviction: 0.55
```