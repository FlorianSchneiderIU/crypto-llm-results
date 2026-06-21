## Reasoning

Looking at the BTC/USDT 4h chart and data, I see a significant breakdown candle on Dec 1, 2025. The price dropped from ~90,360 to 86,345.6 with a low of 86,172.8 - that's nearly a 5,000 point drop in one 4h candle. This is accompanied by the highest volume in the entire dataset (2,755), indicating capitulation selling.

Technical indicators paint a complex picture:

• MACD: Recently crossed bearish (35.52 vs signal 470.15), histogram at -434.63 showing strong bearish momentum

• RSI12: 24.52 - deeply oversold territory (below 30)

• RSI6: 10.79 - EXTREMELY oversold

• Price: Trading below all major EMAs (EMA5: 89,407, EMA12: 90,227, EMA26: 90,192, EMA50: 90,013)

• SMA200: 97,791 - price is ~11,000 points below the 200 SMA (major bearish structure)

However, the extreme RSI readings combined with capitulation volume often signal a bounce opportunity. This is a classic mean reversion setup after an overextended move. The 86,000-86,200 zone has historical support from Nov 23 (low of 85,276-85,954 range). The risk is that momentum remains strongly bearish and we could see further downside.

For a mean reversion long trade, I'd enter near current levels with a DCA lower if price continues down. First target at 88,000-88,500 (previous support turned resistance), second target at 90,000-90,500 (EMA cluster), and a stretch target at 92,000. Stop loss should be below the recent swing low at 85,800-86,000 to give room for volatility.

Given the high volatility (ATR: 1,186) and the uncertainty of whether this is a true bottom, I'll use a moderate conviction of 0.65, resulting in an amount of approximately 2%.

## Thought summary

BTC/USDT 4h Analysis - Mean Reversion Long Setup

The chart shows a capitulation candle with extreme volume (2,755 - highest in dataset) and a 5,000 point drop from 90,360 to 86,345. RSI12 at 24.52 and RSI6 at 10.79 indicate deeply oversold conditions, historically favorable for bounce trades. MACD histogram at -434 shows bearish momentum but the extreme oversold reading suggests exhaustion.

Bullish factors: RSI deeply oversold (<30), capitulation volume spike, historical support zone at 85,800-86,200 (tested Nov 23), mean reversion probability high after 5.5% drop in one candle.

Bearish factors: Price below all EMAs, MACD bearish crossover, SMA200 far above at 97,791, strong downward momentum still present.

Strategy: Mean reversion long with DCA entry to average into the position. This setup targets a bounce back toward the EMA cluster.

Entry: 1) 86,345 (current price), 2) 85,900 (DCA below recent low)
Targets: 1) 88,500/40% (previous support), 2) 90,500/35% (EMA cluster resistance), 3) 92,000/25% (extension target)
Trigger-BE-Target: 1 (move to BE after first target hit)
Stop Loss: 85,200 (below Nov 23 swing low, ~1.3% below entry)
Amount: 1.95% (3% * 0.65 conviction)

This trade has favorable Winrate * R potential due to the oversold bounce probability, though momentum risk remains elevated.

## Signal

```
/place MT
Coin: #BTC/USDT
Leverage: -1
Direction: LONG
Entry: 1) 86345 2) 85900
Target: 1) 88500/40% 2) 90500/35% 3) 92000/25%
Trigger-BE-Target: 1
Moving-Stop-Loss: 0
SL: 85200
Amount: 1.95%
Confirmation: 0
Force Open: 0
Conviction: 0.65
```