## Reasoning

Let me analyze the DOGE/USDT data carefully.

Current price: 0.14028
Recent action: Strong downtrend continuing. Looking at the last several 4h candles:

• Nov 20 16:00: dumped from 0.157 to 0.149 (high volume 59M)

• Nov 21 04:00: another dump to 0.13438 low (volume 49M)

• Nov 21 08:00: low 0.13647

• Nov 21 12:00: low 0.13328 (new low)

• Nov 21 16:00: rebound to 0.13977/high 0.14347

• Nov 21 20:00: 0.14028 close, range 0.13576-0.14164

Key observations:

• Strong bearish trend - price well below all MAs (EMA5=0.14091, EMA12=0.14546, EMA26=0.15087, EMA50=0.15633, SMA200=0.17772)

• MACD deeply negative (-0.00542) with histogram negative but starting to shrink slightly (-0.00139 vs -0.00164 prior) — slight loss of downside momentum

• RSI6 at 30.22, RSI12 at 31.86, RSI24 at 35.83 — oversold but recovering from extreme oversold (was 12.69 RSI6 on Nov 21 08:00)

• ATR14 = 0.005879 (high volatility)

• Bollinger bands: price riding lower band, recent close attempting to come back inside

• OBV: strongly declining, hit zero recently — massive distribution

• Volume: very high on down candles (selling climax around 0.13328 low?)

Support levels:

• Recent low: 0.13328 (Nov 21 12:00)

• Secondary low: 0.13438 (Nov 21 04:00)

• Psychological: 0.13

Resistance levels:

• 0.14347 (recent 4h high)

• 0.14546 (EMA12)

• 0.149-0.150 (prior breakdown area, gap fill)

• 0.155-0.157 (heavy resistance, EMA26/prior consolidation)

Setup considerations:
The trend is clearly bearish on all timeframes. Selling into rallies is the higher probability play. However, after a vertical drop with capitulation volume on Nov 21, a short-term bounce is possible. The price is showing slight bullish divergence (lower price low at 0.13328 but RSI higher than at 0.149 lows? Actually 12.68 was the low RSI, and current is 30 — yes, divergence with RSI on the most recent leg).

Strategy options:
A) Short the bounce into 0.145-0.150 resistance (trend following)
B) Long the bounce with tight stop targeting 0.149/0.155 (mean reversion)

Given the high volume capitulation + RSI divergence + MACD histogram improvement, a mean reversion long has merit but trend is strongly down. Risk is more rejection at EMAs.

I'll go with shorting the bounce since:

• Trend is dominant bearish

• All MAs declining and price below

• OBV destroyed

• Better R:R targeting prior support/lower levels

Short entry plan:

• Entry 1: 0.1435 (recent high resistance)

• Entry 2: 0.1465 (EMA12 area)

• SL: 0.1505 (above EMA26 and the prior breakdown 0.149-0.150 area, gives ~5% buffer from entry 1)

• Targets: 0.137, 0.1345, 0.131

Wait — let me reconsider. Price is 0.14028 currently. Entries at 0.1435 and 0.1465 require a bounce of 2-5%. Given oversold conditions, a bounce to test 0.145-0.150 is plausible.

Risk: Entry 1 at 0.1435, SL 0.1505 = 0.007 risk (4.9%)
Reward to 0.137 = 0.0065 (~1R)
Reward to 0.1345 = 0.009 (~1.3R)
Reward to 0.131 = 0.0125 (~1.8R)

Average ~1.3R — acceptable but not great. Conviction moderate.

Conviction: 0.55 (trend is clear but oversold bounce risk + may not reach entries)
Amount: 3% * 0.55 = 1.65%

## Thought summary

DOGE/USDT is in a strong, well-defined downtrend on the 4h chart. Price action shows a series of lower highs/lower lows with the latest leg breaking down from the 0.155-0.157 consolidation, dumping on heavy volume (59M and 49M sell candles) into a fresh low of 0.13328 on Nov 21. Price is now trading at 0.14028, well below all key MAs (EMA12 0.1455, EMA26 0.1509, EMA50 0.1563, SMA200 0.1777) — clear bearish stack.

Momentum indicators: MACD is deeply negative at -0.00542 with signal at -0.00403, confirming bearish control. However, MACD histogram is starting to shrink (-0.00139 vs -0.00183 prior), and RSI6 has lifted off the deep-oversold 12.7 print into 30, with mild bullish RSI divergence on the most recent leg down. This suggests a relief bounce is probable before continuation.

OBV has collapsed to near-zero, signaling sustained distribution — strong evidence sellers remain in control on any rally. Bollinger lower band hugged on the breakdown, with price trying to re-enter the band — typical setup for a dead-cat bounce into prior support-turned-resistance.

Strategy: Short the bounce (trend following). I want to fade rallies into the prior breakdown shelf at 0.143-0.147 (recent 4h swing high 0.14347 + EMA12 0.1455). Stop above 0.1505, which sits above EMA26 and the 0.149-0.150 demand-turned-supply zone — a reclaim there would invalidate the short-term bearish structure. Targets staircase down to the recent capitulation low and below: 0.137 (initial), 0.1345 (capitulation retest), 0.131 (extension into measured move).

Entries: 0.1435 / 0.1465
SL: 0.1505
Targets: 0.137 / 0.1345 / 0.131
Conviction moderate (0.55) — trend is unambiguous but entries require a bounce that may not fully materialize, and oversold conditions raise squeeze risk.

## Signal

```
/place MT
Coin: #DOGE/USDT
Leverage: -1
Direction: SHORT
Entry: 1) 0.1435 2) 0.1465
Target: 1) 0.137/40% 2) 0.1345/35% 3) 0.131/25%
Trigger-BE-Target: 1
Moving-Stop-Loss: 0
SL: 0.1505
Amount: 1.65%
Confirmation: 0
Force Open: 0
Conviction: 0.55
```