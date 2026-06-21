## Reasoning

Let me work through the DOGE/USDT 4h data.

Price action overview:

• Early in the window (Feb 8-11), price drifted down from ~0.0977 to a low of 0.0879 on Feb 11 12:00. That was the swing low with big volume (15.5M).

• From that low, price recovered and consolidated in 0.090-0.094 through Feb 11-13.

• Big breakout starting Feb 14 08:00: candle 0.09653 -> 0.1006 on high volume (12.9M), then continued: 0.10398, 0.10851, 0.11107, 0.11478, 0.11609. This is a sharp parabolic rally from ~0.0965 to a high of 0.11755 on Feb 15 04:00. Volume peaked (18.7M, 25.6M, 17.6M, 18.7M) confirming strong impulse.

• Then a sharp reversal: Feb 15 08:00 closed 0.11273, 12:00 dropped to 0.10775, 16:00 to 0.10273. Heavy selling (21.8M, 16.4M volume). Big bearish candles wiping out a large part of the rally.

• Since Feb 15 20:00, price has been consolidating/ranging in roughly 0.0985-0.1035, current price 0.10104. Last few candles: 0.10219, 0.10203, 0.10164, 0.09958 (dip to 0.09853), 0.10030, 0.10104. There was a dip to 0.09853 on Feb 16 12:00 (21.4M volume — heavy) then a bounce back over 0.10.

Current structure:

• The parabolic top at 0.11755 was rejected hard. Price retraced roughly 50-61% of the move (from 0.0965 base to 0.11755 top: the move is ~0.021; 50% retrace = ~0.1065, 61.8% = ~0.1045). Current price 0.101 is below the 61.8% retrace, meaning most of the impulse has been given back. That's bearish-ish for the rally but price is now stabilizing.

• Recent consolidation between ~0.0985 (Feb 16 dip) and ~0.1035 (Feb 16 highs). Price is hovering near the middle/upper end at 0.101.

• Volume on the down dip Feb 16 12:00 was high (21.4M, red) but it was bought back up — close 0.09958 then bounce. This suggests buyers defending ~0.0985-0.099.

Key levels:

• Support: 0.0985 (recent swing low Feb 16), then 0.092-0.093 (prior consolidation), then 0.0879 (major swing low).

• Resistance: 0.1035-0.1040 (recent range high + ~61.8% fib), then 0.108, then 0.11755 (top).

Assessment:
After a parabolic blowoff top and sharp dump, price is now in a consolidation phase. The dominant question is whether this is a base for continuation up or a distribution before another leg down. The parabola fully retraced into the breakout zone — typically a parabolic rally that gives back 60%+ is exhausted, suggesting more sideways-to-down. But the defense of 0.0985 with a bounce shows some demand.

The cleanest, highest-probability play here is a mean-reversion long off the lower part of the consolidation range, betting on the demand zone at 0.0985-0.099 holding. Risk/reward: enter near current/slightly lower, target the range high ~0.1035 and 0.108. SL below the swing low 0.09853 / consolidation base.

Actually, given price is at 0.101 (middle of range), I'd prefer to wait for a dip toward the demand zone 0.0995-0.0985 for better R. Entry 1 around 0.1000, DCA at 0.0988. Stop below 0.09760 (below the Feb 16 wick low 0.09853 with buffer).

Let me define:

• Entry 1: 0.1002 (slightly below current, into the range)

• Entry 2 (DCA): 0.0990 (demand zone)

• Avg if both fill ~0.0996

• SL: 0.09740 (below 0.09853 swing low with buffer)

• TP1: 0.1035 (range high)

• TP2: 0.1065 (50% fib of the dump / mid resistance)

• TP3: 0.1085 (prior resistance)

R/R check from entry1 0.1002, SL 0.0974: risk = 0.0028. TP1 0.1035 reward = 0.0033 (~1.18R), TP2 0.1065 = 0.0063 (~2.25R), TP3 0.1085 = 2.96R. Decent.

This is a counter-trend/mean-reversion within consolidation. Conviction is moderate — the parabolic top rejection adds downside risk, but the demand defense and consolidation support a bounce. I'll set conviction 0.45. Amount = 3% * 0.45 = 1.35%.

Direction: LONG mean reversion off range support. This works without further confirmation since entries are limit orders into the demand zone.

## Thought summary

DOGE printed a parabolic blowoff on the 4h from ~0.0965 (Feb 14) to a peak of 0.11755 (Feb 15) on climactic volume (peaks of 18-25M), then reversed violently, dumping back to ~0.0985 within a day on heavy red volume (21M+). That move has retraced beyond the 61.8% fib of the impulse (~0.1045), which is structurally bearish for the rally and signals exhaustion of the parabola.

However, price is now consolidating in a 0.0985-0.1035 range and the Feb 16 12:00 dip to 0.09853 (21.4M volume) was bought back above 0.100, showing buyers defending the 0.0985-0.099 demand zone. Current price 0.10104 sits mid-range.

Given exhaustion up top but active demand at the base, I favor a measured mean-reversion long off the lower range, not a trend-continuation chase. I place a first entry slightly below spot and a DCA into the 0.099 demand zone. Stop sits below the 0.09853 swing low with buffer (0.0974), invalidating the range-hold thesis. Targets are the range high (0.1035), the 50% retrace of the dump (~0.1065), and the prior resistance shelf (~0.1085).

Bias by timeframe: 4h trend is now neutral-to-bearish post-blowoff, but the short-term structure is a consolidation with a defended base — a bounce-from-support setup. R/R is roughly 1.2R to 3R across targets. Conviction is moderate (0.45) because we're trading against the most recent impulse direction; sizing is reduced accordingly (1.35%).

## 

```
/place MT
Coin: #DOGE/USDT
Leverage: -1
Direction: LONG
Entry: 1) 0.1002 2) 0.0990
Target: 1) 0.1035/40% 2) 0.1065/35% 3) 0.1085/25%
Trigger-BE-Target: 1
Moving-Stop-Loss: 0
SL: 0.0974
Amount: 1.35%
Confirmation: 0
Force Open: 0
Conviction: 0.45
```