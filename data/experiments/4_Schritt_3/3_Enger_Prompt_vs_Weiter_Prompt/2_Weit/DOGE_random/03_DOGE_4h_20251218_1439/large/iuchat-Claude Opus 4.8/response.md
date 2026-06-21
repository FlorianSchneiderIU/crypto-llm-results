## Reasoning

Let me work through the DOGE/USDT data carefully.

Current price: 0.12952 (interesting — this sits almost exactly on the Fib 78.6% level of 0.12952244).

Macro trend (full chart, ~Nov 9 to Dec 18):

• Price has been in a sustained downtrend from ~0.186 (early Nov) down to ~0.124 recently. Lower highs and lower lows are evident across the whole range.

• SMA200 (4h) is at 0.145049 and price is well below it (0.129520 close), confirming a clear bear regime.

• SMA50 = 0.135159, SMA25 = 0.130781 — price is below both as well, although the latest candle (0.129520) is now poking near SMA25.

• EMA stack: ema5 0.127415 < ema12 0.128416 < ema26 0.130864 < ema50 0.134035. Bearish alignment, but ema5 has turned up and price closed above ema12/ema26 on the last candle.

• OBV is in deep decline, making new lows around -200M, very bearish for accumulation. The full OBV chart shows strong distribution since mid-November.

Recent price action (last ~10 candles):

• A capitulation drop on 2025-12-17 16:00 to a low of 0.12482 (Fib 100% area / swing low) on huge volume (46M, volume spike).

• Then 2025-12-17 20:00 to 12-18 08:00 stabilized around 0.124-0.126.

• The last candle (2025-12-18 12:00) is a strong bullish reversal: open 0.126090, high 0.130720, low 0.125790, close 0.129520. Big volume (38M). This is a strong bounce off the 0.124820 swing low.

• Support/Resistance event explicitly notes: "2025-12-18 12:00:00 Strong support rejection at 0.13 (2.3% rejection)" — actually a strong rejection at the low, bounce.

Momentum:

• RSI6 = 59.05, RSI12 = 46.97, RSI24 = 42.81. RSI6 recovered sharply from oversold (~13-18 range a few candles ago). The momentum chart shows RSI bouncing off oversold (<30). This is a short-term bullish reversal signal.

• MACD: still negative (-0.002448) but histogram has been compressing from very negative (-0.000704) toward -0.000004 on the last candle — momentum loss to the downside, potential bullish cross brewing on the lower timeframe.

Fibonacci context:

• Swing High 0.15032, Swing Low 0.12386. Current price 0.12952 = 78.6% retracement (i.e., near the bottom of the recent swing). A bounce off this region targeting 61.8% (0.13397), 50% (0.13709), and 38.2% (0.14021) is the natural mean-reversion play.

Order blocks / structure:

• Large bearish order block above: 0.124820-0.136280 (the Dec 17 drop candle). Within this, key resistances at the pivot highs: 0.133030, 0.136280.

• Pivot highs: 0.133030 (Dec 16), 0.136280 (Dec 17). Pivot lows: 0.12482, 0.12726, 0.12937.

Synthesis / strategy decision:
The macro is bearish, but we have a clear short-term oversold bounce: capitulation low at 0.12482 on high volume, RSI rebounding from oversold, MACD histogram compressing, and a strong bullish reversal candle on big volume that closed above ema12/ema26. The current price 0.12952 sits at the 78.6% Fib and just above the 0.12937 pivot low.

This is a classic mean-reversion long setup off a swept liquidity low. Risk/reward favors a counter-trend bounce toward the 0.133-0.137 supply zone. But because the macro trend is down and we're trading against it, conviction should be moderate, and targets should be conservative (don't expect full trend reversal).

Plan:

• Direction: LONG (mean reversion bounce).

• Entry 1: near current price 0.12952 (already shows bullish momentum).

• Entry 2 (DCA): on a pullback toward 0.12740 (the pivot low/0.61.8 area below), giving better average if it retests.

• Targets: 0.13303 (pivot high / first OB resistance), 0.13550, 0.13709 (50% Fib), 0.13880 (into bearish OB top). Weight more on the first targets since trend is down.

• Stop loss: below the capitulation swing low 0.12482. Use a buffer below: ~0.12350 (just under Fib 100% and the swing low). ATR14 ≈ 0.00289, so ~0.0046 below entry1 — reasonable. I'll set SL at 0.12349.

Let me check R:R. Entry ~0.12952, SL 0.12349 → risk ≈ 0.00603. First target 0.13303 → reward ≈ 0.00351 (~0.58R), TP2 0.13550 ≈ 0.99R, TP3 0.13709 ≈ 1.25R, TP4 0.13880 ≈ 1.54R. With DCA at 0.12740, average improves and increases R. Reasonable for a high-probability bounce. Winrate moderate given counter-trend; conviction ~0.5.

Amount = 3% * 0.5 = 1.5%.

Trigger-BE after target 1 to protect the counter-trend trade quickly.

## Thought summary

DOGE is in a clear 4h/macro downtrend (price below SMA50 0.1352 and SMA200 0.1450, bearish EMA stack, OBV pressing fresh lows near -200M). This is a counter-trend / mean-reversion setup, so I keep conviction moderate and targets conservative.

The short-term picture, however, is a textbook oversold bounce: price capitulated to 0.12482 on Dec 17 (volume spike ~46M, the swing/Fib-100% low), then printed a strong bullish reversal candle on Dec 18 12:00 (close 0.12952 on 38M volume) that reclaimed ema12/ema26. RSI6 has rebounded from deep oversold (~13-18) back to ~59, RSI12 to ~47, and the MACD histogram has compressed from -0.0007 toward flat (-0.000004) — momentum is shifting up on the lower timeframe. Price now sits right on the 78.6% Fib (0.12952) just above the 0.12937 pivot low — a logical launchpad.

I play a long bounce into the overhead bearish order block (0.12482-0.13628). First resistance is the 0.13303 pivot high, then 0.1355, the 50% Fib at 0.13709, and the 38.2% Fib / OB-top at ~0.1388. I add a DCA entry at 0.12740 (the Dec 16 pivot low / deeper retest) to improve the average if price wicks lower. Stop sits below the 0.12482 capitulation low with buffer at 0.12349 (below Fib 100%), invalidating the bounce thesis if the swept low fails.

Entries: 0.12952 and DCA 0.12740. Targets: 0.13303 / 0.13550 / 0.13709 / 0.13880. SL: 0.12349. BE after TP1. Amount 1.5% (conviction 0.5).

## Signal

```
/place MT
Coin: #DOGE/USDT
Leverage: -1
Direction: LONG
Entry: 1) 0.12952 2) 0.12740
Target: 1) 0.13303/40% 2) 0.13550/25% 3) 0.13709/20% 4) 0.13880/15%
Trigger-BE-Target: 1
Moving-Stop-Loss: 0
SL: 0.12349
Amount: 1.5%
Confirmation: 0
Force Open: 0
Conviction: 0.5
```