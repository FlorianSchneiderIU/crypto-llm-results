## Reasoning

Let me work through the data for BTC/USDT, current price 96745.2.

Price action / trend (4h):

• Big breakout/markup started around Jan 13. Price went from ~91,000 consolidation to ~97,958 high (Jan 14 20:00) in a strong impulsive move.

• The consolidation Jan 8-12 was between roughly 89,643 (low) and 92,519, with a long-term resistance/liquidity line at ~92,956 (the red LIQ line). Price broke above this decisively on Jan 13.

• Most recent candles (Jan 14 20:00 onward) show some stalling: high 97,958, then pullback to 95,777 (Jan 15 00:00 low), recovery to 96,627, 96,595, 96,745. So we're consolidating just under the high after a strong run.

Moving averages (4h):

• ema5 96,537, ema12 95,730, ema26 94,298, ema50 93,058, sma25 93,694, sma50 92,267, sma200 89,632. All stacked bullishly (price > ema5 > ema12 > ema26 > ema50 > sma200). Strong uptrend structure.

• Price is well above all MAs, which means extended. The ema12 ~95,730 and ema26 ~94,298 are obvious dynamic support / pullback targets.

MACD (4h):

• MACD 1431, signal 1259, histogram +172 but DECLINING (was 498, 466, 351, 291, 226, 172). MACD line still above signal but histogram contracting sharply = momentum fading at the top. Bearish divergence forming in momentum even as price holds. This warns against chasing longs here.

RSI (4h):

• rsi6 66.9, rsi12 68.5, rsi24 65.6. Came down from peak ~89-90 (Jan 14). Cooling off from overbought but still elevated. Not oversold. Slight bearish momentum divergence (price near highs, RSI lower than the 89 peak).

ATR (4h): ~1143. Decent volatility. This is my unit for stops.

Volume / OBV:

• OBV rising and above its SMA = accumulation confirms the uptrend. Volume on the breakout candles was strong (1000-1400). Recent volume mixed. OBV trend supports buying dips rather than shorting.

Bollinger: Price rode the upper band during the breakout, now slightly pulling in. FVG zones marked around 95-96k and 92-94k (gaps from the impulse). The 95k-96k FVG just below price is a natural support magnet.

Synthesis:

• Dominant trend is strongly bullish (markup phase). OBV confirms accumulation. But short-term momentum (MACD histogram contraction, RSI off the highs) signals the rally is overextended right at resistance (97,958 high). Chasing a long at 96,745 right under the high with fading momentum is poor R:R.

• Best play: trend-following BUY THE DIP. Wait for a pullback into the FVG / ema12-ema26 support zone (95,700 down to ~94,300). This aligns with prior breakout structure and gives much better R:R than entering here.

• I will NOT short — fighting a strong uptrend with OBV confirmation is low probability.

Entry plan (LONG, mean-reversion into trend support):

• Entry 1: 95,700 (ema12 / first FVG support, shallow dip)

• Entry 2: 94,300 (ema26 / deeper FVG fill)

• Entry 3: 92,950 (the broken LIQ resistance now support / breakout retest, ema50 region ~93,058)
Average around the FVG and breakout retest. These are logical demand zones.

Stop loss:

• Below the breakout structure. The breakout origin / consolidation top was ~92,519. A clean invalidation is below ema50 and below the breakout retest. I'll place SL at 92,100 — below 92,519 swing and the LIQ line, giving the retest entry room (~0.9% below entry3). This invalidates the bullish breakout thesis if lost.

Targets:

• TP1: 96,950 (back toward recent action / quick scalp on the bounce)

• TP2: 97,958 (the recent high)

• TP3: 99,000 (psychological, measured-move extension above the high)

• TP4: 100,500 (round number 100k+ extension)

Distribution: front-load given resistance overhead — take more at TP1/TP2.

Conviction:

• Trend is strong (bullish) but entries are conditional pullbacks and momentum is fading near resistance. The pullback-buy setup is solid and high-probability in a markup, but execution depends on getting filled. I'll set conviction 0.6. Amount = 3% * 0.6 = 1.8%.

This maximizes Winrate*R: buying confirmed-trend dips at FVG/EMA/retest support with a tight structural stop and multiple targets back toward and beyond the high.

## Thought summary

BTC is in a clear 4h markup phase: a strong impulsive breakout off the Jan 8-12 consolidation (89.6k-92.5k) cleared the ~92,956 LIQ/resistance line on Jan 13 and ran to a 97,958 high. MA stack is fully bullish (price > EMA5 96.5k > EMA12 95.7k > EMA26 94.3k > EMA50 93.0k > SMA200 89.6k) and OBV is making new highs above its SMA, confirming genuine accumulation — this is a trend I want to trade long, not fade.

However, momentum is cooling right at resistance: MACD histogram is contracting hard (498 → 172 over the last several bars) and RSI has rolled off its ~89 peak to ~66-68. Price is extended above all MAs and sitting just under the 97,958 high. Chasing a long at 96,745 here offers poor R:R. The high-probability play is to buy the pullback into the unfilled FVG / EMA support and the broken-resistance retest.

Plan: scaled LONG into demand — 95,700 (EMA12/first FVG), 94,300 (EMA26/deeper FVG), and 92,950 (LIQ-line breakout retest / EMA50 zone). Structural stop at 92,100, below the 92,519 consolidation top and the LIQ line — losing this invalidates the breakout. Targets ladder back toward the high and beyond: 96,950, 97,958 (prior high), 99,000, and 100,500. BE activates after TP1. Conviction 0.6 (strong trend, but conditional fills and fading momentum near resistance), so amount = 3% × 0.6 = 1.8%.

## Signal

```
/place MT
Coin: #BTC/USDT
Leverage: -1
Direction: LONG
Entry: 1) 95700 2) 94300 3) 92950
Target: 1) 96950/30% 2) 97958/30% 3) 99000/25% 4) 100500/15%
Trigger-BE-Target: 1
Moving-Stop-Loss: 0
SL: 92100
Amount: 1.8%
Confirmation: 0
Force Open: 0
Conviction: 0.6
```