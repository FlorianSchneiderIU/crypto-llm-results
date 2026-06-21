## Reasoning

Let me work through the BTC/USDT 4h data and chart.

Price action context:

• The data starts at ~71,333 on Mar 25 and declines steadily into Mar 27, hitting a low of 64,997 on Mar 29 20:00. So there was a clear downtrend from 71.3k to ~65k.

• From the Mar 29/30 low (64,997 / 65,554 wicks), price recovered strongly. The Mar 30 00:00 candle gapped up (66,017 open to 67,176 close, high 67,487) with high volume (704). This was a strong reversal.

• Price then built up: 67,628 → 67,679 → pullback to 66,550 → recovered to 68,403 (Mar 31), then to 68,584, then a strong leg up to 69,323 (Apr 1) and 69,183 (Apr 2 high).

• So we had a rally from ~65k to ~69.3k. That's the recovery swing.

• Then from Apr 1-2, price rejected at 69k area (69,323 and 69,183 highs both rejected), and pulled back hard: the Apr 2 00:00 candle dropped from 68,118 to 66,584 (high volume 727), low 66,500.

• Since then price has been chopping sideways between ~66,160 and ~67,431, currently at 66,592.6.

Current structure:

• Recent range: support ~66,160-66,225 (multiple lows: 66,160, 66,225, 65,722 wick), resistance ~67,100-67,431.

• The double rejection at 69k (69,323 and 69,183) is a clear lower-high / double-top type rejection on the higher timeframe of this dataset. After rejecting 69k, price has been consolidating in the upper-mid 66k.

• Larger picture: macro downtrend from 71k, then bounce to 69k, then rejection. We're now mid-range between the 65k swing low and the 69k swing high. The midpoint is ~67k.

Key levels:

• Major support: 66,160-66,225 (recent base), then 65,722 (wick), then 64,997-65,554 (the swing low).

• Resistance: 67,100-67,431 (recent local), then 68,180-68,403, then 69,183-69,323 (double top).

Current price 66,592 sits just above the 66,160-66,225 support, in the lower half of the recent range.

Strategy consideration:
The market is in a range. The cleanest high-probability setup is a mean-reversion long from the support zone. Price is sitting at 66,592, just above the 66,160-66,225 support that has held multiple times (Mar 28 lows, Apr 2 lows). The Apr 2 12:00 candle wicked to 65,722 and closed back up at 66,857, showing buyers defending. Volume on down moves is moderating.

However, there's a bearish overhang: double-top rejection at 69k and a macro downtrend. So I don't want to be overly aggressive long with high conviction. A range-long with entries at/near support, targets at mid-range and upper-range resistance, and a stop below the 65,722 wick / 65,554 structure makes sense.

Entry plan (LONG mean reversion):

• Entry 1: 66,400 (near current, just above support)

• Entry 2 (DCA): 66,000 (deeper into support zone, between base and wick)

• This averages around the strong demand zone.

Targets:

• TP1: 67,100 (top of recent range / immediate resistance) — take most here given range conditions

• TP2: 67,650 (mid resistance, prior consolidation)

• TP3: 68,150 (next resistance / prior support-turned-resistance)

Stop loss:

• Below the 65,554 swing structure / under 65,722 wick. Place SL at 65,450 to give room below the swing low cluster. Actually the major swing low is 64,997. But that's far. For a range long, a stop below 65,554 (the Mar 27 wick / structural low) at ~65,450 is reasonable.

Let me compute R:R from blended entry ~66,200:

• Risk to 65,450 = 750 points.

• TP1 67,100 = +900 (1.2R), TP2 67,650 = +1450 (1.9R), TP3 68,150 = +1950 (2.6R).
Decent. Most profit-taking at TP1/TP2 since range-bound.

Conviction: Moderate. The setup is a range-low long with defined support, but the macro bias is bearish (downtrend + double top). I'd rate ~0.5 conviction. Amount = 3% * 0.5 = 1.5%.

Direction confirmation: Long from support with reversion to mid/upper range is the higher-probability play vs shorting in the middle of the range. Shorting only makes sense at 67,400+ resistance, which we're not at. So long from support it is.

Let me set Trigger-BE-Target = 1 (activate breakeven after TP1, sensible given range chop). Moving-Stop-Loss = 0.

## Thought summary

BTC/USDT 4h shows a macro down-leg from 71.3k into the 64,997 swing low (Mar 29), followed by a sharp volume-backed recovery to 69.3k (Apr 1). That rally was rejected twice at 69,183-69,323, forming a double-top / lower-high structure, which is bearish for the higher timeframe. Since the Apr 2 high-volume rejection candle (68,118 → 66,584), price has been consolidating in a defined range between ~66,160 support and ~67,100-67,431 resistance.

Currently price sits at 66,592, in the lower portion of that range, just above the well-defended 66,160-66,225 demand zone (held on Mar 28 and Apr 2; the Apr 2 wick to 65,722 was instantly bought back). This is the bullish micro-signal: buyers keep defending support, and down-move volume is moderating.

Given the conflict between a bearish macro structure (downtrend + double top) and a strong, repeatedly defended near-term support, the highest-probability play is a mean-reversion long from the support zone, not a directional trend trade. I keep conviction moderate (0.5) because the macro overhang caps upside, so targets are kept inside the established range rather than expecting a breakout.

Plan: Long with a primary entry at 66,400 and a DCA at 66,000 to average into the 66.0-66.2k demand zone. Targets at the recent range top 67,100 (taking the bulk here), mid-resistance 67,650, and the 68,150 prior-support/resistance flip. Stop at 65,450, below the 65,554/65,722 structural lows — invalidating the range-low thesis. Breakeven activates after TP1 given the choppy environment. Blended R:R is roughly 1.2R / 1.9R / 2.6R across the targets.

## Signal

```
/place MT
Coin: #BTC/USDT
Leverage: -1
Direction: LONG
Entry: 1) 66400 2) 66000
Target: 1) 67100/50% 2) 67650/30% 3) 68150/20%
Trigger-BE-Target: 1
Moving-Stop-Loss: 0
SL: 65450
Amount: 1.5%
Confirmation: 0
Force Open: 0
Conviction: 0.5
```