## Reasoning

Let me analyze the data carefully.

Current price: 1.8759

Trend structure (4h):

• Price has been in a clear downtrend. SMA200 = 2.1157, SMA50 = 2.0242, SMA25 = 1.9871. Price (1.876) is well below all moving averages. This is a strongly bearish alignment: price < EMA5 (1.899) < EMA12 (1.938) < EMA26 (1.976) < EMA50 (2.009) < SMA200 (2.116). Classic bearish stacking.

• The recent action shows accelerating decline: from ~2.04 on Dec 12 down to 1.8759 now. The last several candles broke below the 1.99-2.00 consolidation and dumped hard on Dec 15 12:00 (close 1.9257), Dec 15 16:00 (1.8965), continuing to 1.8731 and 1.8759.

Momentum:

• MACD is deeply negative and still expanding: macd = -0.0377, signal = -0.0252, histogram = -0.0125 (most negative recently). Histogram is making new lows → momentum still accelerating to the downside. No bullish divergence yet.

• RSI6 = 12.3, RSI12 = 20.5, RSI24 = 30.7. These are oversold readings. RSI6 bounced slightly from 9.57 to 12.3. Oversold but momentum is still strongly down. Oversold can stay oversold in a strong trend.

Volatility:

• ATR14 = 0.0342 (4h). Rising ATR (was 0.028 a day ago, now 0.034) confirms volatility expansion on the downside — typical of impulsive selling.

Key levels:

• Recent swing low: 1.8525 (Dec 16 04:00 low), 1.85544 (Dec 16 00:00 low).

• Resistance overhead: the broken support zone ~1.92-1.93 (Dec 15 12:00 area), then 1.95-1.96, then the EMA12 ~1.938.

• The last candle closed at 1.8759 with a small green body after a red candle — possible minor bounce attempt, but within a strong downtrend.

Strategy decision:
The dominant signal is a strong downtrend with expanding bearish momentum (MACD histogram new lows, price stacked below all EMAs). However, RSI6 at 12 and RSI12 at 20 are very oversold, suggesting an immediate fresh short at market is risky for a snapback.

The highest expectancy play here is a trend-following SHORT on a retracement bounce into resistance rather than chasing the lows. The broken structure around 1.92-1.95 should act as resistance. I'll set DCA entries to fade the bounce: first entry near 1.905 (just above current, near EMA5 area ~1.899/1.91), second entry near 1.935 (EMA12 / broken support retest), third deeper at 1.96.

Targets: ride toward recent low 1.8525, then below to 1.83, then 1.80 (psychological), then extension 1.77.

Stop loss: above the broken consolidation and EMA26 (~1.976). A clean invalidation would be a reclaim above ~1.985-1.99 where the prior structure sat. I'll place SL at 1.988 to give room above EMA26 and the 1.96 swing.

Let me verify R:R. Average entry assume fills around ~1.92. SL 1.988 → risk ~0.068. First target 1.8525 → reward ~0.067 (1R). Deeper targets 1.80 → 0.12 (1.8R), 1.77 → 0.15 (2.2R). That gives a reasonable blended R above 1. Given strong trend alignment, winrate on a bounce-fade short is decent.

Conviction: moderate-high. Trend is clearly bearish (good), but deeply oversold RSI raises risk of sharp short squeeze before continuation. I'll set conviction 0.6. Amount = 3% * 0.6 = 1.8%.

Trigger-BE after target 1 (lock in once we tag 1.8525).

This is a favorable setup: trend-following short, fading a bounce into resistance.

## Thought summary

XRP/USDT 4h is in a clean, accelerating downtrend. Price (1.876) is stacked below every moving average: EMA5 1.899 < EMA12 1.938 < EMA26 1.976 < EMA50 2.009 < SMA200 2.116 — fully bearish alignment. The Dec 15 session broke the 1.99–2.00 consolidation floor and impulsively dumped to a swing low of 1.8525. MACD is deeply negative with the histogram printing fresh lows (-0.0125), so downside momentum is still expanding — bearish for the 4h timeframe. ATR14 rising from 0.028 to 0.034 confirms volatility expansion on the sell side.

The only caution is that RSI6 (12) and RSI12 (20) are deeply oversold, so a relief bounce is likely before continuation. Chasing the lows here offers poor R, so the higher-expectancy play is a trend-following SHORT that fades a bounce back into the broken-support/EMA resistance band (1.90–1.96) rather than selling at market into oversold conditions.

Plan: layer short entries into the bounce at 1.905 (near EMA5), 1.935 (EMA12 / broken support retest) and 1.96 (deeper into resistance/EMA26 vicinity). Stop above EMA26 and the structure at 1.988 — a reclaim there invalidates the bearish continuation thesis. Targets: prior swing low 1.853 (BE trigger), then 1.83, 1.80 (psychological) and an extension to 1.77. Blended R sits comfortably above 1 with trend tailwind.

Conviction 0.6 (strong trend, but oversold squeeze risk), so amount = 3% × 0.6 = 1.8%.

## Signal

```
/place MT
Coin: #XRP/USDT
Leverage: -1
Direction: SHORT
Entry: 1) 1.905 2) 1.935 3) 1.96
Target: 1) 1.853/30% 2) 1.83/25% 3) 1.80/25% 4) 1.77/20%
Trigger-BE-Target: 1
Moving-Stop-Loss: 0
SL: 1.988
Amount: 1.8%
Confirmation: 0
Force Open: 0
Conviction: 0.6
```