## Reasoning

Let me work through the BTC/USDT 4h data.

Price action overview:

• The chart starts around 67k on Mar 8, dipped to a swing low of 65,625 on Mar 8 20:00.

• From there, a steady uptrend developed: 67k → 68k → 69k → 70k → 71k by Mar 10-11.

• There was a consolidation/pullback phase between Mar 10 and Mar 12, ranging roughly 69,200 to 71,300. Higher lows formed (68,982 was a low on Mar 11, then 69,214, then 69,229).

• A breakout resumed Mar 13: high of 73,900 spike, then pullback to ~70,500 area on Mar 14 (low 70,318).

• Mar 14-15 consolidated around 70,500-71,900.

• Mar 15 20:00 onward: strong bullish breakout. 72,815 → 73,573 close, high 74,300, then 74,446 high. Current price 73,548.

Current structure:

• Strong uptrend. Series of higher highs and higher lows.

• Recent breakout above the 71,900-72,000 prior resistance, now trading at 73,548.

• The last two candles show some rejection: Mar 16 04:00 made high 74,446 but closed 73,453 (red), and current candle 73,548 with high 73,846, low 72,890. So there's a slight pullback / consolidation near the highs after a sharp run.

Key levels:

• Resistance: 74,300-74,446 (recent ATH region), psychological 74k-75k.

• Support: 72,815-72,890 (breakout candle base / recent low), then 71,800-72,000 (prior resistance turned support), then 71,200-71,300.

Strategy consideration:
The trend is clearly bullish on the 4h. Momentum is strong. Current price has pulled back slightly from 74,446 to 73,548. A trend-following long on a pullback makes sense. I want to buy into the dip toward the breakout zone rather than chase at the highs.

Volume: The breakout candles on Mar 15-16 had decent volume (922, 858, 932) above the recent SMA(20) which had been declining. Volume picking up on the breakout is bullish confirmation.

Entry plan (LONG, trend following with DCA):

• Entry 1: near current price but slightly below to get a better fill on minor pullback: ~73,200.

• Entry 2 (DCA): at the breakout retest zone ~72,400.

• Entry 3 (deeper DCA): at the prior resistance-turned-support ~71,800.

Stop loss: Below the 71,800 support and the Mar 14-15 consolidation. A clean invalidation would be a break below ~71,200 (below the higher-low structure). I'll set SL at 71,150. This sits below the 71,263 close and the consolidation lows, giving the structure room.

Targets:

• TP1: 74,300 (recent ATH region) - take partial.

• TP2: 75,000 (psychological round number / measured move).

• TP3: 76,200 (extension).

Let me check R:R. Average entry if all fill: (73,200 + 72,400 + 71,800)/3 = 72,466. But if only entry 1 fills: entry 73,200, SL 71,150 = 2,050 risk. TP1 74,300 = 1,100 reward → 0.54R for TP1. TP2 75,000 = 1,800 → 0.88R. TP3 76,200 = 3,000 → 1.46R.

The R:R for TP1 alone is poor, but with DCA the average entry improves and the trend is strong. Given the strong momentum, a continuation toward 75k-76k is plausible. The weighted setup with deeper entries improves the blended R. Conviction is moderate — the trend is strong but price is extended near ATH and the last candle showed a wick rejection, so there's pullback risk. I'll set conviction around 0.6.

Amount = 3% * 0.6 = 1.8%.

Target percentages: I'll allocate 40% to TP1, 35% to TP2, 25% to TP3 to bank profits given proximity to resistance.

Trigger-BE-Target: 1 (move to breakeven after TP1).

This is a reasonable trend-following continuation long with staggered entries.

## Thought summary

BTC/USDT 4h is in a clean uptrend with a sequence of higher highs and higher lows since the 65,625 swing low on Mar 8. Price broke out of the 71,800-72,000 prior resistance on the Mar 15 20:00 candle on rising volume (922/858/932 vs a declining Vol SMA), printing a fresh high at 74,446 before the current minor pullback to 73,548. The last two candles show a small wick rejection at the 74,300-74,446 ATH zone, suggesting short-term cooling but no structural damage — bullish bias intact.

Plan: trend-following continuation LONG, buying into the pullback rather than chasing the highs. First entry just under spot at 73,200, with DCA adds at the breakout retest (72,400) and at prior-resistance-turned-support (71,800). Stop below the higher-low structure and the Mar 14-15 consolidation at 71,150 — a break there invalidates the bullish structure.

Targets: TP1 at the 74,300 ATH region (bank 40%), TP2 at the 75,000 psychological round number (35%), TP3 at a 76,200 extension (25%). Breakeven activated after TP1. Conviction moderate (0.6): trend and volume are supportive, but price is extended near ATH with a fresh rejection wick, hence staggered entries and a reduced 1.8% size.

## Signal

```
/place MT
Coin: #BTC/USDT
Leverage: -1
Direction: LONG
Entry: 1) 73200 2) 72400 3) 71800
Target: 1) 74300/40% 2) 75000/35% 3) 76200/25%
Trigger-BE-Target: 1
Moving-Stop-Loss: 0
SL: 71150
Amount: 1.8%
Confirmation: 0
Force Open: 0
Conviction: 0.6
```