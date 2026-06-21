## Reasoning

Looking at the DOGE/USDT 4h data, I'm analyzing multiple technical factors to determine if there's a viable trading setup.

Trend Analysis:

• Price has been in a clear downtrend from swing high 0.17321 to swing low 0.13328 (approximately 23% decline)

• All EMAs are in bearish alignment: EMA5 (0.14091) < EMA12 (0.14546) < EMA26 (0.15087) < EMA50 (0.15633)

• Price is trading below all major moving averages, confirming bearish momentum

Momentum Indicators:

• RSI6: 30.22, RSI12: 31.86 - Both in/near oversold territory, showing potential for mean reversion

• MACD: -0.005416, Signal: -0.004025, Histogram: -0.001391 - Still negative but histogram is improving (was -0.001645 previous candle)

• This suggests selling momentum is weakening

Candlestick Patterns:

• Latest candle (20:00) shows doji and spinning_top bullish patterns (strength 100)

• Previous candles also show bullish harami and spinning tops

• This indicates indecision after the sharp decline, often a reversal signal

Volume Analysis:

• Panic selling volume spike at 04:00 (49.8M) followed by declining volume

• Latest volume (16.7M) is significantly lower, suggesting selling exhaustion

• OBV shows recovery from the low, indicating some accumulation

Key Levels:

• Fibonacci 78.6%: 0.14182 (current price 0.14028 is just below)

• Fibonacci 61.8%: 0.14853 (first major resistance)

• Support: 0.13328 (recent swing low)

• Multiple bearish order blocks overhead: 0.14626-0.15978

Strategy Decision:
This is a mean reversion setup. Price is deeply oversold at a key Fibonacci support level with bullish divergence signals. The trend is still bearish, but the risk/reward for a bounce trade is favorable. I'll structure a LONG position with multiple entries to scale in, targeting the nearest resistance levels (Fib 61.8%, then 50%), with a stop below the recent swing low. The conviction is moderate (0.6) since we're counter-trend, but the oversold conditions and support confluence provide a reasonable edge.

## Thought summary

Setup Type: Mean Reversion LONG on oversold bounce

Chart Observations (4h timeframe):

• Price declined from 0.17321 to 0.13328 (-23%), now at 0.14028

• RSI12 at 31.86 indicates oversold conditions with bullish divergence forming

• MACD histogram improving (-0.001645 to -0.001391), showing momentum shift

• Bullish candlestick patterns: doji + spinning_top on latest candle

• Volume exhaustion after panic sell (49.8M → 16.7M)

• Price testing Fibonacci 78.6% level (0.14182)

Bias: Bullish for 4h timeframe (counter-trend bounce play)

Entry Strategy:

• Entry 1: 0.14050 (current level, immediate entry)

• Entry 2 (DCA): 0.13700 (if price extends lower before bounce)

• Entry 3 (DCA): 0.13400 (near swing low, high conviction add)

Targets:

• TP1: 0.14650/35% (Fibonacci 78.6% + nearest resistance)

• TP2: 0.15100/35% (Fibonacci 61.8% zone)

• TP3: 0.15600/30% (Fibonacci 50% + EMA50 confluence)

Stop Loss: 0.13150 (below swing low 0.13328, allows for wick)

Risk/Reward: ~2.1R minimum to first target

Conviction: 0.6 (moderate - oversold bounce setup but counter-trend)

Amount: 1.8% (3% × 0.6 conviction)

Trigger-BE-Target: 1 (move to breakeven after TP1)

## Signal

```
/place MT
Coin: #DOGE/USDT
Leverage: -1
Direction: LONG
Entry: 1) 0.14050 2) 0.13700 3) 0.13400
Target: 1) 0.14650/35% 2) 0.15100/35% 3) 0.15600/30%
Trigger-BE-Target: 1
Moving-Stop-Loss: 0
SL: 0.13150
Amount: 1.8%
Confirmation: 0
Force Open: 0
Conviction: 0.6
```