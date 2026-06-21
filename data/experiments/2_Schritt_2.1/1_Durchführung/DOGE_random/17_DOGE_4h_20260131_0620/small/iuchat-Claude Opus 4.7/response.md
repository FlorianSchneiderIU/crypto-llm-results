## Reasoning

Let me analyze the DOGE/USDT data carefully.

Current price: 0.11276
Recent action: Strong downtrend. Last candle closed at 0.11276 with low at 0.11211. Previous low at 0.11215 on Jan 30. Strong rejection from 0.12770 high on Jan 28.

Key levels:

• Resistance: 0.11769 (recent swing high), 0.11875 (Jan 29 retest), 0.12222 (EMA range), 0.124 (FVG zone)

• Support: 0.11211 (Jan 30 low), 0.11215, then 0.112 psychological

• Bollinger lower band roughly at 0.112, price hugging it

• Two FVGs noted on chart (bearish FVGs around 0.122-0.126)

Trend indicators:

• EMA5 (0.11488) < EMA12 (0.11657) < EMA26 (0.11896) < EMA50 (0.12165) - bearish stacking

• MACD: -0.00239, signal -0.00196, histogram -0.00043 - bearish and getting worse on latest bar

• RSI6: 26.3, RSI12: 31.2, RSI24: 35.1 - approaching oversold but not yet extreme

Volume: Heavy selling on the Jan 29-30 dump (26M, 16M, 20M volumes), latest candle 4.75M moderate selling.

OBV: declining strongly, confirming bearish pressure.

ATR14: 0.002796, decent volatility.

Setup considerations:

• Strong downtrend, lower lows, bearish MACD, price at lows

• However, RSI6 at 26 is oversold and we're near the lower BB

• Two bearish FVGs above act as resistance

• The dominant trend is clearly DOWN

Best play: Short rally into resistance, OR follow the breakdown. Given the strong momentum down, a continuation short on a bounce makes sense. Entry around 0.1145-0.1170 (bounce zone), targets at lower levels.

Alternative: Wait for breakdown of 0.11211, but better R:R from a bounce short.

Let me design a short setup:

• Entry 1: 0.1145 (close to current after small bounce)

• Entry 2: 0.1170 (deeper into resistance zone, EMA12 area)

• SL: above 0.11900 (above EMA26 + recent swing high 0.11875) - use 0.11920

• TP1: 0.11215 (prior low)

• TP2: 0.11000 (psychological)

• TP3: 0.10750 (extension target)

Risk from entry 1 (0.1145) to SL 0.1192 = 0.0047
Reward to TP1 (0.11215) = 0.00235, R = 0.5
Reward to TP2 (0.11000) = 0.0045, R = 0.96
Reward to TP3 (0.10750) = 0.007, R = 1.49

R is mediocre. Let me reconsider - average entry with DCA at 0.1170:
Avg entry ~0.11575
Risk to 0.1192 = 0.00345
Reward to 0.11000 = 0.00575, R = 1.67
Reward to 0.10750 = 0.00825, R = 2.39

Better. Conviction moderate - trend is strong but entering on a bounce that may not come. I'll set conviction at 0.55.

Amount: 3% * 0.55 = 1.65%

## Thought summary

DOGE/USDT 4h is in a clear downtrend. EMAs are bearishly stacked (EMA5 0.1149 < EMA12 0.1166 < EMA26 0.1190 < EMA50 0.1217), MACD is negative and the histogram just turned more negative on the latest bar (-0.000433), and OBV is making fresh lows confirming distribution. The breakdown from the 0.1277 swing high on Jan 28 produced two visible bearish FVGs (roughly 0.122-0.124 and 0.124-0.126) that should cap any rally. Price is now pressing the lower Bollinger band with the last candle closing at 0.11276 after testing 0.11211, just above the Jan 30 swing low of 0.11215.

RSI6 at 26 is oversold which argues for a short-term reflex bounce before continuation. I want to fade that bounce into the broken structure rather than chase the low. First entry near 0.1145 (just above current price, near EMA5 reclaim attempt) and a DCA at 0.1170 (into the EMA12/prior breakdown zone and bottom of the lower FVG). Invalidation is a reclaim of the 0.11875 swing high and EMA26 at 0.1190, so SL above at 0.1192.

Targets: TP1 at the prior swing low 0.11215 (book partial as it's the obvious magnet), TP2 at the 0.110 psychological round number, TP3 at 0.1075 measured-move extension. Average entry ~0.1158 gives roughly 1.7R to TP2 and 2.4R to TP3 - acceptable trend-following R.

Conviction is moderate (0.55) because while trend/momentum strongly favor the short, entries depend on a bounce that may not fully develop given the strong selling pressure.

## Signal

```
/place MT
Coin: #DOGE/USDT
Leverage: -1
Direction: SHORT
Entry: 1) 0.1145 2) 0.1170
Target: 1) 0.11215/40% 2) 0.11000/35% 3) 0.10750/25%
Trigger-BE-Target: 1
Moving-Stop-Loss: 0
SL: 0.1192
Amount: 1.65%
Confirmation: 0
Force Open: 0
Conviction: 0.55
```